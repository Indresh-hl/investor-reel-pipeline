# Investor Reel Pipeline — Agent Entrypoint

This repository is a **self-contained, cross-platform short-form video studio** (`1080x1920 @ 30fps` H.264/AAC MP4) starring the illustrated Investor presenter.

- **Primary Orchestrator Skill:** Read `skills/reel-pipeline/SKILL.md` whenever asked to create a reel, make Video #N from the 20-video matrix, or convert a researched topic into a video.
- **Included Standalone Skills:**
  - `skills/short-form-scriptwriter/SKILL.md` *(unchanged core retention & hook auditor — DO NOT merge or alter)*
  - `skills/trading-character-reel-director/SKILL.md` *(4-mode A-Roll/B-Roll visual & sprite direction + Step 4 schema locking)*
  - `skills/gemini-tts-voiceover-director/SKILL.md` *(Google AI Studio `gemini-3.8-flash-tts` 3-part screenplay generator)*
- **Bundled Visual & Research References (`skills/reel-pipeline/references/`):**
  - `00_Visual_Direction_&_Camera_Grammar.md`
  - `01_20_Video_A_Roll_B_Roll_Staging_Matrix.md`
  - `02_Niche_&_Style_Research_Digest.md` *(includes grounded trading scriptwriting methodology & tool stack)*
  - `03_Visual_QA_Playbook_&_Postmortem_Learnings.md`
  - `video_01_episode_schema.json` *(working Video #1 benchmark schema)*
- **Bundled Sprites & Zero-Dependency Renderer:** `assets/investor/` (`14` PNGs), `assets/impulse/` (`2` secondary contrast PNGs), and `skills/reel-pipeline/scripts/` (`doctor.py`, `analyze_audio.py`, `validate_schema.py`, `prepare_render_data.py`, `stage.html`, `render_reel.mjs` using `Python 3` + `Node.js` + headless Edge/Chromium CDP + `FFmpeg`).
- **Hard Rule:** Always pause after Step 2A (spoken script) for user approval, and pause after Step 3 (TTS prompt) until the user provides the generated audio recording.
