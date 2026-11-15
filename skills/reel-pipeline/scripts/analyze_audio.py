#!/usr/bin/env python3
"""Step 4 helper: normalize input audio to 24kHz PCM WAV if needed, and extract exact frames & silence pauses."""

import argparse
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


def ensure_pcm_wav(src: pathlib.Path, out_wav: pathlib.Path, ffmpeg_bin: str | None) -> pathlib.Path:
    needs_convert = False
    if src.suffix.lower() != ".wav":
        needs_convert = True
    else:
        try:
            with wave.open(str(src), "rb") as w:
                if w.getsampwidth() != 2 or w.getcomptype() != "NONE":
                    needs_convert = True
        except Exception:
            needs_convert = True

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    if not needs_convert:
        if src.resolve() != out_wav.resolve():
            shutil.copy2(src, out_wav)
        return out_wav

    if not ffmpeg_bin:
        raise RuntimeError(f"FFmpeg is required to convert non-PCM audio {src}")
    subprocess.run(
        [ffmpeg_bin, "-y", "-i", str(src), "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", str(out_wav)],
        check=True,
    )
    return out_wav


def analyze(wav_path: pathlib.Path, fps: int = 30, silence_rms: float = 0.012, min_pause_frames: int = 4) -> dict:
    with wave.open(str(wav_path), "rb") as w:
        sr = w.getframerate()
        ch = w.getnchannels()
        nf = w.getnframes()
        raw = w.readframes(nf)

    samples = struct.unpack(f"<{nf * ch}h", raw)
    if ch > 1:
        samples = [int(sum(samples[i : i + ch]) / ch) for i in range(0, len(samples), ch)]

    dur = nf / sr
    total_frames = int(round(dur * fps))
    spf = sr / fps

    peak_amp = max((abs(x) for x in samples), default=1) / 32768.0
    rms_all = math.sqrt(sum(x * x for x in samples) / max(1, len(samples))) / 32768.0
    peak_dbfs = round(20 * math.log10(max(1e-9, peak_amp)), 2)
    rms_dbfs = round(20 * math.log10(max(1e-9, rms_all)), 2)

    silent_flags = []
    for f in range(total_frames):
        i0 = int(round(f * spf))
        i1 = min(len(samples), int(round((f + 1) * spf)))
        chunk = samples[i0:i1]
        if not chunk:
            silent_flags.append(True)
            continue
        rms = math.sqrt(sum(x * x for x in chunk) / len(chunk)) / 32768.0
        silent_flags.append(rms < silence_rms)

    pauses = []
    i = 0
    while i < total_frames:
        if not silent_flags[i]:
            i += 1
            continue
        j = i
        while j < total_frames and silent_flags[j]:
            j += 1
        if (j - i) >= min_pause_frames:
            pauses.append({
                "start_frame": i,
                "end_frame": j - 1,
                "frames": j - i,
                "start_sec": round(i / fps, 3),
                "end_sec": round((j - 1) / fps, 3),
            })
        i = j

    return {
        "wav_path": str(wav_path),
        "sample_rate_hz": sr,
        "channels": ch,
        "total_samples": nf,
        "samples_per_frame": round(spf, 3),
        "duration_seconds": round(dur, 3),
        "fps": fps,
        "duration_frames": total_frames,
        "peak_dbfs": peak_dbfs,
        "rms_dbfs": rms_dbfs,
        "silence_pauses": pauses,
    }


def main():
    parser = argparse.ArgumentParser(description="Analyze uploaded audio for Step 4 frame locking.")
    parser.add_argument("input_audio", help="Path to Google AI Studio WAV or audio file.")
    parser.add_argument("--out", help="Optional target normalized PCM WAV path.")
    parser.add_argument("--fps", type=int, default=30, help="Frame rate (default: 30).")
    parser.add_argument("--min-pause-frames", type=int, default=4, help="Minimum contiguous silent frames.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    src = pathlib.Path(args.input_audio).resolve()
    out_wav = pathlib.Path(args.out).resolve() if args.out else src
    wav = ensure_pcm_wav(src, out_wav, doctor.find_ffmpeg())
    info = analyze(wav, fps=args.fps, min_pause_frames=args.min_pause_frames)

    if args.json:
        print(json.dumps(info, indent=2))
    else:
        print(f"Audio     : {info['wav_path']}")
        print(f"Format    : {info['sample_rate_hz']} Hz | {info['channels']}ch | {info['samples_per_frame']} samples/frame")
        print(f"Duration  : {info['duration_seconds']}s -> {info['duration_frames']} frames @ {info['fps']}fps")
        print(f"Levels    : Peak {info['peak_dbfs']} dBFS | RMS {info['rms_dbfs']} dBFS")
        print(f"Pauses >= {args.min_pause_frames}f ({len(info['silence_pauses'])}):")
        for p in info["silence_pauses"]:
            print(f"  - f{p['start_frame']}-f{p['end_frame']} ({p['frames']}f | {p['start_sec']}s-{p['end_sec']}s)")


if __name__ == "__main__":
    main()
