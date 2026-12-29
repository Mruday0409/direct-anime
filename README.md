# Direct Anime

**Version 1.3** · Anime stills, manga and timed video direction for ChatGPT, Codex and Claude.

[**Download the installable skill ZIP**](https://github.com/Mruday0409/direct-anime/raw/refs/heads/main/direct-anime.zip) · [Read the skill](direct-anime/SKILL.md) · [Use without installing](#use-without-installing) · [Try a first scene](#try-a-first-scene)

Direct Anime helps you take a scene from a brief to an approved image, then carry its characters, camera positions and physical changes into a manga page or video prompts. You can also stop at a single illustration or ask for a correction to one detail.

> **Start here.** Download the file called `direct-anime.zip` above. GitHub’s green **Code → Download ZIP** button packages the whole repository, including this manual. If you already downloaded that larger archive, extract it once and find `direct-anime.zip` inside.

## Choose your setup

| Where you work | What to use |
| --- | --- |
| [ChatGPT with Skills](#chatgpt-with-skills) | Upload the [skill ZIP](https://github.com/Mruday0409/direct-anime/raw/refs/heads/main/direct-anime.zip). |
| [ChatGPT Project or a regular chat](#use-without-installing) | Add the [portable guide](Direct-Anime-Guide.txt) and [project instructions](Project-Instructions.txt). |
| [Claude](#claude) | Upload the same skill ZIP. |
| [Codex](#codex) | Install the [direct-anime folder](direct-anime/) with its references and scripts. |

The assistant follows these instructions using the tools available in your account. You can get a written image prompt even if the chat cannot render images. Video generation happens in your chosen video app. The skill does not train a model, provide model access or spend generation credits.

## Install

### ChatGPT with Skills

1. Download `direct-anime.zip` and keep it compressed.
2. In the ChatGPT sidebar, open **Plugins → Skills → Add → Upload from your computer**.
3. Choose the ZIP, review any scan results and check that Direct Anime appears in your skills.
4. In a new chat, type `@` and choose Direct Anime if the selector appears. Paste the [test prompt](#try-a-first-scene).

Availability depends on your workspace. If the Skills tab is missing, use the project steps below. [OpenAI’s Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

### Use without installing

**For a reusable ChatGPT Project**

1. Open [Direct-Anime-Guide.txt](Direct-Anime-Guide.txt) on GitHub and use **Download raw file**. Create a project in ChatGPT and add the downloaded text file as a project source.
2. Open [Project-Instructions.txt](Project-Instructions.txt), copy its contents, and paste them into **Project settings → Instructions**.
3. Start a new chat inside that project. Add your own character and style references there.

**For a single chat**, attach the guide and paste the project instructions followed by your request. Keep a copy of the approved image and project notes for later chats. [OpenAI’s Projects guide](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### Claude

1. Download `direct-anime.zip`. Check that skills and file creation are available in your account.
2. Go to **Plugins → Add → Upload plugin** and choose the ZIP. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**.
3. Confirm the skill is enabled. Start a chat with “Use Direct Anime” and your scene description.

See [Anthropic’s setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for account settings.

### Codex

**With the skill installer**, paste the following into Codex.

```text
Use $skill-installer to install the skill at https://github.com/Mruday0409/direct-anime/tree/main/direct-anime
```

**Manual installation** also works. Extract `direct-anime.zip` and copy the complete `direct-anime` folder to one of these locations.

| Scope | Expected path |
| --- | --- |
| All your Codex projects | `~/.agents/skills/direct-anime/SKILL.md` |
| A single Git project | `<project-root>/.agents/skills/direct-anime/SKILL.md` |

On a Mac, press **Command + Shift + G** in Finder to open `~/.agents/skills/`. Create missing folders if needed. Keep `agents/`, `references/` and `scripts/` next to `SKILL.md`. Choose one install method to avoid duplicate copies.

Start a new chat and mention `$direct-anime`. Restart Codex if it does not appear. [OpenAI’s skill locations and invocation guide](https://learn.chatgpt.com/docs/build-skills)

## Try a first scene

This test needs no uploaded reference. It asks for a prompt only, so you can test setup without generating an image.

```text
Use Direct Anime. Give me only one image prompt for a wide 16:9 anime still.
Two adult friends spot each other across a bakery at dawn. The baker stands
on the left with a tray of rolls. The visitor holds a folded yellow umbrella
on the right. Keep both full figures visible. Their eyes meet across the aisle.
Use tapered ink, two cel shadows and warm edge light.
```

**What to check** — The response should be one still prompt. Look for a readable pose, correct eyelines, sensible hand positions and consistent lighting. The assistant should skip questions about video length and audio for this task.

## User manual

### 1. Give each reference a job

Upload only images you have permission to use. Keep personal references in your own chat or project. A fresh chat needs the approved pictures if you want it to match a specific design.

```text
Use Direct Anime. Image 1 controls the face and hair. Image 2 controls
the outfit. Image 3 controls only the ink, shading and lighting.
Keep the scene in the bakery. Make one landscape opening image, check
the eyes, hands and tray, then stop for approval.
```

If the first result needs work, name the one thing to change and what must stay fixed.

```text
Keep the approved face, clothing, framing, light and umbrella.
Fix only the baker's gaze so it meets the visitor's eyes.
Show the revised image and stop.
```

### 2. Build a manga page

```text
Use the approved opening. Create one page with four different moments.
The bell moves, the visitor recognizes the baker, the tray tilts and
the visitor catches one falling roll. Keep the umbrella in the same
hand and leave one gap on the tray after the catch. Stop after the page.
```

Keep the clean opening image separate from a multi-panel page. Use the clean image in a video tool's start-frame field. Use a storyboard as a reference only when the selected model supports that role.

### 3. Direct a multi-clip video

Name the app, exact model, mode, supported clip lengths, aspect ratio, intended voices and desired ending. A screenshot of the controls helps if the available durations are unclear.

```text
Use Direct Anime. Plan a 40-second film in two consecutive 20-second
clips at 16:9. My video app supports 20 seconds and extension.
Ask only for missing choices. Start with one still for approval.
After approval, give me one paste-ready prompt per clip, matching
the hand position, camera motion and sound across the cut.
Keep the detailed 24 fps frame plan separate.
```

For this example, clip A covers film seconds 0–20 and clip B covers 20–40. Both prompts start their own clock at zero. At 24 fps the plan has 480 frames per clip and 960 overall. Treat individual frame timings as directing targets. Review the actual output before extending it.

- **If the app accepts a previous video**, use the actual first clip in its continuation mode and describe the next action.
- **If it accepts only a start image**, use the last clean frame of clip A. Tell the assistant which way the camera and subject are still moving.
- **If the join looks wrong**, compare the last few frames of A and first few of B for pose, scale, shadows, damaged objects and sound. Fix the first mismatch before retiming later shots.

### 4. Direct action and review a retake

```text
Two adult rivals spar on an empty rooftop. Keep both fighters in the
wide view during the first exchange. Let the defender move before the
punch finishes. For a clean miss, show sky between fist and face.
For a block, show one ink contact frame, a pressure arc on release,
then separated silhouettes. Loose grit follows the pressure wave.
The cracked parapet must still be visible in the last shot.
```

For a review, attach your output, the prompt and an approved still. Point to the first problem by time. Try “At 00:07 the railing repairs itself. Preserve the first six seconds and correct the damaged railing in later shots.” For a reference study, say which movement or camera decision you want to learn and ask for an original variation.

### 5. Resume in a fresh chat

Ask for a compact [project record](direct-anime/references/records.md) listing approved references, rejected changes, character positions, damaged objects, sound and the next step. Save it with your images. Reattach the current record and references when switching assistants.

## Optional tools

Most people can skip this section. The four local helpers are in [scripts](direct-anime/scripts/). Run the examples from the repository root with Python 3. The footage inspector also needs FFmpeg and ffprobe.

```sh
python3 direct-anime/scripts/plan.py 40 2 --allowed 20 --fps 24 --output plan.json
python3 direct-anime/scripts/check_plan.py plan.json
```

The planner creates a new file. Choose a fresh filename on subsequent runs. The example supplies its own duration limit. The script does not check the video provider's settings.

| Tool | Purpose |
| --- | --- |
| [plan.py](direct-anime/scripts/plan.py) | Split whole seconds across supported generation lengths. |
| [check_plan.py](direct-anime/scripts/check_plan.py) | Check a schedule, optional combat records and prompt timing. |
| [inspect_clip.py](direct-anime/scripts/inspect_clip.py) | Inspect a local clip for timing and possible held frames. |
| [join_srt.py](direct-anime/scripts/join_srt.py) | Combine consecutive subtitle files using the supplied durations. |

See [validation examples](direct-anime/references/validation.md) for the expected formats.

## Troubleshooting and updates

| Symptom | Fix |
| --- | --- |
| Upload reports a missing skill | Use the [installable ZIP](https://github.com/Mruday0409/direct-anime/raw/refs/heads/main/direct-anime.zip). Inside it, look for `direct-anime/SKILL.md` exactly one folder deep. |
| The assistant asks for a film length for a still | Start with “Use Direct Anime for a single still only.” Check that the current skill or guide is loaded. |
| The face or style changes | Attach the last approved image and label each reference by role. Specify the one detail to revise. |
| The chat returns text when you expected a picture | Check that your chat has an image tool. Otherwise use the returned prompt in your preferred image generator. |
| The assistant uses old instructions | Keep one active copy. Replace the old installation or update the guide and instructions in your project. |

Share [this repository](https://github.com/Mruday0409/direct-anime) for the manual or the [direct ZIP link](https://github.com/Mruday0409/direct-anime/raw/refs/heads/main/direct-anime.zip) for installation. Personal project files stay with you.
