#!/usr/bin/env python3
"""Build a frame contact sheet from an MP4 for visual QC.

Requires PyAV + Pillow (available in FreeVideo's unified Python):
  python contact_sheet.py --video post/film.mp4 --out review/contact.png
  python contact_sheet.py --video takes/s01.mp4 --out review/s01.png --interval 0.8 --cuts 144,288
"""
import argparse
from pathlib import Path

import av
from PIL import Image, ImageDraw


def read_frames(path):
    cont = av.open(str(path))
    frames = [f.to_ndarray(format="rgb24") for f in cont.decode(video=0)]
    fps = float(cont.streams.video[0].average_rate)
    cont.close()
    return frames, fps


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--video", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--interval", type=float, default=2.0, help="Sample interval in seconds")
    ap.add_argument("--cuts", default="", help="Comma-separated frame numbers; adds +/-3 frames around each")
    ap.add_argument("--cols", type=int, default=5)
    ap.add_argument("--thumb-w", type=int, default=320)
    a = ap.parse_args()

    frames, fps = read_frames(a.video)
    if not frames:
        raise SystemExit("no video frames in " + a.video)
    h, w = frames[0].shape[:2]
    thumb_h = round(a.thumb_w * h / w)
    picks = []
    step = max(1, round(a.interval * fps))
    for i in range(0, len(frames), step):
        picks.append((i, f"{i / fps:05.2f}s"))
    for token in [t.strip() for t in a.cuts.split(",") if t.strip()]:
        c = int(token)
        for off in (-5, -1, 0, 4):
            idx = c + off
            if 0 <= idx < len(frames):
                picks.append((idx, f"{idx / fps:05.2f}s"))
    picks.sort(key=lambda x: x[0])

    cols = a.cols
    rows = (len(picks) + cols - 1) // cols
    sheet = Image.new("RGB", (a.thumb_w * cols, thumb_h * rows), (239, 231, 214))
    for k, (idx, label) in enumerate(picks):
        im = Image.fromarray(frames[min(idx, len(frames) - 1)]).resize((a.thumb_w, thumb_h))
        d = ImageDraw.Draw(im)
        d.rectangle([3, 3, 66, 21], fill=(0, 0, 0))
        d.text((7, 5), label, fill=(255, 255, 255))
        sheet.paste(im, ((k % cols) * a.thumb_w, (k // cols) * thumb_h))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out)
    print(f"frames={len(frames)} fps={fps:.3f} sampled={len(picks)} -> {out}")


if __name__ == "__main__":
    main()
