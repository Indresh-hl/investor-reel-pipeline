# Visual QA Playbook & Postmortem Learnings (Video #5 Gold Benchmark)

> **Mandatory First Read:** Read this playbook alongside [00_Visual_Direction_&_Camera_Grammar.md](00_Visual_Direction_%26_Camera_Grammar.md) and [video_05_episode_schema.json](video_05_episode_schema.json) before drafting any new reel script, visual shot list, or `episode_schema.json`.
> Every rule below captures a concrete mistake caught during production of **Video #5 (`Where 80% of Trading Losses Actually Happen`)**, why viewers felt it dragged or looked AI-generated, and the exact fix that produced the flagship result.

---

## 1. Visual Hook (`0–3s` / `f0–f90`): Editorial Trust Beats "AI Slop"

| Version | What Went Wrong | Root Cause | Winning Fix (`video_05` Standard) |
| :--- | :--- | :--- | :--- |
| **v1 Hook** | Two tiny floating pills (`WIN: 50% TO 64%`, `STILL BROKE`) over `300px+` blank cream space (`A-ROLL-CENTER`). | Weak visual pattern interrupt; nothing happens at `f0`, and headline fades in from `opacity: 0` on Frame `0`. | Instant Frame-0 headline + focal visual (`renderHeadline`: `opacity: 1` when `scene.id === "scene_01_hook"`). |
| **v2 Hook** | Dark neon `#0C0B12` matrix card, bright neon lime/red zigzag line graph, tilted red rubber stamp (`STILL BROKE`). | Looks like generic AI crypto promo graphics rather than trustworthy institutional finance commentary. | **Editorial Ivory & Deep Navy (`audit_statement_hook`)**: Warm cream `#F6F2E9` canvas, crisp ivory card (`#FFFFFF -> #FAF8F5`) with `1.5px` `#D6D0C4` hairline borders, brushed gold `#C59B48` bar, deep navy `#0F172A` type, muted sage `#15803D` wins, and soft crimson `#B91C1C` outlier row. |

**Rules for Future Hooks:**
1. **Pick Hook Surface by Topic Credibility:** Default to matte **Editorial Ivory & Deep Navy** (`audit_statement_hook`) when establishing real-account/journal trust without neon hype. Use `dark_terminal` / `crimson_alert` (`hook_divergence_card` or `full_equity_crash`) *only* when urgent terminal shock genuinely serves the story.
2. **Authentic Math on Frame 1:** Any numbers on a statement hook must sum truthfully (`6W / 4L = 60% WIN RATE`, `+$300 -$100 +$300 -$200 -$500 = -$200 NET`), so paused viewers auditing your screenshot gain trust immediately.
3. **Zero Line Graph Default When Concrete Slips Hit Harder:** Don't force a line graph in `0–3s` if an interactive **Broker Statement Audit Slip** or precision meter proves the paradox faster.

---

## 2. Live Word-by-Word Captions (`stage.html` + `analyze_audio.py`)

- **What Went Wrong:** `renderCaptions()` originally put whole 12–19 word sentences (`"while late New York and the quiet Asian session chop sideways..."`) statically inside `.caption-box` for `4–6s` while the speaker talked over them.
- **Why It Failed:** Viewers finished reading the entire box in 1.2s, stared at frozen text for 4s, and lost live visual rhythm.
- **Winning Standard:**
  1. Always run `analyze_audio.py` with `--script <spoken_text_file> --words-out <live_captions.json>` (using `faster-whisper` `base.en` via `plugin/.venv`, decoded cleanly through 16kHz PCM `numpy` array with automatic syllable-weight fallback).
  2. Group into **3–5 word chunks** containing exact per-word `start_frame` / `end_frame` timings and semantic highlights (`gold`: numbers/percentages/`$`/key nouns, `red`: losses/traps/warnings, `green`: wins/rules/actions).
  3. In `stage.html`: future words stay subtle (`42%` opacity), the active spoken word pops live (`scale(1.08)` + contrast pill), and spoken words remain crisp white/semantic color.
  4. `validate_schema.py` verifies `live_word_captions == captions` and warns if any >6-word static caption remains.

---

## 3. Blank-Until-Spoken Reveals (Never Pre-Spoil Translucent UI)

- **What Went Wrong:** Legacy `stage.html` rendered future checklist steps, future `two_column_compare` columns, future `calculation_card` results (`-$500`), and future `cause_effect_nodes` dimly at `opacity: 0.22–0.30` from Frame `0` of the scene.
- **Why It Failed:** Viewers read Step 4 or the `-$500` punchline 10–14 seconds early, killing curiosity and making the reveal feel flat.
- **Winning Standard:** Future items remain **100% blank / unrendered** (`if (!on) return ""`) until their exact spoken trigger frame arrives. When an item enters, **enlarge & highlight it gently (`scale(1.03–1.06)` + bright border/glow)** while active, then settle to `1.00` when the next point enters.

---

## 4. Hero-Enlarge → Shrink/Dock Voice Choreography (Kill Dead Air & Unsynced Cursors)

- **What Went Wrong (Attempt 1 — Static Gap):** Long `12–16s` cards (`scene_03` `15.6s`, `scene_04` `12.0s`, `scene_06` `16.5s`, `scene_07a` `16.1s`) opened onto empty rectangles for `2.5–7.2s` before their first list/bar event fired (`f307–f523` DailyFX empty, `f752–f892` Volume Leaves empty dark box, `f1730–f1804` 20-Loss Audit empty).
- **What Went Wrong (Attempt 2 — Unsynced Cursor Typing):** Adding fixed-speed `0.5` frames/char typewriter cursor (`typeText`) made a 65-char sentence finish typing in `1.0s` while the speaker kept talking for `5s`, leaving dead air underneath and mismatched keyphrase timing.
- **Winning Standard (`video_05` Choreography):**
  1. **Snappy Voice-Synced Reveal (`revealText`):** Replace slow/fixed typewriter cursors with clean `easeOutCubic` word/line reveals locked to exact spoken onset frames.
  2. **Hero-Enlarge → Shrink/Dock Transitions:** Never open a scene onto an empty waiting box:
     - **DailyFX (`pareto_damage_card`):** Start at `f307` with animated **`42.8M+ TRADES` Sample Hero** → at `f420` (`"win 50 to 64%"`), **enlarge `50–64% WIN RATE`** in teal centerpiece + animated bar → at `f524`, **dock `50–64%` to the header badge** as `8` small `-$100` bars rise → at `f628`, blast up the `2` outlier crimson bars + `80%` damage meter.
     - **Global Sessions (`session_volume_card`):** Start at `f752` (`"after volume leaves"`) with an enlarged **`MARKET LIQUIDITY MONITOR` (`100% → 22%` Volume Drop Bars)** → at `f893` (`"London and New York"`), dock the monitor into header pills and smoothly draw **green trending candlesticks + tall volume** (`LONDON / NY OPEN`) → at `f968` (`"late New York and Asian"`), draw collapsed volume + **red sideways chop & `STOP-HUNT RANGE`** (`LATE NY / ASIAN`).
     - **Audit Checklist (`step_checklist_card` `intro_hero`):** Start at `f1730` (`"Traders forget up to 80%"`) on an enlarged **`80% OF LOSS REASONS FORGOTTEN`** hero meter → at `f1805`, dock into `"FIX 80% BLIND SPOT"` header pill as Steps `01–04` animate in one-by-one.
  3. **Re-Visualize Abstract Claims Visually:** Never use plain bullet text (`two_column_compare`) when proportional bars (`pareto_damage_card`) or synchronized candlestick + volume panels (`session_volume_card`) let viewers *see* the mechanism on mute.

---

## 5. Smooth Interpolation & Micro-Motion Hygiene

- **Chart Smoothness (`equity_curve_card`, `session_volume_card`):** NEVER use `Math.floor(prog * pts.length)` on sparse arrays (causes visible stepped lag). Always interpolate the leading tip/candle continuously pixel-by-pixel per frame at `30 fps`.
- **Anti-Frozen Canvas:** Apply subtle diagonal `#bg-layer` `backgroundPosition` parallax drift (`0.45px / 0.30px` per frame) and a `6f` spring bounce (`1.04 → 1.00`) whenever the Investor switches pose.
- **No Wrapping Pills or Clipped Bars:** Always enforce `white-space: nowrap; flex-shrink: 0;` on all top header pills, checklist badges (`STEP 1`, `80% LEAK`, `LOCKED`, `BLIND SPOT`, `DEAD-ZONE CHOP`), and outcome chips, plus `overflow: hidden` on scaled inner containers.

---

## 6. Script Writing, Global Audience & Humanizer Discipline

- **Mistakes Caught in Drafting:**
  1. Skipping deep empirical synthesis before writing made early drafts vague (`"200 losses / 38 trades"` confused math).
  2. AI writing tells (`"You aren't X, you're Y"`, forced triads, stock punchy closers, em-dash clutter) triggered distrust.
  3. Local clock times (`11:30 AM`) alienate global viewers (`London`, `New York`, `India`, `Asia`).
  4. Pure `R`-multiple jargon (`-1.5R`) loses newer retail traders vs. concrete universal `$` examples (`$100` normal stop vs. `$500` wipeout).
  5. Artificially cramming deep multi-step lessons into `<60s` stripped out the actionable solution.
- **Winning Standard:**
  - Research thoroughly first and synthesize into **one concrete causal story**.
  - Pass every script through **`humanizer`** anti-AI checks alongside `short-form-scriptwriter`'s 10-checkpoint audit.
  - Anchor time references to **global sessions (`Asian`, `London`, `New York`, `London–NY Overlap`)**.
  - Express risk in **plain `$` + `%`** (`$100` vs. `$500`, `80%`, `50–64%`), and allow `~75–90s` when explaining & solving a complex trading leak cleanly.

---

## 7. Audio Mastering Headroom & Mandatory 3-Gate Workflow

- **Audio Peak Headroom (`prepare_render_data.py`):** Master the intermediate WAV at `loudnorm=I=-15:TP=-1.5:LRA=7` (never `TP=-1.0`) so lossy AAC encoding (`192k`) lands cleanly inside `-14.0` to `-16.0 LUFS` AND `<= -1.0 dBTP` (`video_05` verified: `-15.86 LUFS`, `-1.27 dBTP`).
- **3-Gate Mandatory Stopping Protocol:**
  1. **Gate 1 (After Step 2A):** Spoken Script approval.
  2. **Gate 2 (After Step 3):** Gemini 3.8 TTS blocks -> wait for `.wav` upload.
  3. **Gate 3 (After Step 5.2 Contact Sheet):** Render compiled `video_<NN>_contact_sheet.png` + inspect tight badge/bar borders on high-res `--preview` frames (`scene_01_hook`, hero transitions, dense checklists) via `read_file` -> **STOP for explicit user approval before running the 12-minute full MP4 export.**

---

## 8. Video #21 Postmortem & Renderer Upgrades (Crimson Grid, Anti-Template Variety & Bespoke Motion)

| Area | Mistake Caught | Root Cause | Permanent Fix Applied |
| :--- | :--- | :--- | :--- |
| **Crimson & Dark Terminal Grid** | Red (`crimson_alert`) and dark (`dark_terminal`) backgrounds hid the `40px` grid; fixing layer order with `1.5px` @ `13%` opacity then made the grid lines too dark/distracting and `#1F0D10`/`#EF4444` bloomed too bright red. | In `stage.html`, `radial-gradient(..., 0.98)` sat *above* the `linear-gradient` grid layers, hiding 98% of the grid; `1.5px` @ `0.13` was too heavy for dark surfaces. | Put `linear-gradient` `40px` grid layers **first** (top layer) at **`1px` thickness and `0.055` (`5.5%`) opacity** on `.bg-crimson-alert` (base `#14090B`) and **`1px` @ `0.045` (`4.5%`)** on `.bg-dark-terminal` (`#0B0E17`); softened `.theme-crimson_trap` to `#1E0D10 -> #13080A` (`border: 2px solid rgba(220,38,38,0.55)`) and updated `backgroundPosition` drift order in `renderFrame()`. |
| **Repetitive Template Fatigue & Dead Air** | Repeating `two_column_compare` boxes and the exact same `HYBRID-CORNER (bottom_right) -> A-ROLL-CENTER -> B-ROLL-CIRCLE (left_rail)` sequence created `10–24s` visual dead air and made different reels look identical. | Fixed 3-slot `getTargetCharBox()` geometry and over-relying on generic 2-column text cards instead of custom animated visual metaphors. | Added `character.box` (`{x, y, w, h, circle}`) and `card.bounds` overrides in `stage.html`, plus bespoke animated scenes (`click_bleed_gauge_hook`, `fomo_candle_trap`, `account_audit_counter`, `barber_odean_curves`, `soccer_action_bias`, `dual_trader_race`, `pass_journal_card`). Split long beats into **`2–3.5s` continuous visual cuts** and mix close-ups, left/right bottom corners, circular badges, and `35–45%` pure full-canvas motion graphics. |
| **Card Collisions & Hardcoded Badges** | Long `right_value` + `stamp_badge` clipped inside `pnl_counter_card`; `step_checklist_card` hardcoded `"BLIND SPOT"`, `"FIX 80% BLIND SPOT"`, and `"%"`, and used white text on light cards; `two_column_compare` pills wrapped inside `B-ROLL-CIRCLE`. | Template assumptions carried over from Video #5 without checking narrow `768px` widths or non-percentage heroes. | Made `negative_badge`, `badge_text`, `dock_badge`, `display_text`, and `pill_style === "cta"` configurable in `stage.html`; enforced `white-space: nowrap` on `two_column_compare` pills; centered `pnl_counter_card` (`gap: 44px`) in `B-ROLL-FULL`; always use dark themes (`navy_terminal`/`forest_authority`) on `step_checklist_card`. |
| **Cold-Question Hooks & Whisper Decoding** | Opening a reel with a cold viewer question (*"Would you take this?"*) without first establishing a problem/scenario feels disconnected; passing `.mp4` directly to `faster_whisper` fails on Windows (`TypeError: open() got an unexpected keyword argument 'metadata_errors'`). | Hook skipped scenario framing; `faster_whisper`'s PyAV wrapper hits version mismatch on `.mp4` containers. | Always open inside a concrete problem, scenario, or verified data paradox before asking questions; decode reference/narration audio to `16 kHz` mono PCM `numpy` float32 arrays via `ffmpeg` + `wave` before calling `faster_whisper`. |

---

## 9. Video #22 v2 Postmortem & Upgrades (Slow Speech-Synced Reveals, Non-Duplicate Cues & Live Candle Contrast)

| Area | Mistake Caught | Root Cause | Permanent Fix Applied |
| :--- | :--- | :--- | :--- |
| **Scene 1 Text Duplication** | Showing `"Choppy candles look like a setup"` under the desk while the bottom caption simultaneously spoke `"Wanting fast money makes choppy candles look like a setup."` created double-reading clutter. | Visual sub-cue echoed the narration instead of adding contrast. | Keep Scene 1 / card cues to `3–6` **non-duplicate** words (`CLICKING WITHOUT EDGE`), and use `caption_style: "clean_subtle"` when slow card reveals carry focal attention. |
| **Static Candle Charts** | Drawing 8 identical flat candlesticks (`two_character_candle_contrast` v1) gave viewers zero context on whether price dropped, chopped, or bounced—or why anyone would press Buy. | Candles had no directional history, range zone, live tick motion, or order-cursor action. | Animate a **red drop into a shaded `CHOP ZONE (NO LEVEL)`** (label placed cleanly above the zone box so wicks never collide) + **live ticking green bounce candle** + **`BUY` / `SKIP` cursor** that clicks `BUY` on `-$400` and pulls away (`HANDS OFF`) on `+$1,000`. |
| **Abrupt Snapping Card Text** | `4–8f` pop-ins felt rushed against calm narration and decoupled card rows from the exact words being spoken. | Text elements rendered whole lines at once rather than pacing with the speaker. | Added `revealWordsSlow(text, f, startFrame, durFrames, { wordFrames })` in `stage.html`, syncing word-by-word `10px -> 0px` landings to syllable-weighted frames inside each silence-bounded speech segment (used across `impulse_hook_scene`, `two_character_candle_contrast`, `mousepad_index_card`, and `warm_editorial` pills). |
| **Secondary Character Hooks (`extra_sprites`)** | Relying solely on dark-terminal P&L counters for Scene 1 felt repetitive and generic. | Renderer only loaded the 14 `assets/investor` sprites. | Added `schema.extra_sprites` support across `prepare_render_data.py`, `render_reel.mjs` (`/extra_sprites/`), and `stage.html` (`stripOuterWhiteBg` + `IMAGES_DATA_URL`) so custom pure-white `#FFFFFF` flat-ink characters (e.g. `impulse_lunge.png`, `impulse_point.png`) composite cleanly on Warm Grid. |
