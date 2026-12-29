#!/usr/bin/env python3
"""Split whole seconds into exactly N generations using supplied model limits."""
import argparse
import json
from pathlib import Path


def number(n, key, minimum=1):
    if type(n) is not int or n < minimum:
        raise ValueError(f"{key} must be an integer >= {minimum}")
    return n


def settings(plan):
    total = number(plan.get("seconds"), "seconds")
    count = number(plan.get("generations"), "generations")
    number(plan.get("fps"), "fps")
    low = number(plan.get("min", 1), "min")
    high = number(plan["max"], "max") if "max" in plan else None
    if high is not None and high < low:
        raise ValueError("max must be at least min")
    allowed = plan.get("allowed")
    if "allowed" in plan:
        if not isinstance(allowed, list) or not allowed:
            raise ValueError("allowed needs a nonempty list of supported durations")
        sizes = {number(d, "allowed duration") for d in allowed}
        allowed = sorted(d for d in sizes if low <= d and (high is None or d <= high))
        if not allowed:
            raise ValueError("No supported duration falls inside min and max. Check the model mode.")
        low, high = allowed[0], allowed[-1]
    return total, count, low, high, allowed


def split(plan):
    total, count, low, high, allowed = settings(plan)
    problem = f"Cannot make {total}s in {count} generations with these limits."
    if total < count * low or (high is not None and total > count * high):
        duration = low if total < count * low else high
        suggestion = f"Try {count * duration}s in {count} generations of {duration}s."
        if not allowed:
            fewest = (total + high - 1) // high if high else 1
            most = total // low
            if fewest <= most:
                nearest = min(max(count, fewest), most)
                suggestion = f"Try {total}s in {nearest} generations. " + suggestion
        elif total % duration == 0:
            suggestion = f"Try {total}s in {total // duration} generations. " + suggestion
        raise ValueError(f"{problem} {suggestion}")

    base, extra = divmod(total, count)
    if not allowed or (base in allowed and (not extra or base + 1 in allowed)):
        return [base + 1] * extra + [base] * (count - extra)

    # For fixed total and count, minimizing sum of squares minimizes variance.
    # Keep the best split per subtotal. A constant-length plan supplies an
    # upper bound on the distance to a feasible alternative if exact is impossible.
    gap = min(abs(total - d * count) for d in allowed)
    options = {0: (0, ())}
    for remaining in reversed(range(count)):
        updated = {}
        for subtotal, (cost, parts) in options.items():
            for d in allowed:
                current = subtotal + d
                if current + low * remaining > total + gap:
                    break
                if current + high * remaining < total - gap:
                    continue
                candidate = cost + d * d, parts + (d,)
                if current not in updated or candidate < updated[current]:
                    updated[current] = candidate
        options = updated
    closest = min(options, key=lambda t: (abs(t - total), t))
    durations = sorted(options[closest][1], reverse=True)
    if closest != total:
        raise ValueError(f"{problem} Try {closest}s in {count} generations {durations}.")
    return durations


def show(plan):
    label = plan.get("model") or "Model / mode unspecified"
    source = ("Using supplied limits" if any(k in plan for k in ("allowed", "min", "max"))
              else "Arithmetic only. Verify model limits.")
    print(f"{label} | {source} | {plan['seconds']}s | {plan['generations']} generations | {plan['fps']} fps")
    start = 0
    for i, clip in enumerate(plan["clips"], 1):
        d = clip["seconds"]
        print(f"{i:02} | {d}s | local [0,{d})s | film [{start},{start + d})s | cues 00s to {d - 1:02}s")
        start += d


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("seconds", type=int, help="Exact total runtime")
    parser.add_argument("generations", type=int, help="Exact number of clips")
    parser.add_argument("--model", help="Label for model and mode. Supply limits separately.")
    parser.add_argument("--min", type=int, help="Shortest supported clip in seconds")
    parser.add_argument("--max", type=int, help="Longest supported clip in seconds")
    parser.add_argument("--allowed", type=int, nargs="+", help="Supported whole-second choices")
    parser.add_argument("--fps", type=int, default=24, help="Editorial frame rate (default 24)")
    parser.add_argument("--output", type=Path, help="Create a new editable JSON file")
    args = parser.parse_args()
    plan = {k: v for k, v in vars(args).items() if k != "output" and v is not None}
    try:
        plan["clips"] = [{"seconds": d} for d in split(plan)]
        if args.output:
            with args.output.open("x", encoding="utf-8") as file:
                json.dump(plan, file, indent=2, ensure_ascii=False)
                file.write("\n")
        show(plan)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
