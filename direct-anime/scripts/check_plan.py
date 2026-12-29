#!/usr/bin/env python3
"""Check an edited JSON schedule, optional fight ledger and local prompt cues."""
import argparse
import json
from pathlib import Path
import re

from plan import number, settings, show


def require(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key {key}")
        result[key] = value
    return result


def fields(obj, allowed, where):
    require(isinstance(obj, dict), f"{where} needs an object")
    unknown = set(obj).difference(allowed.split())
    require(not unknown, f"{where} has unexpected fields {sorted(unknown)}")


def label(value, where):
    require(isinstance(value, str) and value.strip(), f"{where} needs text")
    return value.strip()


def timing(plan):
    fields(plan, "seconds generations fps model min max allowed clips finish", "plan")
    total, count, low, high, allowed = settings(plan)
    clips = plan.get("clips")
    require(isinstance(clips, list) and len(clips) == count, f"Expected exactly {count} clips")
    if "model" in plan:
        label(plan["model"], "model")
    elapsed = 0
    for i, clip in enumerate(clips, 1):
        fields(clip, "seconds in out events", f"clip {i}")
        d = number(clip.get("seconds"), f"clip {i} seconds")
        require(low <= d and (high is None or d <= high) and (not allowed or d in allowed),
                f"Clip {i} duration {d}s violates the supplied model limits")
        elapsed += d
    require(elapsed == total, f"Clip durations sum to {elapsed}s, expected {total}s")


def state(obj, where):
    fields(obj, "pose damage", where)
    pose = label(obj.get("pose"), f"{where} pose")
    damage = obj.get("damage")
    require(isinstance(damage, list), f"{where} damage needs a list")
    ids = {label(item, f"{where} damage ID") for item in damage}
    require(len(ids) == len(damage), f"{where} repeats a damage ID")
    return pose, ids


def clock(event, duration, fps, where):
    s = number(event.get("s"), f"{where} s", 0)
    f = number(event.get("f"), f"{where} f", 0)
    require(s < duration and f < fps, f"{where} outside local clip or frame range")
    return s * fps + f


def attack(event, fps, where):
    fields(event, "s f by target hand family result frames setup payoff", where)
    for key in ("by", "target", "family", "result", "hand", "setup", "payoff"):
        if key in event or key in ("by", "target", "family", "result"):
            label(event.get(key), f"{where} {key}")
    # A hand change cannot buy an extra use. Supply the same ID for synonyms.
    family = re.sub(r"[-_\s]+", " ", event["family"].casefold()).strip()
    family = " ".join(w for w in family.split() if w not in ("left", "right", "lead", "rear"))
    require(family, f"{where} needs a family independent of hand or side")
    if event["result"] in ("hit", "block", "clash"):
        frames = number(event.get("frames"), f"{where} contact frames")
        require(frames < fps, f"{where} contact must last less than one second")
    else:
        require(event["result"] in ("miss", "feint", "interrupted"), f"{where} invalid result")
        require("frames" not in event, f"{where} has contact frames without contact")
        frames = 0
    return family, frames


def combat(plan):
    clips, fps = plan["clips"], plan["fps"]
    finish = plan.get("finish")
    if "finish" in plan:
        fields(finish, "s f knee win", "finish")
        clock(finish, clips[-1]["seconds"], fps, "finish")
        winner = label(finish.get("win"), "finish win")
        if "knee" in finish:
            loser = label(finish["knee"], "finish knee")
            require(loser.casefold() != winner.casefold(), "Winner cannot be the kneeling loser")

    history, contacts = {}, []
    previous, outgoing, decided = None, None, False
    for i, clip in enumerate(clips, 1):
        here = f"clip {i}"
        incoming = state(clip.get("in"), f"{here} in")
        if outgoing is not None:
            require(outgoing[0] == incoming[0], f"{here} incoming pose differs from previous out")
            require(outgoing[1] == incoming[1], f"{here} incoming damage differs from previous out")
        damage = incoming[1].copy()
        outgoing = state(clip.get("out"), f"{here} out")
        events = clip.get("events")
        require(isinstance(events, list), f"{here} needs an events list")
        contacts.append(set())
        last, release = -1, 0
        for j, event in enumerate(events, 1):
            where = f"{here} event {j}"
            require(isinstance(event, dict), f"{where} needs an object")
            t = clock(event, clip["seconds"], fps, where)
            require(t >= last, f"{where} out of order")
            last = t
            if "damage" in event:
                fields(event, "s f damage", where)
                item = label(event["damage"], f"{where} damage")
                require(item not in damage, f"{where} damage already present: {item}")
                damage.add(item)
            elif "win" in event or "knee" in event:
                require(not decided and i == len(clips) and event == finish and t >= release,
                        f"{where} knee or win must match the single planned finish after combat")
                decided = True
            else:
                require(not decided, f"{where} attack after finish")
                family, frames = attack(event, fps, where)
                uses = history.setdefault(family, [])
                require(len(uses) < 2, f"{where} third use of {family}")
                require(family != previous, f"{where} consecutive {family} attacks")
                if uses:
                    require("setup" in uses[0] and "payoff" in event,
                            f"{where} repeated {family} needs first setup and second payoff")
                uses.append(event)
                previous = family
                if frames:
                    require(t + frames <= clip["seconds"] * fps, f"{where} contact exceeds clip")
                    release = max(release, t + frames)
                    contacts[-1].add(t)
        require(damage == outgoing[1], f"{here} outgoing damage mismatch: {sorted(damage ^ outgoing[1])}")
    require(history, "Combat ledger has no attacks")
    require(not finish or decided, "Missing the planned finish in the last clip")
    return contacts, {key: len(entries) for key, entries in history.items()}


def cues(path, duration, fps):
    seen, marked = 0, set()
    for line_no, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        cue = re.match(r"^\s*(\d+)s\b(.*)$", line)
        if not cue:
            continue
        s, body = int(cue[1]), cue[2].strip()
        # A short prompt can start with a duration and aspect ratio header.
        if not seen and s == duration and re.match(r"^\d+:\d+\b", body):
            continue
        where = f"{path} line {line_no}"
        require(seen < duration, f"{where} extra cue {s:02}s")
        require(s == seen, f"{where} expected {seen:02}s, found {s:02}s")
        if body.startswith("@"):
            marker = re.fullmatch(r"@(\d+(?:\+\d+)*)\s+(.+)", body)
            require(marker, f"{where} expected @04 or @04+16 then direction")
            frames = [int(f) for f in marker[1].split("+")]
            require(frames == sorted(set(frames)) and frames[-1] < fps,
                    f"{where} contact frame indices must increase within 0..{fps - 1}")
            marked.update(s * fps + f for f in frames)
            body = marker[2]
        require(body.strip(), f"{where} empty direction")
        seen += 1
    require(seen == duration, f"{path} needs {duration} cues, missing from {seen:02}s")
    return marked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--combat", action="store_true", help="Require a complete combat ledger")
    parser.add_argument("--prompts", type=Path, nargs="+", help="One UTF-8 cue file per clip in order")
    args = parser.parse_args()
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
        timing(plan)
        clips = plan["clips"]
        checks = ["schedule"]
        counts, contacts = {}, None
        if args.combat or "finish" in plan or any(set(c) - {"seconds"} for c in clips):
            contacts, counts = combat(plan)
            checks.append("combat ledger")
        if args.prompts:
            require(len(args.prompts) == len(clips), "Supply one prompt per clip in order")
            for i, (path, clip) in enumerate(zip(args.prompts, clips)):
                marked = cues(path, clip["seconds"], plan["fps"])
                if contacts is not None:
                    require(marked == contacts[i], f"{path} contact markers differ from ledger")
            checks.append("local cue coverage")
            if contacts is not None:
                checks.append("contact markers vs ledger")
        show(plan)
        if counts:
            print("Attack counts | " + " | ".join(f"{k} {v}" for k, v in counts.items()))
        print("Passed " + ", ".join(checks))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
