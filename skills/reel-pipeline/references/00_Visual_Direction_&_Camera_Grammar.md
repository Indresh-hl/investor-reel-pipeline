# Visual Direction & Dynamic Camera Grammar (`1080 × 1920` @ `30 fps`)

> **Purpose:** Master visual specification for Indresh's cross-market trading reels (`NQ/ES`, `EURUSD/XAUUSD`, `BTC/SOL`). It unifies the empirical design measurements from [Finance_Reels_Evidence.zip](file:///D:/Project/instagram%20shot/reference%20reel/Finance_Reels_Evidence.zip), the proof-of-concept renderer in [Indresh_Finance_Reel_Animation_Test.mp4](file:///D:/Project/instagram%20shot/reference%20reel/Indresh_Finance_Reel_Animation_Test.mp4), the 14-sprite rig in [Indresh_Investor_Talking_Head_Assets.zip](file:///D:/Project/instagram%20shot/reference%20reel/Indresh_Investor_Talking_Head_Assets.zip), and the dynamic **A-Roll / B-Roll** editing system enforced by [trading-character-reel-director SKILL.md](file:///d:/Project/instagram%20shot/reseach/.agents/skills/trading-character-reel-director/SKILL.md).

---

## 1. Core Creative Concept: Character-as-Creator (Not a Corner Sticker)

In [Indresh_Finance_Reel_Animation_Test.mp4](file:///D:/Project/instagram%20shot/reference%20reel/Indresh_Finance_Reel_Animation_Test.mp4), the Investor character stays anchored in the bottom-right while a single dark card reveals break-even math above him. For a full `30–50s` reel to feel like a real human trader filmed on camera and edited with custom motion graphics, the character must move dynamically across the frame just like human A-Roll cut with B-Roll:

1. **A-Roll Beats (`A-ROLL-CENTER`):** The Investor steps front-and-center on **Warm Grid-Paper (`#F6F2E9`)** to deliver contrarian claims, `[MIND READ]` callouts, or final takeaways directly to camera.
2. **Evidence & Explanation Beats (`HYBRID-CORNER`):** The Investor shifts smoothly to the bottom-right (or bottom-left) corner while a persistent, color-coded **Evidence Card** explains the math, comparison, or rule above him.
3. **Dense Chart & Diagram Beats (`B-ROLL-CIRCLE`):** When an equity curve, multi-node mechanism, or 5-row recovery ladder needs maximum screen area (`80%+` of canvas), the Investor shrinks into a clean **Circular Avatar Badge** (bottom badge or left vertical step-rail).
4. **High-Impact Cutaways (`B-ROLL-FULL`):** For `2–4 seconds` at peak tension (Frame-1 liquidation flashes, dragged stop-losses, or broker kill-switch toggles), the character steps off-screen and the entire `1080 × 1920` canvas becomes pure motion-graphic B-Roll.

### Background Surface & 0–3s Visual Hook Rule
* **First 2–3s Visual Hook (`f0–f90`):** Never open with static floating pills over blank grid space. Launch an immediate frame-0 chart, divergence curve, counter, or crash visual (`hook_divergence_card`, `full_equity_crash`, `pnl_counter_card`) paired with `HYBRID-CORNER` reaction or `B-ROLL-FULL`. Pick `dark_terminal` / `crimson_alert` vs. `warm_grid` dynamically based on the topic mood (high-contrast dark when loss/urgency calls for it; clean editorial grid when educational calm fits best), then cut cleanly into Scene 2 (`~3s`).
* **Body Character On-Screen (`A-ROLL-CENTER`, `HYBRID-CORNER`, `B-ROLL-CIRCLE`):** Render on signature **Warm Grid-Paper (`#F6F2E9` base, `#E6E0D3` grid)**. Visual mood shifts come from the **Evidence Card** palette.
* **Character Off-Screen (`B-ROLL-FULL`):** Adapt the full-screen background to whatever serves the motion graphic best (Dark Terminal `#0C0B12`, Deep Navy `#102035`, Crimson Alert `#1F0D10`, or Warm Grid-Paper for full-canvas diagrams).

---

## 2. The 4 Camera Modes & Spatial Coordinates (`1080 × 1920`)

All critical text, card numbers, and face/hand gestures stay inside the conservative safe-content envelope (`x: 96–900`, `y: 200–1680`) so platform UI icons on Instagram Reels, YouTube Shorts, and TikTok never cover key information.

```mermaid
flowchart TB
    Canvas["1080 x 1920 Canvas at 30 fps"] --> M1["Mode 1: A-ROLL-CENTER\nCanvas: Warm Grid-Paper #F6F2E9\nHeadline: x 108, y 260, w 864\nCharacter: x 210, y 860, w 660, h 760"]
    Canvas --> M2["Mode 2: HYBRID-CORNER\nCanvas: Warm Grid-Paper #F6F2E9\nHeadline: x 108, y 240, w 792\nCard: x 108, y 570, w 792, h 570\nPresenter: x 470, y 1190, w 450, h 510"]
    Canvas --> M3["Mode 3: B-ROLL-CIRCLE\nCanvas: Warm Grid-Paper #F6F2E9\nHeadline: x 108, y 200, w 864\nExpanded Visual: x 96, y 460, w 888, h 860\nCircle Badge: 140-160 px at bottom or x 104 rail"]
    Canvas --> M4["Mode 4: B-ROLL-FULL\nCanvas: Adaptive Dark/Crimson/Paper\nCharacter: None for 2-4s\nFull-Screen UI, Chart, or Terminal"]
```

### Typical 45-Second Dynamic Flow (A-Roll + B-Roll Rhythm)

```mermaid
flowchart LR
    B0["0-3s: B-ROLL-FULL\nDark P&L / Chart Hook"] --> B1["3-8s: A-ROLL-CENTER\nForesight & Mind Read"]
    B1 --> B2["8-22s: HYBRID-CORNER\nPersistent Card + Pose Point/Shrug"]
    B2 --> B3["22-30s: B-ROLL-FULL or B-ROLL-CIRCLE\nChart Wick / Multi-Step Diagram"]
    B3 --> B4["30-40s: HYBRID-CORNER\nPayoff Rule / Lockout Toggle"]
    B4 --> B5["40-46s: A-ROLL-CENTER\nThumbs-Up / Wave + Loop CTA"]
```

### Mode-by-Mode Layout Tokens

| Mode | Canvas Surface | Headline Zone (`px`) | Card / Visual Zone (`px`) | Character Zone (`px`) | Character Share |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`A-ROLL-CENTER`** | Warm Grid `#F6F2E9` | `x: 108, y: 260, w: 864` (`72–84 px`) | Optional floating pill/stamp above bust | `x: 210, y: 860, w: 660, h: 760` (or `x: 180, y: 960, w: 720, h: 760`) | Centered Bust (`~40% H`) |
| **`HYBRID-CORNER`** | Warm Grid `#F6F2E9` | `x: 108, y: 240, w: 792` (`72 px`, `80 px` LH) | `x: 108, y: 570, w: 792, h: 570` (`r: 28`, `pad: 40`) | Bottom-Right `x: 470, y: 1190, w: 450, h: 510` (or Left `x: 120`) | Corner Bust (`~26% H`) |
| **`B-ROLL-CIRCLE`** | Warm Grid `#F6F2E9` | `x: 108, y: 200, w: 864` (`68–72 px`) | `x: 96, y: 460, w: 888, h: 860` (`r: 28`, `pad: 36`) | `140–160 px` circle at `x: 460/780, y: 1420` or rail `x: 104` | Circle Badge (`~8% H`) |
| **`B-ROLL-FULL`** | `#0C0B12` / `#102035` / `#1F0D10` / `#F6F2E9` | `x: 108, y: 220, w: 864` | Full canvas `x: 72, y: 420, w: 936, h: 1100` | Off-screen (`none`) for `2–4s` | `0%` (Voiceover only) |

---

## 3. Typography & Color Token System

### Typography Hierarchy (`1080 × 1920`)
* **Primary Top Headline:** Bold geometric sans (`72–84 px`, `80 px` line height, `1–3` short lines). Pair with **one high-contrast italic serif or semantic color word** for immediate scroll arrest (matching [Indresh_Finance_Reel_Animation_Test.mp4](file:///D:/Project/instagram%20shot/reference%20reel/Indresh_Finance_Reel_Animation_Test.mp4) and References A/B/D).
* **Card Key Numbers:** Tabular / monospaced bold (`64–96 px`) so `$` values, `%` shifts, and `R`-multiples read effortlessly on mobile.
* **Card Labels & Micro-Copy:** Crisp sans or monospace (`36–44 px`). Never shrink critical chart or table text below `36 px`—simplify the card instead.
* **Live Word-by-Word Timed Captions (`3–5 words/chunk`):** Always segment captions into short `3–5` word phrases synchronized via word-level `start_frame`/`end_frame` timestamps (`words` array). Dim upcoming words (`42%` opacity), pop the currently spoken word live (`scale(1.08)` + contrast pill), and apply semantic highlight tokens (`#F2C66D` gold, `#F87171` red, `#4ADE80` green, `#24B6A5` teal) to key metrics and takeaways. Never display an entire 10–18 word sentence statically across 4–6 seconds.

### Surface & Evidence Card Palette
* **Canvas (Modes 1–3):** Warm Grid-Paper `#F6F2E9` (`grid: #E6E0D3`, `headline ink: #111827`).
* **Semantic Accents (Always paired with explicit text/`+`/`-` symbols):**
  * **Positive / Rule / Pass:** `#24B6A5` (Teal) or `#4ADE80` (Emerald)
  * **Alert / Loss / Liquidation:** `#EF4444` / `#F87171` (Red)
  * **Key Number / Metric / Highlight:** `#F2C66D` (Amber)
* **5 Card Surface Themes:**
  1. **Forest Authority (`#1B362A`):** Arithmetic proofs, break-even math, expectancy formulas (as seen in the reference animation test).
  2. **Dark Navy / Terminal (`#102035` / `#17181C`):** Broker settings, `DLL` toggles, prop dashboards, live execution logs.
  3. **Crimson Trap (`#1E0D10` → `#13080A`, border `rgba(220,38,38,0.55)`):** Blown accounts, revenge spirals, liquidation zones, tilted red stamps (toned matte burgundy to prevent bright-red bloom).
  4. **Crisp White / Slate (`#FFFFFF`, border `#E2E8F0`):** 2-column side-by-side comparisons, receipts, and step checklists.
  5. **Warm Kraft / Paper Sub-Card (`#EFECE4`, border `#D6D0C4`):** Nested node diagrams and subtle flowchart containers inside `B-ROLL-CIRCLE`.
* **Dark & Crimson Full-Canvas Grids (`B-ROLL-FULL`):** Place `40px` `1px` grid lines **on top** of the subtle radial vignette at **`4.5%` opacity** (`rgba(226,232,240,0.045)` on `#0B0E17` dark terminal) and **`5.5%` opacity** (`rgba(254,215,215,0.055)` on `#14090B` crimson alert) so the grid drifts cleanly without distracting from card typography.
* **Custom Framing & Bespoke Motion (`character.box` / `card.bounds`):** Never lock every reel into the exact same corner/rail pattern or repeat static `two_column_compare` cards. Vary Investor framing (`center_closeup`, `bottom_left`, `bottom_right`, left/right circular badges, and `35–45%` pure full-canvas motion graphics) and change visual state every `2–3.5s` using topic-specific animations.

---

## 4. Trading Evidence Card Component Library

Never swap to an unrelated visual per sentence. Use **one persistent card per claim** and evolve its state seamlessly using **Hero-Enlarge → Shrink/Dock voice choreography** and **blank-until-spoken progressive reveals** (future items stay hidden—never pre-spoiled at `20–30%` opacity—then enter with smooth `revealText` / focal scale and continuous sub-pixel chart interpolation) across these standardized components (see [03_Visual_QA_Playbook_&_Postmortem_Learnings.md](03_Visual_QA_Playbook_%26_Postmortem_Learnings.md) for mistakes to avoid):

| Component ID | Visual Structure | Progressive Disclosure Sequence | Best Trading Topics |
| :--- | :--- | :--- | :--- |
| **`audit_statement_hook`** | Matte editorial ivory brokerage statement (`#FFFFFF/#FAF8F5`, `#C59B48` gold, `#15803D` sage, `#B91C1C` outlier) | Instant `f0` rows roll true math (`+$300`, `-$100`, `+$300`, `-$200`) -> `-$500 OUTLIER` drops net to `-$200` (`STILL BROKE`) | Credible editorial paradox hooks (zero AI neon slop) |
| **`hook_divergence_card`** | Instant frame-0 win-streak & red equity crash curve + trade chips | Win % climbs green -> red wipeout drop + `STILL BROKE` stamp | Dark-terminal paradox hooks when urgency requires |
| **`pareto_damage_card`** | Sample-size & Win-Rate Hero -> 10-trade distribution bars + `20% / 80%` meter | `42.8M+ TRADES` -> enlarge `50–64% WIN RATE` -> dock to header + `8` small `-$100` bars -> `2` blowups + `80%` bar | Pareto 80/20 risk asymmetry |
| **`session_volume_card`** | Liquidity Volume-Drop Monitor -> dual-panel candlesticks + volume bars | `100% -> 22%` volume drop gauge -> dock & draw `LONDON/NY OPEN` green trend vs. `LATE NY/ASIAN` chop trap | Session liquidity / dead-zone chop |
| **`pnl_counter_card`** | Large account balance readout + stopwatch/trade counter + status badge | Starting balance -> `-1R` drop -> multiplier change -> `LIQUIDATED` / `LOCKED` stamp | Videos #1, #6, #14, #19 |
| **`two_column_compare`** | Split Left vs. Right card with contrasting header pills (`TRAP` vs. `RULE`) | Reveal Left column -> reveal Right column -> highlight key difference number | Videos #3, #7, #10, #11, #17, #18, #20 |
| **`calculation_card`** | Top inputs (`Start` -> `Drop`) + divider line + large formula & bold percentage result | Input 1 -> arrow + Input 2 -> equation row -> overshoot `%` result | Videos #14, #15, #16, #17 |
| **`step_checklist_card`** | Numbered rows (`01`–`04`) with status dots/checks & active row highlight | Rows appear dim -> active row illuminates + checks off as each beat lands | Videos #5, #8, #10, #13 |
| **`cause_effect_nodes`** | Central node linked by arrows to `2–4` outcome chips + step-rail badge | Central premise -> arrows draw -> chips pop in sequentially | Videos #4, #9, #12 |
| **`equity_curve_card`** | Clean X/Y time or trade-count chart with colored drawdown/gain zones | Morning green ramp -> sharp afternoon collapse -> annotated cause tag | Videos #5, #10, #11, #19 |
| **`broker_lockout_ui`** | Realistic dark-mode settings panel with toggle switches and `PASS / LOCKED` pill | Show limit setting (`2 LOSSES`) -> toggle flips `OFF -> ON` -> green `LOCKED` shield | Videos #1, #7, #8, #19 |

---

## 5. Complete 14-Sprite Investor Character Rig (`Indresh_Investor_Talking_Head_Assets.zip`)

All 14 assets are aligned `1200 × 896` 8-bit RGBA transparent PNGs sharing fixed head/glasses contours so eyes, mouth visemes, and arm poses swap without silhouette drift.

### A. Gesture Poses (6 Assets — Driven by Script Beat & Emotion)

| Pose Key | Exact Filename in Asset Pack | When to Trigger |
| :--- | :--- | :--- |
| **`00_base`** | `00_base - Neutral Master (Closed Mouth for Silence and M-B-P Sounds).png` | Default narration, calm pauses, and neutral openings/resets. |
| **`07_pose_point`** | `07_pose_point - Pointing Gesture (Left Hand Index Finger Extended Up-Left to Chart).png` | Directing attention in `HYBRID-CORNER` to a specific number, formula, or wick on the card above. |
| **`08_pose_explain`** | `08_pose_explain - Explaining Gesture (Left Hand Palm Up at Chest Height).png` | Explaining mechanisms, `THEREFORE` causal steps, and formula logic (`A-ROLL-CENTER` or `HYBRID-CORNER`). |
| **`09_pose_shrug`** | `09_pose_shrug - Shrug Reaction (Two Hands Palms Up with Lifted Shoulders).png` | `[MIND READ]` objections, retail myths, or incredulous contradictions (*75% win rate going broke*). |
| **`10_pose_thumbs_up`** | `10_pose_thumbs_up - Thumbs Up Gesture (Compact Left Hand Thumbs Up Beside Chest).png` | `[PAYOFF]` resolution, green `DLL` lock activation, or confirming a disciplined `-1R` log-off. |
| **`11_pose_wave`** | `11_pose_wave - Waving Gesture (Upright Open Palm Raised Beside Head).png` | Final `[SINGLE CTA]` / closing loop beat. |

### B. Mouth Viseme States (6 Assets — Driven by Voiceover Timing)

| Viseme Key | Exact Filename in Asset Pack | Phoneme / Audio Rule |
| :--- | :--- | :--- |
| **`00_base`** | `00_base - Neutral Master (Closed Mouth for Silence and M-B-P Sounds).png` | Closed mouth for silence/pauses and `M`, `B`, `P` sounds. |
| **`01_mouth_small`** | `01_mouth_small - Soft Speech and Transitions (Small Slightly Open Mouth).png` | Soft consonants (`S`, `T`, `N`, `D`) and short transitions. |
| **`02_mouth_wide`** | `02_mouth_wide - Strong Open Vowel AH (Wide Open Mouth with Tongue Accent).png` | Strong open `AH / AA / AY` vowels and vocal stress peaks. |
| **`03_mouth_spread`** | `03_mouth_spread - EE Vowel Sound Clean Tooth Band (Spread Mouth No Tongue).png` | Crisp `EE / I` vowels and clean smile transitions. |
| **`03_mouth_spread_alt`** | `03_mouth_spread_alt - EE Vowel Sound with Tongue (Initial Approved Base Image).png` | Alternate expressive `EE` / energetic delivery variant. |
| **`04_mouth_round`** | `04_mouth_round - OH Vowel Sound (Clear Round O Mouth Opening).png` | Clear `OH / AW` rounded vowels. |
| **`05_mouth_pursed`** | `05_mouth_pursed - OO and W Sounds (Tight Small Rounded Pursed Mouth).png` | Tight `OO / W / WH` sounds. |

*(Note: 13 unique mouth/pose/blink files + `03_mouth_spread_alt` = 14 total RGBA PNGs in the zip pack. Mouth holds of `3–8 frames` (`100–267 ms`) create natural stepped talking motion without per-frame jitter.)*

### C. Eye Blink States (2 Assets — Driven by Schedule)

| Blink Key | Exact Filename in Asset Pack | Timing Rule (`30 fps`) |
| :--- | :--- | :--- |
| **`06_eyes_blink_optionA`** | `06_eyes_blink_optionA - Blink Gesture (Closed Eyelid Curves Inside Glasses Frames).png` | Default natural blink (`3–4 frames` closed every `2.7–3.9s`). |
| **`06_eyes_blink_optionB`** | `06_eyes_blink_optionB - Blink Gesture (Sunglasses Blink with Lowered Eyebrows and Lens Line).png` | Stylized sunglasses/confident blink accent for sharp beats. |

**Reference Blink Schedule (`30 fps`):**
`f36–39` (`1.20s`), `f130–133` (`4.33s`), `f229–231` (`7.63s`), `f345–348` (`11.50s`), `f440–442` (`14.67s`), `f536–538` (`17.87s`), `f636–639` (`21.20s`), `f717–720` (`23.90s`), `f814–816` (`27.13s`), continuing every `~3.0–3.6s` (`f918–921`, `f1020–1023`, `f1125–1128`, `f1230–1233`, `f1335–1338`). Skip/suppress blink markers whenever the character is off-screen during `B-ROLL-FULL`.

---

## 6. Motion, Audio & Export Checklist

* **Motion Timing Defaults (`30 fps`):**
  * Evidence Card Entrance: `8 frames` (`267 ms`)
  * Text / Chip / Arrow Progressive Reveal: `4–6 frames` (`133–200 ms`)
  * Impact Number / Tilted Stamp Overshoot: `6–9 frames` (`200–300 ms`)
  * Camera Mode Transition (`CENTER` ↔ `CORNER` ↔ `CIRCLE`): `9–12 frames` (`300–400 ms`)
* **Voice & Audio Mix Spec:**
  * Narration Pace: **`150–170 WPM`** (`~65–85 words` for `30s`; `~112–130 words` for `45s`), pausing slightly on `$` numbers and `%` results.
  * Loudness Target: **`-14` to `-16 LUFS`** integrated, **`<= -1 dBTP`** true peak, `48 kHz` AAC stereo.
  * SFX Vocabulary: Use purposeful cues only (`card_enter`, `tick`, `counter_stop`, `stamp_thud`, `toggle_lock`) locked to actual UI state changes.
* **Final Export Spec:** `1080 × 1920`, `30 fps`, H.264 MP4, verified at phone size both **with sound** and **muted**.
