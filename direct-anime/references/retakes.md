# Retakes, joins and delivery

## Read the actual history

Make a short record of the latest instruction, earlier choice it replaces, best prior shot, current defect with timestamps, and the proposed test. Pin the aspect, active cast, what may decide the outcome, permanent changes, language and credit limit. Do not accidentally carry a rejected plot device into a compact prompt, sound cue, reference or final composition. Preserve the best performance across versions when editing is in scope. Never overwrite the originals.

Compare three different things. The written prompt shows intent. The raw file shows what the model returned. The edited version may include overlays, sound replacement and shots from another take. An enabled option or verbatim submission must be verified before claiming it was used. Separate a recorded fact from speculation about why a model made a choice. A single lucky output cannot establish that a phrase is reliable or explain a moderation decision.

## Show a change that must persist

1. Establish owner and original state. For an object leaving a hand, show the hand and object together.
2. Preserve a clear outline of the release. One direction, one center of force. Let the camera inherit its trajectory.
3. Film the object settling in an uncluttered patch. Separate limbs, shoe tips, props and their shadows. The object stops while a different detail moves. Give the audience time to identify it.
4. On the next moving medium view, show what is now absent and what still works. Recheck after a wipe, power change, angle reversal and in the last frame. A crop can hide an error without proving continuity.

## Join separately generated clips

- Give each clip a complete dramatic change. Repeat the exact state, lighting, grip, facing, injuries, remaining actors and sounds at the next opening. Explicitly assign a starting position to a character hidden in a close-up.
- For damaged locations, carry [the state of each landmark](destruction.md) into the next generation even if the join shows only a face or sky. Verify the first returning wide and the closing shot. An intact location reference can contradict a later scene.
- If a supplied endpoint changes the drawing or repeats the action, follow [the end-frame comparison](style-and-tempo.md) before reusing it. Check an actual exit picture against the next first shot.
- Use a clean frame on a moving beat as the shared endpoint when supported. Start the next clip with the same file. Inspect the actual last and first frames. Compare line weight, face proportions, shadow shapes and costume colors to the approved look at a similar scale and light. A clean earlier frame can avoid passing a distorted pose or drawing change into the next clip. Match the edit to that point. Use a motivated cut between incompatible poses.
- Carry one sound or movement through the edit. Remove duplicate stills only after checking the frames. Measure any trimmed duration and shift subtitles accordingly. For per-second prompts restart at 00 for each generation. Also keep absolute program time for editing. Avoid repeating a spoken call across the join.
- Reserve irreversible state changes for a clear sequence. Use a local lead-in, contact and consequence in a single clip. Avoid ending on a featureless flash. Keep clean pictures and dialogue sources for later corrections.

## Caption contract

Choose the requested delivery. If on-screen translations are requested directly in the generation, specify the exact line, speaker, language, placement and start. Permit that text explicitly and remove contradictory bans on all text. For an editable or reliably spelled final, generate a clean plate when allowed, then add titles in post. Check whether captions already exist before adding another layer. An SRT next to an MP4 does not by itself guarantee visible text.

After rendering, listen to the actual language and retime each translated cue to the delivered line. Do not caption an absent line. Restore it first if required. Check readability on a small screen. Keep captions off important hands and mouths. Inspect an encoded frame from the first, middle and last cue and at each join, then play the encode with subtitle tracks off to confirm a requested burn-in. Keep the sidecar for editing. Distinguish a timing plan from a checked transcript.

For sequential, untrimmed clips with single-speaker SRT tracks, run the following from the skill directory. Each duration in seconds is the actual length of that clip. Retiming after a cut must happen before this step.

```sh
python3 scripts/join_srt.py joined.srt 12.5 clip-a.srt 9 clip-b.srt
```

The helper checks cue order, overlap and bounds, then offsets each file by the preceding durations. It cannot verify performance, text accuracy or actual audiovisual sync. Use a separate track or a manual edit for simultaneous speakers.
