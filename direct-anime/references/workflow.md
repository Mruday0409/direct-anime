# Video workflow and review

## Choose the least complicated useful input

- Use text alone to explore a premise or style when composition and identity are open. For a precise opening, use one clean full-bleed image at the delivery aspect. Show the intended movement already beginning with space to continue. Check hands, faces, costume, lighting, object count and edge crops. A flawed starting drawing can survive into the whole clip.
- Use two endpoints when the desired ending is essential and the compositions share plausible geometry. Give a physical route between them. Very different layouts can cause interpolated drifting or a forced return. Leave the end open when the priority is an unpredictable burst, evolving camera or multi-shot scene.
- Use separate subject, place and prop references if the model offers that mode. Assign one job to each. For two slots choose the two biggest uncertainties, such as the lead’s identity and the stage with both actors. Remove conflicting costumes or weapon states. Do not assume that reference slots and frame slots combine.
- A manga page is useful for timing, expression, eyeline, panel order and contrast. Translate it into sequential actions. Separate the single best panel if needed, recompose the sides into the target aspect, restore hidden body parts, remove lettering and check which way everyone faces. A board may be used in a true reference mode as a deliberate experiment. Page endpoints can put borders, text, portrait shape and multiple versions of a person on screen.
- For a long film, maintain a clean identity sheet plus the last accepted state. Use the preceding outgoing frame when motion continues smoothly. Use the identity sheet with a fresh staging image when angle or scale changes substantially. Do not propagate a mangled intermediate pose.

## Write what changes

Describe duration, framing, immediate action, immutable facts and the scene’s single change. Then write [one cue per local second](prompt-format.md) by default with who acts, how the camera responds, what changes and what we hear. End with a short list of likely visible failures. Long inventories of contradictory restrictions can crowd out the actual performance. Use a negative field only if present. For a request to avoid long holds, supply an action that should continue, such as a finger tightening around a ticket.

If the user has one attempt, check dimensions, input roles, duration, current model availability, displayed cost and the actual text before submission. Do a no-cost paper read first. Hide the middle image. If the beginning and end alone cannot show what changed, revise the staging. Do not assume a promotion, batch limit or free retry. Model settings differ by deployment.

## Diagnose the first failure

- Portrait when wide was wanted. Inspect actual MP4 dimensions and rotation, source shape and input mode. Use a true landscape opening. If only the old take exists, a manual pan-and-scan may work for a detail. Cropping cannot recover offscreen actors.
- Flat travel. Replace an unchanging pose with an explicit push, contact landmark, loaded hip, changing distance and delayed cloth. Separate the camera path from the subject path. Use a fixed shot to test if necessary.
- Same face keeps changing. Resolve contradictory inputs. Compare clean frames before and after a turn. Reduce the complexity of the turn or hide the transition behind a motivated foreground object. Keep a stable hairline and gaze.
- Lost prop or extra limb. Audit the supplied image first. Simplify crowded contact. Reframe the hand, separate silhouettes and remove ambiguous duplicates in the reference. Keep a clean outgoing pose.
- Mushy speed. Preserve one high-contrast anchor or an empty destination. Reduce visual clutter at the result. For lag, check the actual file for repeated frames or irregular timestamps before blaming animation. A deliberate hold with continued secondary action may be a valid choice.
- Thin audio or dialogue drift. Separate sound layers and align the most important onset first. Check the timing at both ends and any transcoding step.
- All motion, no story. Remove a repeated exchange. Spend that time on the changed prop, reaction or decision that explains the next event.

## Test, edit and deliver

Make one easy-to-falsify prediction per take. Keep source, duration and model fixed while changing one variable. Score story, identity, movement, space, sound and intended feeling separately. Use 0 for broken, 1 for usable with editing and 2 for convincing on the first watch. A severe failure in a required category takes priority over the sum. If a clip works for five seconds, save those seconds with enough material for a cut.

For generality, test at least three unrelated scenes when resources permit. A speed test asks who has control afterward. A dialogue test asks what was left unsaid. A comedy test asks when the viewer understood the joke. Preserve the choices that explain the result and identify model-dependent failures. Log model version, prompt, inputs, settings, costs if known, outcome and one change for a retry.

Cut for performance before grading and upscaling. Match exposure and black levels between shots, check skin and accent colors, then match grain and line weight. Avoid smoothing away deliberate held drawings or inventing in-between weapons with interpolation. Check the final dimensions, duration, playback time base, sound sync and first and last frame in the encoded file. Keep textless masters and editable sound tracks where possible.

## Inspect a local clip

From the skill folder run `python3 scripts/inspect_clip.py INPUT.mp4 --csv measurements.csv` using a new output filename. The CSV is optional. Add `--tools PATH` for a directory containing FFmpeg and ffprobe if needed. The script reads display aspect, original frame times and changes on a 96 × 54 grayscale proxy. It does not render, upload or alter the video.

An isolated brightness peak is a frame more than 60 levels above both neighbors. Low motion is a consecutive run with mean absolute grayscale change at most 0.8 per frame, lasting at least 0.30 seconds by default. Adjust duration with `--hold 0.5`. These are search heuristics. Grain, mouth movement, cadence, encodes, background scroll and hue changes can mislead them. Inspect neighboring frames and listen at normal speed. The research edition’s RGB-based luma and this portable grayscale tool can give slightly different levels. Neither is a photosensitivity safety test.
