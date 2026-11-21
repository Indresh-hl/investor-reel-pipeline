#!/usr/bin/env python3
"""Pre-render QA validator: catches schema timing drift, missing sprites, invalid SFX, and camera errors."""

import argparse
import json
import pathlib
import sys
import wave

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import doctor

SUPPORTED_COMPONENTS = {
    "full_equity_crash",
    "full_stop_drag_cutaway",
    "floating_pill_stack",
    "hook_divergence_card",
    "audit_statement_hook",
    "pareto_damage_card",
    "session_volume_card",
    "pnl_counter_card",
    "two_column_compare",
    "calculation_card",
    "step_checklist_card",
    "cause_effect_nodes",
    "equity_curve_card",
    "broker_lockout_ui",
    "stat_hero_card",
    "click_bleed_gauge_hook",
    "fomo_candle_trap",
    "account_audit_counter",
    "barber_odean_curves",
    "soccer_action_bias",
    "dual_trader_race",
    "pass_journal_card",
    "impulse_hook_scene",
    "two_character_candle_contrast",
    "mousepad_index_card",
    "two_trader_month_contrast",
    "setup_vs_screentime_card",
    "pov_chop_pressure",
    "pov_idle_clicks",
    "month_equity_climb",
    "chop_panic_spiral",
    "laptop_close_calm",
    "editorial_clean_bars",
}

SUPPORTED_CAMERA_MODES = {"A-ROLL-CENTER", "HYBRID-CORNER", "B-ROLL-CIRCLE", "B-ROLL-FULL"}

KNOWN_SFX = {
    "stopwatch_tick", "click_triple", "sub_thud", "thud", "ui_pop", "stop_beep", "pop", "beep",
    "click", "tension_hum", "riser_whoosh", "smooth_whoosh", "whoosh", "drag_scrape",
    "glass_crack", "margin_chime", "stamp_thud", "vault_lock_click", "success_chime", "chime",
    "card_enter", "tick", "counter_stop", "toggle_lock",
}


def validate(schema_path: pathlib.Path, assets_dir: pathlib.Path | None = None) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    warnings: list[str] = []

    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    if schema.get("timing_status") != "AUDIO_LOCKED":
        errors.append(f"timing_status is '{schema.get('timing_status')}', expected 'AUDIO_LOCKED'")

    fps = schema.get("fps", 30)
    total = schema.get("duration_frames", 0)
    if total <= 0:
        errors.append("duration_frames must be > 0")

    raw_rel = schema.get("audio_targets", {}).get("raw_narration_file", "")
    raw_wav = (schema_path.parent / raw_rel).resolve() if raw_rel else None
    if not raw_wav or not raw_wav.is_file():
        errors.append(f"Missing raw_narration_file: {raw_wav}")
    else:
        try:
            with wave.open(str(raw_wav), "rb") as w:
                wav_frames = round((w.getnframes() / w.getframerate()) * fps)
            if abs(wav_frames - total) > 2:
                errors.append(f"Audio duration mismatch: WAV={wav_frames}f vs duration_frames={total}f")
        except Exception as exc:
            errors.append(f"Failed reading WAV {raw_wav}: {exc}")

    if not assets_dir:
        cand = schema_path.parent / "assets" / "investor"
        assets_dir = cand if cand.is_dir() else doctor.find_assets_dir()
    available_sprites = {p.name for p in assets_dir.glob("*.png")} if assets_dir else set()
    if len(available_sprites) < 14:
        errors.append(f"Expected 14 Investor sprites, found {len(available_sprites)} in {assets_dir}")

    scenes = schema.get("scenes", [])
    if not scenes:
        errors.append("No scenes defined")

    expected_start = 0
    char_frames = 0
    broll_full_ranges = []
    for s in scenes:
        sid = s.get("id", "<unknown>")
        sf = s.get("start_frame", -1)
        ef = s.get("end_frame", -1)
        if sf != expected_start:
            errors.append(f"Scene '{sid}' starts at f{sf}, expected contiguous f{expected_start}")
        if ef < sf:
            errors.append(f"Scene '{sid}' has end_frame {ef} < start_frame {sf}")
        expected_start = ef + 1

        mode = s.get("camera_mode")
        if mode not in SUPPORTED_CAMERA_MODES:
            errors.append(f"Scene '{sid}' invalid camera_mode '{mode}'")
        if mode == "B-ROLL-FULL":
            broll_full_ranges.append((sf, ef, sid))
            if s.get("character") is not None:
                errors.append(f"Scene '{sid}' is B-ROLL-FULL but character is not null")
        else:
            if s.get("background") != "warm_grid" and sid != "scene_01_hook":
                warnings.append(f"Scene '{sid}' ({mode}) uses background '{s.get('background')}' instead of 'warm_grid'")
            if not s.get("character"):
                errors.append(f"Scene '{sid}' ({mode}) is missing character block")
            else:
                char_frames += (ef - sf + 1)
                for pt in s["character"].get("pose_timeline", []):
                    pa = pt.get("pose_asset", "")
                    if available_sprites and pa not in available_sprites:
                        errors.append(f"Scene '{sid}' missing sprite asset '{pa}'")

        comp = s.get("card", {}).get("component")
        if comp and comp not in SUPPORTED_COMPONENTS:
            warnings.append(f"Scene '{sid}' uses custom card.component '{comp}' — ensure stage.html implements it!")

        for ev in s.get("card", {}).get("events", []):
            evf = ev.get("frame", -1)
            if evf < sf or evf > ef:
                warnings.append(f"Scene '{sid}' card event '{ev.get('action')}' at f{evf} falls outside scene f{sf}-f{ef}")

        for sx in s.get("sfx", []):
            cue = sx.get("cue", "")
            if cue not in KNOWN_SFX:
                warnings.append(f"Scene '{sid}' unrecognized SFX cue '{cue}' (will fall back to ui_pop)")

    if total and expected_start != total:
        errors.append(f"Scenes end at frame {expected_start}, expected duration_frames={total}")

    char_pct = round(100.0 * char_frames / max(1, total), 1)
    if char_pct < 65.0:
        warnings.append(f"Character visibility is {char_pct}% (< 65% target)")

    blink_cfg = schema.get("blink_frames", {})
    blink_sprite = blink_cfg.get("sprite", "")
    if available_sprites and blink_sprite and blink_sprite not in available_sprites:
        errors.append(f"Blink sprite missing: '{blink_sprite}'")
    for a, b in blink_cfg.get("closed_ranges", []):
        for bs, be, bsid in broll_full_ranges:
            if not (b < bs or a > be):
                warnings.append(f"Blink range [{a}, {b}] overlaps B-ROLL-FULL scene '{bsid}' [{bs}, {be}]")

    caps = schema.get("captions", [])
    static_long_caps = [c for c in caps if not c.get("words") and len((c.get("text") or "").split()) > 6]
    if static_long_caps:
        warnings.append(f"{len(static_long_caps)} caption(s) exceed 6 words without live word-by-word 'words' timestamps")

    stats = {
        "scenes": len(scenes),
        "duration_frames": total,
        "character_visibility_pct": char_pct,
        "blinks": len(blink_cfg.get("closed_ranges", [])),
        "captions": len(caps),
        "live_word_captions": sum(1 for c in caps if c.get("words")),
    }
    return errors, warnings, stats


def main():
    parser = argparse.ArgumentParser(description="Validate AUDIO_LOCKED episode_schema.json before rendering.")
    parser.add_argument("schema_json", help="Path to episode_schema.json")
    parser.add_argument("--assets-dir", help="Optional Investor sprites directory override.")
    args = parser.parse_args()

    errors, warnings, stats = validate(
        pathlib.Path(args.schema_json).resolve(),
        pathlib.Path(args.assets_dir).resolve() if args.assets_dir else None,
    )
    print(f"Schema stats: {stats}")
    for w in warnings:
        print(f"[WARN] {w}")
    for e in errors:
        print(f"[FAIL] {e}")
    if not errors:
        print("VALIDATION PASSED (0 errors)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
