---
name: reel-pipeline
description: >-
  End-to-end 5-step orchestrator workflow for creating Investor-character trading Reels/Shorts
  (1080x1920 @ 30fps MP4). Self-contained and cross-platform (Windows, macOS, Linux, Cloud;
  Antigravity and Codex). Coordinates short-form-scriptwriter (with mandatory script-approval stop),
  trading-character-reel-director, gemini-tts-voiceover-director, post-audio episode_schema.json
  locking, and the bundled Node/Headless-Chromium/FFmpeg renderer. Use whenever the user says
  "/reel-pipeline", asks to make Video #N from the 20-video trading matrix, or provides a topic
  for an Investor-character short-form video.
---

# Reel Pipeline (5-Step Trading Reel Production Workflow)

Self-contained, cross-platform workflow for producing illustrated **Investor-character** short-form vertical reels (`1080x1920 @ 30fps`, editorial cream grid paper `#F6F2E9` + dark/crimson `B-ROLL-FULL` cutaways + vector Evidence Cards + `-14` to `-16 LUFS` audio).

> [!IMPORTANT]
> **Hard Boundaries & Mandatory Stopping Gates**
> - **NEVER modify** `short-form-scriptwriter/SKILL.md` or any user research folders.
> - **Gate 1 (After Step 2A):** **STOP after writing the spoken script** so the user can inspect and approve the exact spoken wording before any visual direction or TTS formatting begins.
> - **Gate 2 (After Step 3):** **STOP after outputting the Gemini 3.8 TTS copy blocks** and wait for the user to upload the generated audio file (`.wav` / `.mp3` / `.m4a`).
> - **No Premature JSON:** **Do NOT create `episode_schema.json` in Step 2.** Build `video_<NN>_episode_schema.json` **ONCE in Step 4** (`timing_status: "AUDIO_LOCKED"`) from the measured `.wav` frames and silence pauses.
> - **Read Specialist Skills First:** Read each companion `SKILL.md` and visual style digest before executing its step so visual grammar, pause discipline, and viseme rules stay 100% consistent across any machine or account.

---

## Portable Bundle Layout (Relative to This `SKILL.md`)

Let `<SKILL_DIR>` be this skill folder and `<BUNDLE_ROOT>` be `../..` from `<SKILL_DIR>`:

- **Companion Skills (Read Before Executing Each Step):**
  - Step 2A Scriptwriting Core: [short-form-scriptwriter](../short-form-scriptwriter/SKILL.md)
  - Step 2B & Step 4 Visual Director: [trading-character-reel-director](../trading-character-reel-director/SKILL.md)
  - Step 3 Voiceover Director: [gemini-tts-voiceover-director](../gemini-tts-voiceover-director/SKILL.md)
- **Bundled Visual Style, Niche & Schema References:**
  - Camera & Staging Grammar: [00_Visual_Direction_&_Camera_Grammar.md](references/00_Visual_Direction_&_Camera_Grammar.md)
  - 20-Video Matrix: [01_20_Video_A_Roll_B_Roll_Staging_Matrix.md](references/01_20_Video_A_Roll_B_Roll_Staging_Matrix.md)
  - Niche & Visual Research Digest (Mandatory First Read on New Machines): [02_Niche_&_Style_Research_Digest.md](references/02_Niche_&_Style_Research_Digest.md)
  - Gold-Standard Schema Template (Video #1): [video_01_episode_schema.json](references/video_01_episode_schema.json)
- **Bundled Investor Sprites (`14` PNGs, `1200x896`):** `../../assets/investor/` (automatically discovered by `scripts/doctor.py`)
- **Bundled Cross-Platform Pipeline Scripts (`scripts/`):**
  - `scripts/doctor.py` — Auto-discovers Python, Node.js, FFmpeg, headless Chromium/Edge/Chrome, and 14 sprites (`--install` attempts package-manager install; never crashes silently in restricted sandboxes)
  - `scripts/analyze_audio.py` — Converts/normalizes audio to `24kHz` mono 16-bit PCM `.wav`, reports exact duration, `round(D * 30)` frame count, levels, and silence pauses (`>= 4f`)
  - `scripts/validate_schema.py` — Validates `AUDIO_LOCKED`, WAV frame-count match (`±2f`), contiguous scenes, sprite filenames, `B-ROLL-FULL` character=`null`, blink ranges, supported card components, and SFX cues
  - `scripts/prepare_render_data.py` — Generates procedural Web Audio / PCM sound effects + bakes white-matte alpha sprite sheets
  - `scripts/stage.html` — High-DPI `1080x1920` deterministic HTML5 renderer (Warm Grid Paper `#F6F2E9`, 4 camera modes, Evidence Cards, exterior flood-fill keyed sprites)
  - `scripts/render_reel.mjs` — Portable CDP frame capturer + FFmpeg muxer (`--preview` and full MP4 export; zero npm dependencies)

### Project Output Directory Convention
If the active workspace already has a `visual production/` folder, write deliverables there (`visual production/{audio,output,<doc>_Director_Script.md,<doc>_Gemini_3_8_TTS_Voiceover.md,video_<NN>_episode_schema.json}`). Otherwise use `<workspace>/reel_output/` cleanly.

---

## Step 0: Environment Preflight (First Run on Any Machine)

Run the bundled dependency check before starting production or before rendering:

```bash
python "<SKILL_DIR>/scripts/doctor.py"
```

- On Windows/macOS/Linux where `python3` or custom paths exist, invoke `python3` or `python`.
- If `Node >= 18`, `FFmpeg`, or a Chromium-based browser (`Edge`, `Chrome`, `Chromium`, `Brave`) is missing on a local machine, offer/run auto-install:
  ```bash
  python "<SKILL_DIR>/scripts/doctor.py" --install
  ```
- If running in a restricted/offline sandbox without sudo/package-manager permissions, stop before Step 5 and report the exact missing tool name(s) from `doctor.py`. Steps 1–3 require no local binaries.

---

## Step 1: Topic, Research Digest & Visual Style Alignment

1. Read [02_Niche_&_Style_Research_Digest.md](references/02_Niche_&_Style_Research_Digest.md) and [00_Visual_Direction_&_Camera_Grammar.md](references/00_Visual_Direction_&_Camera_Grammar.md) so the tone (anti-hype analytical truth-teller for `NQ/ES`, `EURUSD/XAUUSD`, `BTC/SOL`) and visual grammar match the channel baseline.
2. If the user picks Video `#N` from the 20-video series, read [01_20_Video_A_Roll_B_Roll_Staging_Matrix.md](references/01_20_Video_A_Roll_B_Roll_Staging_Matrix.md).
3. If the user brings a custom topic or research notes, extract the contrarian thesis, concrete proof numbers (`$` / `%` / `R` or domain units), causal mechanism (`BUT` / `THEREFORE`), and seamless loop bridge.
4. Assign `<NN>` and slug (`video_<NN>_<slug>`).

---

## Step 2A: Write & Audit Spoken Script -> STOP FOR USER APPROVAL

1. Read [short-form-scriptwriter](../short-form-scriptwriter/SKILL.md).
2. Draft the tight spoken script (`~115–145` words for `~42–55s` @ `~155–165 WPM`, Flesch-Kincaid Grade 4–6, zero guru clichés, seamless Question-Loop ending).
3. Audit against all **10 Checkpoints** and the **6-Dimension Scorecard (`>= 26/30`)**.
4. Output **ONLY** the clean spoken script, word count/estimated runtime, hook options (if relevant), and verification score, then **STOP**. Ask the user to approve or adjust lines before continuing to Step 2B and Step 3.

---

## Step 2B + Step 3: Creative Director Shot List + Gemini 3.8 TTS Prompt -> STOP FOR AUDIO

*Run ONLY after the user approves the Step 2A spoken script:*

1. Read [trading-character-reel-director](../trading-character-reel-director/SKILL.md) (**Phase A**).
2. Write `<OUT_DIR>/video_<NN>_Director_Script.md` containing Camera Modes (`A-ROLL-CENTER`, `HYBRID-CORNER`, `B-ROLL-CIRCLE`, `B-ROLL-FULL` with `~80–90%` character visibility), Top Headlines, progressive Evidence Card states, exact sprite pose keys (`00_base`, `07_pose_point`, `08_pose_explain`, `09_pose_shrug`, `10_pose_thumbs_up`, `11_pose_wave`), and SFX cues.
   - **Check:** Do **NOT** create `video_<NN>_episode_schema.json` here.
3. Read [gemini-tts-voiceover-director](../gemini-tts-voiceover-director/SKILL.md).
4. Write `<OUT_DIR>/video_<NN>_Gemini_3_8_TTS_Voiceover.md` converting the approved wording verbatim (never dropping words, expanding symbols like `$2,450` -> `twenty-four fifty`, `-1.5R` -> `minus one-point-five R`, `NQ` -> `N-Q`, `0.5%` -> `half a percent`) into multi-block Gemini 3.8 Flash TTS cues (`[style]`, `<short pause>`, `<medium pause>`, `<long pause>`) with **ZERO trailing pause** on the Loop Bridge.
5. Present the copy-paste Google AI Studio Speech Blocks in chat and **STOP to wait** for the user's audio recording.

---

## Step 4: Inspect Audio & Lock `episode_schema.json` (`AUDIO_LOCKED`)

*Run when the user provides the recorded voiceover:*

1. Normalize & inspect the uploaded audio in one command:
   ```bash
   python "<SKILL_DIR>/scripts/analyze_audio.py" "<input_audio>" --out "<OUT_DIR>/audio/video_<NN>_narration_raw.wav" --json
   ```
   Record the exact `duration_seconds`, `duration_frames` (`round(D * 30)`), and every detected silence pause window (`>= 4f` RMS `< 0.012`).
2. Read [video_01_episode_schema.json](references/video_01_episode_schema.json) as your exact structural template, and follow **Phase B** of [trading-character-reel-director](../trading-character-reel-director/SKILL.md).
3. Author **`<OUT_DIR>/video_<NN>_episode_schema.json`** ONCE with `"timing_status": "AUDIO_LOCKED"`:
   - `raw_narration_file`: relative path from the JSON to `audio/video_<NN>_narration_raw.wav`
   - Contiguous `scenes` spanning `0` to `duration_frames - 1`
   - Every detected pause window mapped into `character.rest_mouth_frames` so the Investor closes his mouth cleanly during breaths/silences
   - `blink_frames`: natural `3–4f` holds every `~2.7–3.9s` using `"06_eyes_blink_optionA - Blink Gesture (Closed Eyelid Curves Inside Glasses Frames).png"`, never overlapping `B-ROLL-FULL` scenes
   - Evidence `card.events` (`4–6f` reveals) + `sfx` cues + tightly timed `captions`
4. Validate before rendering:
   ```bash
   python "<SKILL_DIR>/scripts/validate_schema.py" "<OUT_DIR>/video_<NN>_episode_schema.json"
   ```
   Fix any reported errors until `validate_schema.py` passes with `0` errors.

---

## Step 5: Preview QA, Code Render & Loudness Verification

1. **Card Support Check:** Confirm every `card.component` used in `video_<NN>_episode_schema.json` renders cleanly in `<SKILL_DIR>/scripts/stage.html` (using the generic `card.data` contract documented in `stage.html`, or by adding a clean new template if needed before rendering).
2. **Preview QA (`--preview`) — Mandatory Before Full Export:**
   Pick 4–6 representative frames covering each camera mode (`B-ROLL-FULL`, `A-ROLL-CENTER`, `HYBRID-CORNER`, `B-ROLL-CIRCLE`) and climax state updates:
   ```bash
   node "<SKILL_DIR>/scripts/render_reel.mjs" --preview "<OUT_DIR>/build/preview" "<f1,f2,f3,f4>" "<OUT_DIR>/video_<NN>_episode_schema.json" "<OUT_DIR>/output/video_<NN>_<slug>.mp4"
   ```
   Visually inspect **every rendered `preview_f*.png`** with `read_file` to verify zero caption/badge overlaps, readable `64–96px` card numbers, clean alpha matte edges, and proper safe-area margins (`x: 96–900`, `y: 200–1680`). Fix any layout/overlap issues before running the full render.
3. **Full Render (`1080x1920 @ 30fps` H.264/AAC):**
   ```bash
   node "<SKILL_DIR>/scripts/render_reel.mjs" "<OUT_DIR>/video_<NN>_episode_schema.json" "<OUT_DIR>/output/video_<NN>_<slug>.mp4"
   ```
   (`render_reel.mjs` automatically runs `doctor.py`, `validate_schema.py`, `prepare_render_data.py`, headless CDP capture, and FFmpeg muxing with `-15 LUFS` loudness normalization.)
4. **Post-Render Audio & Stream Verification (Mandatory):**
   ```bash
   ffmpeg -y -i "<OUT_DIR>/output/video_<NN>_<slug>.mp4" -af loudnorm=print_format=json -f null -
   ```
   Confirm `1080x1920`, `30 fps`, exact match to `.wav` duration, integrated loudness `-14.0` to `-16.0 LUFS`, and true peak `<= -1.0 dBTP`. Deliver the clickable `file:///` link to the final MP4.
