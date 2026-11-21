# Niche Positioning, Visual Style & Scriptwriting Research Digest

> Self-contained summary of Indresh's brand, niche research, retention science, and empirical style measurements so any fresh agent on any laptop or cloud environment matches the exact editorial tone and visual craft.

---

## 1. Brand Identity & Anti-Guru Positioning
- **Markets Covered:** Cross-market active trading — Index Futures (`NQ`, `ES`), Forex & Prop Firms (`EURUSD`, `XAUUSD`), and Crypto (`BTC`, `SOL`).
- **Voice & Persona:** Analytical, grounded, institutional risk clarity (**zero hype, zero fake lifestyle flexes, zero signal-selling, zero guaranteed profits**).
- **Mandatory Financial Units:** Standardize monetary, risk, and position metrics to **USD (`$`)**, **percentages (`%`)**, and **`R`-multiples (`-1R`, `+2.5R`)**.
- **Anti-Guru Realism:** Always use odd, realistic numbers (`-$413`, `14 minutes`, `11.11%`, `+$4,120`, `-$120`), acknowledge real execution friction (spreads, slippage, fees, trailing drawdowns), and resolve psychological problems with concrete mechanical systems (e.g., Daily Loss Lockout, position caps, pre-session rules).

---

## 2. Empirical Style & Typography Tokens (`1080 x 1920 @ 30 fps`)
- **Dual-Layer Surface System:**
  - **Character On-Screen (`A-ROLL-CENTER`, `HYBRID-CORNER`, `B-ROLL-CIRCLE`):** Always render on Warm Grid-Paper `#F6F2E9` with `#E6E0D3` `40px` subtle grid lines and `#111827` dark ink headlines. Mood shifts come from the Evidence Cards.
  - **Character Off-Screen (`B-ROLL-FULL`):** Full-screen dark terminal (`#0B0E17`, subtle `1px` `4.5%` grid) or matte obsidian-burgundy (`#14090B`, subtle `1px` `5.5%` grid) for high-impact motion-graphic cutaways (never let radial vignettes hide the grid or let crimson bloom bright red).
- **Anti-Repetition & Continuous Motion:** Vary Investor framing (`center_closeup`, `bottom_left`, `bottom_right`, left/right circular badges, and `35–45%` pure full-canvas motion graphics via `character.box`/`card.bounds`), break long beats into `2–3.5s` visual cuts, and animate topic-specific concepts instead of repeating generic `two_column_compare` text boxes.
- **Headline Contrast Formula:** `72–76 px` extra-bold geometric sans (`Segoe UI` / `Arial` / system-ui) stacked 1–3 short lines paired with **one high-contrast `Georgia` italic serif emphasis phrase** (`#DC2626`/`#F87171` for danger/loss, `#0D9488`/`#24B6A5` for insight, `#15803D`/`#4ADE80` for rule/pass, `#B45309`/`#F2C66D` for CTA/action).
- **Phone-First Readability Floor:** Tabular numbers (`Consolas` / monospace) at `64–96 px`; card labels/micro-copy at `32–44 px`; dark rounded caption pill (`rgba(17,24,39,0.88)`) anchored cleanly above Instagram's profile/Follow/caption UI (`bottom: 300px`) with active keyword highlighted in `#F2C66D`.
- **Safe Envelope:** Keep all critical text, stamps, charts, and character faces inside `x: 96–900`, `y: 200–1680` so IG Reels / YT Shorts / TikTok UI icons never obscure content.
- **Character Presence & Staging Rhythm:** Cut dynamically across the 4 modes so the Investor character is visible `~80–90%` of runtime, moving smoothly (`9–12 frames`) between centered A-roll, corner hybrid, and left-rail `B-ROLL-CIRCLE`.
- **Audio-First Sync Principle:** *Always finalize narration first, measure real speech/pause frames, then lock scene cuts, `00_base` mouth rests, blinks, SFX cues, and captions before rendering.*

---

## 3. Trading Scriptwriting Methodology (Grounded & Anti-Hype)
- **Observable Mechanism / Moment Hooks (`<= 10 words`):** Open directly on a relatable trading decision or cognitive distortion on the chart (e.g., *"Wanting fast money makes choppy candles look like a setup."*). Never open with sweeping unproven generalizations (*"Most blown accounts..."*) or a cold viewer question without first establishing the scenario.
- **One Concrete Visual Contrast Over Study Recitals:** Prove the mechanism with **one clear visual demonstration or counterfactual** (e.g., `-$400` vs. `+$1,000` on the exact same candle) instead of cramming 3 unrelated academic citations into one short video. Only cite primary research when it directly proves the trading mechanism, and never invent personal trade history or stats.
- **Explicit Hypothetical Framing:** Label illustrative charts/scenarios honestly as *"hypothetical"* (`"Take one hypothetical candle."` / `HYPOTHETICAL REPLAY · SAME CANDLE`) instead of attaching fake real-money P&L theater to random tickers.
- **Humanized Spoken Cadence (`~115–135 words` for `45–55s` @ `~150 WPM`):** Write short everyday spoken clauses (`4–14` words) with natural breathing pauses (`20+` pause windows). Remove AI writing tells (`"not X, but Y"` contrasts, `"Here's the trap"` staged openers, forced `"Therefore..."` / `"But how do you..."` template lines, and em-dash clutter).
- **Non-Duplicate On-Screen Text (`3–6` Words) + Slow Word Landing:** Card labels and sub-cues must reinforce or contrast the voice (e.g., `CLICKING WITHOUT EDGE`, `Worth a click`, `Pass without blinking`) rather than duplicating the bottom captions verbatim. Reveal card lines word-by-word (`revealWordsSlow` synced to `word_frames`) so visuals land gently with the narrator.
- **Complete Natural Endings (No Cut-Off Loop Tricks):** End on a finished, conversational sentence such as `"Follow Investor Isy for more content like this."` at the same calm volume unless the user explicitly asks for a DM/Save prompt or seamless loop bridge.

---

## 4. How Every Video Is Built (Tools & Zero-Dependency Rendering Methodology)
1. **Custom Scene Sprites (`image-generator` + `FFmpeg`):** Generate custom secondary character/prop art on pure `#FFFFFF` matching `00_base` line weight and flat editorial fills, convert to PNG (`FFmpeg`), register under `schema.extra_sprites`, and let `stage.html` (`stripOuterWhiteBg`) auto-key white to transparent.
2. **Voiceover (`Google AI Studio gemini-3.8-flash-tts`):** Generate `24 kHz` mono PCM WAV using default preset **`Mako`**, temperature **`0.9`**, style **`conversational, candid, sharp`** in a single copy-paste block (numbers spelled out, `2–4` `<short pause>` tags, zero `[brackets]`).
3. **Audio & Silence Analysis (`Python 3` `analyze_audio.py`):** Extract exact `duration_frames` (`round(D * 30)`), peak/RMS dBFS, and every silence pause (`>= 4f`).
4. **Word-Locked Schema & Validation (`Python 3` + `validate_schema.py`):** Map spoken clauses to measured silence boundaries, populate `rest_mouth_frames`, `blink_frames`, `captions` (`clean_subtle` option), and slow card `word_frames` in `video_<NN>_episode_schema.json` (`timing_status: "AUDIO_LOCKED"`), then validate `0` errors.
5. **Visemes, SFX & Loudness (`Python 3` `prepare_render_data.py` + `FFmpeg`):** Compute 3-frame stepped mouth visemes from WAV RMS/ZCR, synthesize procedural UI SFX, and master `48 kHz` stereo audio via `FFmpeg` (`loudnorm=I=-15:TP=-1.0:LRA=7`).
6. **Deterministic Frame Capture & MP4 Export (`Node.js` `render_reel.mjs` + Headless `Edge/Chromium` CDP + `stage.html` + `FFmpeg`):** `Node.js` serves `stage.html` + sprites over localhost, drives `window.renderFrame(f)` via Chrome DevTools Protocol, captures PNGs, and pipes directly to `FFmpeg` (`libx264`, `-crf 18`, `yuv420p`, `1080x1920 @ 30fps`, `aac 192k`, `-movflags +faststart`).
7. **Mandatory Preview & Contact Sheet QA:** Inspect `--preview` PNGs before full render, and extract a `4x3` contact sheet from the exported MP4 via `FFmpeg` (`fps=12/D,scale=360:640,tile=4x3`) to visually confirm motion, candle clarity, and zero text overlap.
