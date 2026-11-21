# Investor Reel Pipeline (`1080x1920 @ 30fps`)

A self-contained, cross-platform (`Windows / macOS / Linux / Cloud`) **Antigravity Plugin + Codex Skill Bundle** for producing short-form trading & finance Reels/Shorts (`NQ/ES`, `EURUSD/XAUUSD`, `BTC/SOL`) starring the illustrated **Investor** character on editorial cream grid paper (`#F6F2E9`) mixed with adaptive dark/crimson `B-ROLL-FULL` cutaways and progressive Evidence Cards.

## 5-Step Production Workflow (`reel-pipeline`)

1. **Step 1 — Topic & Style Alignment:** Selects Video `#N` from the 20-video matrix or ingests research notes, grounded in the bundled Niche & Visual Research Digest and Camera Grammar.
2. **Step 2A — Spoken Script + Mandatory Approval Gate:** Drafts and audits the retention script via `short-form-scriptwriter` (`10/10` checklist, `>= 26/30` scorecard), then **stops** for your review before any visual direction or TTS formatting begins.
3. **Step 2B + Step 3 — Creative Direction + Gemini 3.8 TTS Sheet + Audio Gate:** Produces the `Phase A` Creative Director shot list (no premature JSON) and converts the approved lines into copy-paste `gemini-3.8-flash-tts` blocks, then **stops** for your `.wav` recording.
4. **Step 4 — Audio Inspection & Frame Locking (`AUDIO_LOCKED`):** Normalizes audio (`analyze_audio.py`), measures exact duration (`round(D * 30)` frames) and `>= 4f` silence pauses, builds `video_<NN>_episode_schema.json` once, and runs `validate_schema.py`.
5. **Step 5 — Preview QA, Code Render & Loudness Verification:** Runs `doctor.py`, inspects `--preview` PNGs across camera modes, renders full `1080x1920 @ 30fps` H.264/AAC MP4 (`render_reel.mjs`), and verifies `-14` to `-16 LUFS` loudness.

## How Videos Are Generated (Tools & Rendering Methodology)

No external video editor (Premiere/After Effects/CapCut) and **zero `npm` or `pip` packages** are required. Every reel is produced deterministically with these tools:

| Stage | Tool(s) Used | Role in Production |
| :--- | :--- | :--- |
| **1. Character & Custom Art** | `image-generator` + `FFmpeg` + HTML5 Canvas | Bundled `14` Investor sprites (`assets/investor/`) plus optional custom sprites (`assets/impulse/`, registered via `schema.extra_sprites`) generated on pure `#FFFFFF`, converted to PNG, and auto-keyed transparent by `stripOuterWhiteBg` in `stage.html`. |
| **2. Script & Direction** | `short-form-scriptwriter` + `02_Niche_&_Style_Research_Digest.md` + `trading-character-reel-director` | Writes `~115–135w` grounded trading scripts (`~45–55s`), observable chart/moment hooks, 1 clear hypothetical contrast, non-duplicate `3–6w` cues, and complete natural endings. |
| **3. Voiceover** | Google AI Studio (`gemini-3.8-flash-tts`) | Human generates `24 kHz` mono PCM WAV using default preset **`Mako`**, temp **`0.9`**, style **`conversational, candid, sharp`** (single block, spelled-out numbers, `2–4` `<short pause>` tags). |
| **4. Audio & Pause Analysis** | `Python 3` (`analyze_audio.py`) | Stdlib `wave`/`struct`/`math` measures exact frames (`round(D * 30)`) and silence windows (`>= 4f`). |
| **5. Word-Locked Schema** | `Python 3` + `validate_schema.py` | Syllable-weighted (or `faster-whisper`) alignment maps words to silence-bounded clauses (`AUDIO_LOCKED` JSON), locking `rest_mouth_frames`, `blink_frames`, `captions` (`clean_subtle`), and slow `word_frames` (`revealWordsSlow`). |
| **6. Visemes, SFX & Loudness** | `Python 3` (`prepare_render_data.py`) + `FFmpeg` | Stepped 3-frame visemes + synthesized WAV SFX + `FFmpeg` `loudnorm=I=-15:TP=-1.0:LRA=7` stereo mix (`audio_master.wav`). |
| **7. Frame Render & MP4 Mux** | `Node.js` (`render_reel.mjs`) + Headless `Edge/Chromium` (CDP) + `stage.html` + `FFmpeg` | `Node.js` serves `stage.html` & sprites on localhost, steps `window.renderFrame(f)` via native WebSocket CDP, captures PNGs, and pipes directly to `FFmpeg` (`libx264`, `-crf 18`, `yuv420p`, `1080x1920 @ 30fps`, `aac 192k`, `-movflags +faststart`). |
| **8. Visual QA** | `render_reel.mjs --preview` + `FFmpeg` (`tile=4x3`) | Inspects `--preview` PNGs before full export and stitches a 12-frame `4x3` contact sheet from the final MP4. |

## What Is Included

- **All 4 Pipeline Skills (`skills/`):**
  - `reel-pipeline` — Step 1 to Step 5 orchestrator
  - `short-form-scriptwriter` — Core retention & hook rules (untouched standalone copy)
  - `trading-character-reel-director` — 4 dynamic camera modes (`A-ROLL-CENTER`, `HYBRID-CORNER`, `B-ROLL-CIRCLE`, `B-ROLL-FULL`), `extra_sprites` contrast scenes, `revealWordsSlow` speech-synced text, and sprite choreography
  - `gemini-tts-voiceover-director` — Google AI Studio `gemini-3.8-flash-tts` voiceover formatter
- **Bundled Character Sprites (`assets/`):**
  - `assets/investor/` (`14` `1200x896` base, poses `07`–`11`, mouth visemes `01`–`05`, eye blinks `06A/B`)
  - `assets/impulse/` (`impulse_lunge.png`, `impulse_point.png` secondary character cutouts)
- **Zero-NPM Cross-Platform Code Renderer (`skills/reel-pipeline/scripts/`):**
  - `doctor.py` — Auto-discovers `Python 3`, `Node.js >= 18`, `FFmpeg`, headless Chromium/Chrome/Edge, and the 14 sprites (`--install` attempts OS package install)
  - `install_bundle.py` — Installs into `--target antigravity`, `--target codex`, or `--target both`
  - `analyze_audio.py` — Step 4 audio normalizer + frame-level speech/pause detector
  - `validate_schema.py` — Pre-render QA validator (contiguous frames, sprites, blinks, safe areas, SFX cues)
  - `prepare_render_data.py` — Viseme analyzer + procedural UI SFX + `-15 LUFS` audio master + `extra_sprites` staging
  - `stage.html` — Animated HTML5/SVG compositor with exterior white-border flood-fill keying, `revealWordsSlow`, live candlestick/cursor contrast, and Evidence Card templates
  - `render_reel.mjs` — Headless browser CDP -> FFmpeg H.264/AAC exporter (`--preview` & full MP4)
- **Research & Reference Pack (`skills/reel-pipeline/references/`):** Visual grammar, 20-video series matrix, distilled niche/style & scriptwriting digest, visual QA postmortem learnings, and working Video #1 schema.

## Quick Setup on Any New Computer

1. **Clone the repository:**
   ```bash
   git clone https://github.com/indresh-hl/investor-reel-pipeline.git
   cd investor-reel-pipeline
   ```
2. **Check (or install) runtime tools (`Python 3.9+`, `Node.js 18+`, `FFmpeg`, `Chrome/Edge/Chromium`):**
   ```bash
   python3 skills/reel-pipeline/scripts/doctor.py
   ```
   *(Pass `--install` on a local machine to auto-install missing tools via `winget`, `brew`, or `apt-get`.)*
3. **Install for Antigravity and/or Codex:**
   ```bash
   python3 skills/reel-pipeline/scripts/install_bundle.py --target both
   ```
   - **Antigravity:** Installs into `~/.gemini/config/plugins/investor-reel-pipeline` — type `/reel-pipeline` in chat.
   - **Codex / Agent Skills:** Installs into `~/.agents/skills/` + `~/.agents/assets/investor/` (or simply open this repo in Codex where [AGENTS.md](AGENTS.md) routes everything automatically).
