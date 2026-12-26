#!/usr/bin/env python3
"""Assemble multiple H3 clips into one film with ink-paper transitions and score.

Uses PyAV + numpy from FreeVideo's unified Python environment (no ffmpeg needed).

Example:
  python post_assemble.py --takes-dir takes --shots s01,s02,s03,s04,s05 \
      --out post/film_30s.mp4 --sheet review/contact_sheet.png
"""
import argparse
from pathlib import Path

import av
import numpy as np
from PIL import Image, ImageDraw

SR = 48000


def read_clip(path, fps, seconds):
    """Return (rgb24 frames [N,H,W,3], float32 stereo audio [M,2])."""
    cont = av.open(str(path))
    frames = []
    resampler = av.audio.resampler.AudioResampler(format="fltp", layout="stereo", rate=SR)
    chunks = []

    def collect(out):
        if not out:
            return
        for tf in (out if isinstance(out, list) else [out]):
            arr = np.asarray(tf.to_ndarray(), dtype=np.float32)
            if arr.ndim == 1:
                arr = np.stack([arr, arr], axis=0)
            chunks.append(arr.T)

    # PyAV 18: decode(video=0) consumes the whole packet stream; use one decode() loop.
    for frame in cont.decode():
        if isinstance(frame, av.VideoFrame):
            frames.append(frame.to_ndarray(format="rgb24"))
        elif isinstance(frame, av.AudioFrame):
            collect(resampler.resample(frame))
    collect(resampler.resample(None))
    audio = np.concatenate(chunks, axis=0) if chunks else np.zeros((0, 2), dtype=np.float32)
    cont.close()
    need = round(fps * seconds)
    return np.stack(frames[:need], axis=0), audio


def guqin_note(freq, dur, sr=SR):
    n = int(dur * sr)
    t = np.arange(n, dtype=np.float32) / sr
    env = (1.0 - np.exp(-t * 180.0)) * np.exp(-t * 1.55)
    sig = np.zeros(n, dtype=np.float32)
    for k, amp in ((1, 1.0), (2, 0.42), (3, 0.22), (4, 0.11), (5, 0.05)):
        sig += amp * np.sin(2.0 * np.pi * freq * k * t + 0.13 * k)
    return sig * env * 0.22


def xiao_note(freq, dur, sr=SR):
    n = int(dur * sr)
    t = np.arange(n, dtype=np.float32) / sr
    env = np.clip(np.minimum(1.0, t / 0.65) * np.minimum(1.0, (dur - t) / 0.85), 0.0, 1.0)
    rng = np.random.default_rng(int(freq * 10))
    noise = rng.normal(0, 1, n).astype(np.float32)
    k = 24
    noise = np.convolve(noise, np.ones(k, dtype=np.float32) / k, mode="same")
    vib = 1.0 + 0.0035 * np.sin(2 * np.pi * 4.4 * t)
    phase = 2 * np.pi * freq * np.cumsum(vib) / sr
    return (np.sin(phase) + 0.18 * np.sin(2 * phase) + 0.055 * noise) * env * 0.11


def make_score(total_frames, fps):
    total = total_frames / fps
    n = int(total * SR)
    left = np.zeros(n + SR, dtype=np.float32)
    right = np.zeros_like(left)
    notes = [293.66, 329.63, 369.99, 440.00, 493.88, 587.33]  # D major pentatonic
    step = total / 14.0
    for i in range(14):
        start = 0.6 + i * step
        idx = (0, 3, 2, 1, 3, 0, 4, 3, 2, 5, 3, 4, 3, 0)[i]
        s = int(start * SR)
        w = guqin_note(notes[idx], 3.2)
        e = min(s + len(w), len(left))
        left[s:e] += w[:e - s] * (0.92 if idx % 2 else 1.0)
        right[s:e] += w[:e - s] * (1.0 if idx % 2 else 0.88)
    for frac, dur, freq in ((0.10, 6.0, 440.00), (0.50, 5.5, 493.88), (0.75, 6.0, 587.33)):
        s = int(total * frac * SR)
        w = xiao_note(freq, dur)
        e = min(s + len(w), len(left))
        left[s:e] += w[:e - s] * 0.85
        right[s:e] += w[:e - s]
    left, right = left[:n], right[:n]
    fade_in = np.minimum(1.0, np.arange(n, dtype=np.float32) / (1.0 * SR))
    fade_out = np.minimum(1.0, (n - np.arange(n, dtype=np.float32)) / (2.0 * SR))
    env = fade_in * fade_out
    return np.stack([left * env, right * env], axis=1)


def contact_sheet(video, out, fps, cols=5, thumb_w=320, interval=2):
    h, w = video[0].shape[:2]
    thumb_h = round(thumb_w * h / w)
    picks = list(range(12, len(video), max(1, round(interval * fps))))
    rows = (len(picks) + cols - 1) // cols
    sheet = Image.new("RGB", (thumb_w * cols, thumb_h * rows), (239, 231, 214))
    for k, idx in enumerate(picks):
        im = Image.fromarray(video[min(idx, len(video) - 1)]).resize((thumb_w, thumb_h))
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 52, 24], fill=(0, 0, 0))
        d.text((9, 7), f"{idx / fps:02.0f}s", fill=(255, 255, 255))
        sheet.paste(im, ((k % cols) * thumb_w, (k // cols) * thumb_h))
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--takes-dir", default="takes")
    ap.add_argument("--shots", default=None, help="Comma-separated shot names; default sorted *.mp4")
    ap.add_argument("--out", default="post/film_30s.mp4")
    ap.add_argument("--sheet", default=None)
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--seconds", type=int, default=6)
    ap.add_argument("--paper-fade", type=int, default=4, help="Frames per side of xuan-paper ellipsis at each cut")
    ap.add_argument("--paper-color", default="239,231,214")
    ap.add_argument("--amb-gain", type=float, default=0.78)
    ap.add_argument("--score-gain", type=float, default=0.42)
    ap.add_argument("--no-score", action="store_true")
    a = ap.parse_args()

    takes = Path(a.takes_dir)
    names = a.shots.split(",") if a.shots else sorted(p.stem for p in takes.glob("*.mp4"))
    if not names:
        raise SystemExit("no clips found in " + str(takes))
    shot_frames = a.fps * a.seconds
    all_frames, all_audio = [], []
    for name in names:
        p = takes / (name if name.endswith(".mp4") else name + ".mp4")
        if not p.exists():
            raise SystemExit("missing " + str(p))
        frames, audio = read_clip(p, a.fps, a.seconds)
        print(f"{name}: frames={len(frames)} audio={len(audio)}", flush=True)
        if len(frames) < shot_frames:
            raise SystemExit(f"{name} too short: {len(frames)} < {shot_frames}")
        all_frames.append(frames[:shot_frames])
        target = round(shot_frames / a.fps * SR)
        if len(audio) < target:
            audio = np.pad(audio, ((0, target - len(audio)), (0, 0)))
        else:
            audio = audio[:target]
        all_audio.append(audio)

    video = np.concatenate(all_frames, axis=0)
    h, w = video[0].shape[:2]
    paper = np.array([int(x) for x in a.paper_color.split(",")], dtype=np.float32)
    fade = a.paper_fade
    for cut in range(1, len(names)):
        center = cut * shot_frames
        for k in range(fade):
            alpha = (k + 1) / (fade + 1)
            ib, ia = center - fade + k, center + k
            video[ib] = (video[ib].astype(np.float32) * (1 - alpha) + paper * alpha).astype(np.uint8)
            video[ia] = (video[ia].astype(np.float32) * alpha + paper * (1 - alpha)).astype(np.uint8)

    amb = np.concatenate(all_audio, axis=0)
    if a.no_score:
        mix = amb
    else:
        score = make_score(len(video), a.fps)
        n = min(len(amb), len(score))
        mix = amb[:n] * a.amb_gain + score[:n] * a.score_gain
    mix = np.tanh(mix * 2.1) * 0.92
    n = len(mix)

    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    cont = av.open(str(out), mode="w")
    vstream = cont.add_stream("libx264", rate=a.fps, options={"crf": "18", "preset": "medium"})
    vstream.width, vstream.height, vstream.pix_fmt = w, h, "yuv420p"
    astream = cont.add_stream("aac", rate=SR, layout="stereo", options={"b": "192k"})
    for frame in video:
        for pkt in vstream.encode(av.VideoFrame.from_ndarray(frame, format="rgb24")):
            cont.mux(pkt)
    for pkt in vstream.encode():
        cont.mux(pkt)
    chunk = 4096
    for i in range(0, n, chunk):
        af = av.AudioFrame.from_ndarray(np.ascontiguousarray(mix[i:i + chunk].T), format="fltp", layout="stereo")
        af.sample_rate = SR
        for pkt in astream.encode(af):
            cont.mux(pkt)
    for pkt in astream.encode():
        cont.mux(pkt)
    cont.close()
    print("WROTE", out, out.stat().st_size, "bytes", len(video) / a.fps, "s", flush=True)

    sheet = contact_sheet(video, a.sheet or out.parent / "contact_sheet.png", a.fps)
    print("SHEET", sheet, flush=True)


if __name__ == "__main__":
    main()
