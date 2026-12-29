# Check the schedule and fight before delivery

## Without scripts

1. Confirm the total seconds, generation count and supported lengths for the actual model and mode. Divide seconds by generations. Give one extra second to each of the first clips until the remainder runs out. Use only supported lengths. If choices are discrete, find a combination with the exact sum and count. If none fits, show a feasible change to runtime or count and let the user choose.
2. Write cumulative film ranges with the end excluded. Reset each prompt to `00s`. For 40 seconds in four generations, the film ranges are 0–10, 10–20, 20–30 and 30–40. Each prompt has ten cues from `00s` through `09s`. For 90 seconds in two supported 45-second runs, both prompts end at `44s`. Count each second once, with a camera decision, action and transition.
3. Read every attack in film order using [the fight library](combat-library.md). A cut, a different attacker, a changed hand or an intervening dodge never resets a family. Use each family once by default. A second use requires a different attack between uses, a clear setup on the first and a payoff on the second. Replace every third use.
4. Match each outgoing pose, direction and accumulated damage to the next opening. Check every break against its cause and every later appearance. Mark contact and release separately. Keep contact under one second, usually one drawing for a fast hit. For a first-knee loss, inspect every earlier low pose. Only the losing knee touches at the deciding beat. Leave room for the result and aftermath.

Run [a recovery audit](unarmed.md#movement-and-recoil) for chaotic fights. Compare the planned and visible contact spacing. The timing checker cannot see poses, momentum, a frozen body or a false launch.

## Optional local commands

Run from the folder containing `SKILL.md` with Python 3.8+ and no extra packages. The numbers below are examples. Supply verified limits yourself. `--model` records a label. Neither tool queries a provider, sends prompts or inspects the footage.

```sh
python3 scripts/plan.py 40 4 --min 5 --max 15 --output plan.json
python3 scripts/plan.py 41 4 --min 5 --max 15
python3 scripts/plan.py 90 2 --allowed 15 30 45 --output pair.json
python3 scripts/check_plan.py pair.json --prompts 01.txt 02.txt
```

The first two numbers are exact whole seconds and generations. The 41-second example returns 11, 10, 10 and 10. Combine `--allowed` with bounds to intersect their limits. Without limits the result is arithmetic only. Use `--fps` for a whole-number editorial clock, default 24. Keep fractional frame rates and trims on the actual edit timeline. The planner prints the clocks and writes JSON only to a new file if requested. An impossible split produces an error and a feasible alternative without changing the brief.

Keep the original targets in the JSON when editing clip lengths. Run `check_plan.py` again to recompute the clocks. For optional `--prompts`, supply one UTF-8 text file per clip in order. Each cue occupies a line such as `00s Track back as the gate opens.` The form `01s @04+16 Pan with both impacts.` marks separate contacts on frames 4 and 16 within second 1. At 24 fps, valid indices run from 0 through 23. The checker verifies cue order, coverage, nonempty text and marker ranges. An archived prompt pair can pass these timing checks even if it repeats attacks the current rules would reject.

## Check an edited fight

Extend each clip with `in`, `out` and `events`. Save this example as `fight.json` and run `python3 scripts/check_plan.py fight.json --combat`.

```json
{
  "seconds": 8, "generations": 2, "fps": 24, "min": 3, "max": 5,
  "finish": {"s": 2, "f": 8, "knee": "Bo", "win": "Aya"},
  "clips": [
    {
      "seconds": 4,
      "in": {"pose": "Aya left, Bo right, both standing", "damage": []},
      "out": {"pose": "Aya springs right off rail, Bo braces", "damage": ["rail bent"]},
      "events": [
        {"s": 0, "f": 15, "by": "Aya", "target": "Bo", "family": "foot sweep",
         "result": "miss", "setup": "Bo hops as soon as Aya looks down."},
        {"s": 2, "f": 4, "by": "Bo", "target": "Aya", "family": "shoulder charge",
         "result": "hit", "frames": 1},
        {"s": 2, "f": 13, "damage": "rail bent"}
      ]
    },
    {
      "seconds": 4,
      "in": {"pose": "Aya springs right off rail, Bo braces", "damage": ["rail bent"]},
      "out": {"pose": "Aya standing left, Bo kneeling right", "damage": ["rail bent"]},
      "events": [
        {"s": 1, "f": 16, "by": "Aya", "target": "Bo", "family": "foot sweep",
         "result": "hit", "frames": 1, "payoff": "Aya looks down early and sweeps as Bo lands."},
        {"s": 2, "f": 8, "knee": "Bo", "win": "Aya"}
      ]
    }
  ]
}
```

- Record events in time order. Both local second `s` and frame within it `f` start at zero. List each attack separately, including each part of a combination. For `hit`, `block` or `clash`, mark first contact and give the positive hold length in `frames`. For `miss`, `feint` or `interrupted`, mark commitment and omit `frames`. Use an empty list for a clip with no events.
- Use one stable `family` per movement. Keep names, optional `hand` and effects separate. Standardize synonyms before counting. Record each permanent change once as a `damage` event and carry its ID in every later state, even offscreen. Copy the outgoing pose exactly into the next entrance.
- For a deciding beat, put the planned local time and outcome in `finish` and repeat it once as an event in the last clip after combat. Omit `knee` from both for a different victory rule. Omit both the finish and its event for an unresolved fight.
- Fight fields activate ledger checks automatically. `--combat` also catches a missing ledger. Combining it with `--prompts` requires every contact onset to match an `@` marker. Checks stop at the first error. Rerun after fixing it.

Compare the ledger with the actual prose and the finished edit. The scripts cannot recognize an omitted move, determine whether two named families look alike, judge the payoff or see a knee touch the ground.
