#!/usr/bin/env python3
"""Prepare audio-synced render bundle, viseme timeline, and procedural SFX for a reel schema (cross-platform)."""

import json
import math
import pathlib
import shutil
import struct
import subprocess
import sys
import wave

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR))
import doctor


def analyze_wav_visemes(wav_path: pathlib.Path, schema: dict) -> list[str]:
    """Compute stepped 3-frame mouth viseme keys at schema fps using RMS + ZCR + rest_mouth_frames."""
    with wave.open(str(wav_path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        nf = w.getnframes()
        raw = w.readframes(nf)

    samples = struct.unpack(f"<{nf * ch}h", raw)
    if ch > 1:
        samples = [int(sum(samples[i : i + ch]) / ch) for i in range(0, len(samples), ch)]

    fps = schema.get("fps", 30)
    total_frames = schema["duration_frames"]
    spf = sr / fps

    rest_set = set()
    for scene in schema["scenes"]:
        char = scene.get("character")
        if char:
            for a, b in char.get("rest_mouth_frames", []):
                for f in range(a, b + 1):
                    rest_set.add(f)

    raw_visemes = []
    for f in range(total_frames):
        if f in rest_set:
            raw_visemes.append("00_base")
            continue
        i0 = int(round(f * spf))
        i1 = min(len(samples), int(round((f + 1) * spf)))
        chunk = samples[i0:i1]
        if not chunk:
            raw_visemes.append("00_base")
            continue

        rms = math.sqrt(sum(x * x for x in chunk) / len(chunk)) / 32768.0
        zc = sum(1 for k in range(1, len(chunk)) if (chunk[k - 1] >= 0) != (chunk[k] >= 0))
        zcr = zc / max(1, len(chunk))

        if rms < 0.012:
            raw_visemes.append("00_base")
        elif rms > 0.135:
            raw_visemes.append("02_mouth_wide" if zcr < 0.18 else "03_mouth_spread")
        elif rms > 0.065:
            if zcr > 0.22:
                raw_visemes.append("03_mouth_spread")
            elif zcr < 0.10:
                raw_visemes.append("04_mouth_round")
            else:
                raw_visemes.append("02_mouth_wide")
        elif rms > 0.030:
            raw_visemes.append("05_mouth_pursed" if zcr < 0.11 else "01_mouth_small")
        else:
            raw_visemes.append("01_mouth_small")

    smoothed = list(raw_visemes)
    i = 0
    while i < total_frames:
        if smoothed[i] == "00_base":
            i += 1
            continue
        j = i
        while j < total_frames and smoothed[j] != "00_base" and (j - i) < 3:
            j += 1
        window = smoothed[i:j]
        dominant = max(set(window), key=window.count)
        for k in range(i, j):
            smoothed[k] = dominant
        i = j

    return smoothed


def synth_sfx_track(schema: dict, out_wav: pathlib.Path, sr: int = 48000) -> None:
    """Synthesize clean procedural UI SFX cues at exact schema frame timestamps."""
    fps = schema.get("fps", 30)
    total_samples = int(round(schema["duration_frames"] / fps * sr))
    buf = [0.0] * total_samples

    def add_tone(start_s: float, dur_s: float, f0: float, f1: float, amp: float, kind: str = "sine"):
        n0 = int(start_s * sr)
        nlen = int(dur_s * sr)
        phase = 0.0
        for k in range(nlen):
            idx = n0 + k
            if idx < 0 or idx >= total_samples:
                continue
            t = k / max(1, nlen - 1)
            freq = f0 + (f1 - f0) * t
            phase += 2.0 * math.pi * freq / sr
            env = math.sin(math.pi * min(1.0, k / max(1, int(0.008 * sr))) * 0.5) if k < int(0.008 * sr) else 1.0
            env *= math.exp(-4.5 * t)
            if kind == "sine":
                val = math.sin(phase)
            elif kind == "click":
                val = math.sin(phase) + 0.4 * math.sin(2.7 * phase)
            elif kind == "noise":
                val = math.sin(k * 12.9898 + f0) * math.cos(k * 78.233)
            else:
                val = math.sin(phase)
            buf[idx] += val * amp * env

    for scene in schema["scenes"]:
        for item in scene.get("sfx", []):
            t = item["frame"] / fps
            cue = item["cue"]
            if cue in ("stopwatch_tick", "click_triple", "tick"):
                reps = 3 if cue == "click_triple" else (1 if cue == "tick" else 4)
                step = 0.11 if cue == "click_triple" else 0.55
                for r in range(reps):
                    add_tone(t + r * step, 0.045, 1900.0, 900.0, 0.16, "click")
            elif cue in ("sub_thud", "thud"):
                add_tone(t, 0.35, 115.0, 42.0, 0.34, "sine")
            elif cue in ("ui_pop", "stop_beep", "pop", "beep", "card_enter"):
                is_pop = cue in ("ui_pop", "pop", "card_enter")
                add_tone(t, 0.09, 680.0 if is_pop else 880.0, 980.0 if is_pop else 620.0, 0.18, "sine")
            elif cue in ("click", "counter_stop"):
                add_tone(t, 0.045, 1750.0, 820.0, 0.18, "click")
            elif cue == "tension_hum":
                add_tone(t, 0.85, 85.0, 92.0, 0.10, "sine")
            elif cue in ("riser_whoosh", "smooth_whoosh", "whoosh"):
                add_tone(t, 0.28, 220.0, 740.0, 0.10, "noise")
            elif cue == "drag_scrape":
                add_tone(t, 0.24, 340.0, 180.0, 0.10, "noise")
            elif cue == "glass_crack":
                add_tone(t, 0.14, 2400.0, 420.0, 0.22, "noise")
                add_tone(t, 0.18, 180.0, 65.0, 0.24, "sine")
            elif cue in ("margin_chime", "stamp_thud"):
                add_tone(t, 0.26, 130.0 if cue == "stamp_thud" else 520.0, 45.0 if cue == "stamp_thud" else 390.0, 0.32 if cue == "stamp_thud" else 0.20, "sine")
            elif cue in ("vault_lock_click", "toggle_lock"):
                add_tone(t, 0.06, 1200.0, 480.0, 0.22, "click")
                add_tone(t + 0.07, 0.14, 240.0, 110.0, 0.25, "sine")
            elif cue in ("success_chime", "chime"):
                add_tone(t, 0.18, 523.25, 523.25, 0.16, "sine")
                add_tone(t + 0.09, 0.28, 659.25, 659.25, 0.18, "sine")
            else:
                print(f"[WARN] Unrecognized SFX cue '{cue}', substituting soft ui_pop")
                add_tone(t, 0.09, 680.0, 980.0, 0.14, "sine")

    pcm = bytearray()
    for s in buf:
        clamped = max(-0.95, min(0.95, s))
        pcm.extend(struct.pack("<h", int(clamped * 32767)))

    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(bytes(pcm))


def master_audio(raw_narration: pathlib.Path, sfx_wav: pathlib.Path, out_mix: pathlib.Path, ffmpeg_bin: str) -> None:
    """Mix narration + SFX, upsample to 48kHz stereo, and normalize to -15 LUFS / -1.0 dBTP."""
    cmd = [
        ffmpeg_bin, "-y",
        "-i", str(raw_narration),
        "-i", str(sfx_wav),
        "-filter_complex",
        "[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=1.0[narr];"
        "[1:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=0.85[sfx];"
        "[narr][sfx]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
        "loudnorm=I=-15:TP=-1.0:LRA=7[out]",
        "-map", "[out]",
        "-c:a", "pcm_s16le",
        "-ar", "48000",
        str(out_mix),
    ]
    subprocess.run(cmd, check=True)


def main():
    if len(sys.argv) < 3:
        print("Usage: prepare_render_data.py <schema.json> <build_dir> [ffmpeg_bin]")
        sys.exit(1)

    schema_path = pathlib.Path(sys.argv[1]).resolve()
    build_dir = pathlib.Path(sys.argv[2]).resolve()
    ffmpeg_bin = sys.argv[3] if len(sys.argv) > 3 and sys.argv[3] else doctor.find_ffmpeg()
    if not ffmpeg_bin:
        raise RuntimeError("FFmpeg not found. Install FFmpeg or set FFMPEG_BIN.")

    build_dir.mkdir(parents=True, exist_ok=True)
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    raw_audio_rel = schema["audio_targets"]["raw_narration_file"]
    raw_audio = pathlib.Path(raw_audio_rel)
    if not raw_audio.is_absolute():
        raw_audio = (schema_path.parent / raw_audio_rel).resolve()

    visemes = analyze_wav_visemes(raw_audio, schema)
    sfx_wav = build_dir / "sfx_track.wav"
    mix_wav = build_dir / "audio_master.wav"
    synth_sfx_track(schema, sfx_wav)
    master_audio(raw_audio, sfx_wav, mix_wav, ffmpeg_bin)

    sprite_dir = (schema_path.parent / "assets" / "investor").resolve()
    if not sprite_dir.is_dir():
        sprite_dir = doctor.find_assets_dir()
    if not sprite_dir or not sprite_dir.is_dir():
        raise RuntimeError("Could not locate 14 Investor sprites (assets/investor).")

    sprite_files = {
        "00_base": "00_base - Neutral Master (Closed Mouth for Silence and M-B-P Sounds).png",
        "01_mouth_small": "01_mouth_small - Soft Speech and Transitions (Small Slightly Open Mouth).png",
        "02_mouth_wide": "02_mouth_wide - Strong Open Vowel AH (Wide Open Mouth with Tongue Accent).png",
        "03_mouth_spread": "03_mouth_spread - EE Vowel Sound Clean Tooth Band (Spread Mouth No Tongue).png",
        "03_mouth_spread_alt": "03_mouth_spread_alt - EE Vowel Sound with Tongue (Initial Approved Base Image).png",
        "04_mouth_round": "04_mouth_round - OH Vowel Sound (Clear Round O Mouth Opening).png",
        "05_mouth_pursed": "05_mouth_pursed - OO and W Sounds (Tight Small Rounded Pursed Mouth).png",
        "06_eyes_blink_optionA": "06_eyes_blink_optionA - Blink Gesture (Closed Eyelid Curves Inside Glasses Frames).png",
        "06_eyes_blink_optionB": "06_eyes_blink_optionB - Blink Gesture (Sunglasses Blink with Lowered Eyebrows and Lens Line).png",
        "07_pose_point": "07_pose_point - Pointing Gesture (Left Hand Index Finger Extended Up-Left to Chart).png",
        "08_pose_explain": "08_pose_explain - Explaining Gesture (Left Hand Palm Up at Chest Height).png",
        "09_pose_shrug": "09_pose_shrug - Shrug Reaction (Two Hands Palms Up with Lifted Shoulders).png",
        "10_pose_thumbs_up": "10_pose_thumbs_up - Thumbs Up Gesture (Compact Left Hand Thumbs Up Beside Chest).png",
        "11_pose_wave": "11_pose_wave - Waving Gesture (Upright Open Palm Raised Beside Head).png",
    }

    extra_sprite_files = {}
    extra_dir = build_dir / "extra_sprites"
    raw_extras = schema.get("extra_sprites") or {}
    if raw_extras:
        extra_dir.mkdir(parents=True, exist_ok=True)
        repo_assets_parent = pathlib.Path(__file__).resolve().parents[3]
        for key, rel_path in raw_extras.items():
            cand = (schema_path.parent / rel_path).resolve()
            if not cand.is_file():
                cand = (sprite_dir.parent.parent / rel_path).resolve()
            if not cand.is_file():
                cand = (repo_assets_parent / rel_path).resolve()
            if not cand.is_file():
                raise FileNotFoundError(f"Missing extra sprite '{key}': {rel_path}")
            dest_name = f"{key}{cand.suffix.lower()}"
            shutil.copy2(cand, extra_dir / dest_name)
            extra_sprite_files[key] = dest_name

    bundle = {
        "schema": schema,
        "visemes": visemes,
        "sprite_base_url": sprite_dir.as_uri() + "/",
        "sprite_files": sprite_files,
        "extra_sprite_base_url": (extra_dir.as_uri() + "/") if extra_sprite_files else "",
        "extra_sprite_files": extra_sprite_files,
        "audio_master": str(mix_wav),
    }
    bundle_path = build_dir / "render_bundle.json"
    bundle_path.write_text(json.dumps(bundle), encoding="utf-8")
    print(f"Prepared bundle: {bundle_path} | frames={len(visemes)} | sprites={sprite_dir} | audio={mix_wav}")


if __name__ == "__main__":
    main()
