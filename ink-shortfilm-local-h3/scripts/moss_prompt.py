#!/usr/bin/env python3
"""Compile a MOSS-Image layout definition into the exact prompt string.

Uses FreeVideo's own moss_layout.compile_layout so boxes land in MOSS's
abs_centralized / yxyx coordinate space.

Usage:
  python moss_prompt.py layout.json                     # print prompt to stdout
  python moss_prompt.py layouts.json --out-dir pack/    # dict or list of layouts
"""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_ROOT = Path(r"H:/Program Files (x86)/FreeVideo/FreeVideo-engine")
ASSETS = Path(__file__).resolve().parent.parent / "assets"


def load_compiler(root):
    globs = sorted((root / "launcher/source").glob("*/freevideo_engine/image_gen/moss_layout.py"), reverse=True)
    if not globs:
        raise SystemExit("moss_layout.py not found; set FREEVIDEO_ROOT")
    sys.path.insert(0, str(globs[0].parent))
    from moss_layout import compile_layout  # noqa: E402
    return compile_layout


def compile_one(spec, compile_layout, width, height):
    style = spec.get("style", (ASSETS / "ink_style_block.txt").read_text(encoding="utf-8"))
    anatomy = spec.get("anatomy", "")
    w = int(spec.get("width", width))
    h = int(spec.get("height", height))
    caption = style + spec.get("caption", "") + (" " + anatomy if anatomy else "")
    return compile_layout(caption, spec["items"], w, h)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input", help="Layout JSON (single object or array)")
    ap.add_argument("--root", default=None, help="FreeVideo engine root override")
    ap.add_argument("--width", type=int, default=1344)
    ap.add_argument("--height", type=int, default=768)
    ap.add_argument("--out-dir", default=None, help="Write <name>_moss.json per layout")
    a = ap.parse_args()

    import os
    root = Path(a.root or os.environ.get("FREEVIDEO_ROOT") or DEFAULT_ROOT)
    compile_layout = load_compiler(root)
    data = json.loads(Path(a.input).read_text(encoding="utf-8"))
    specs = data if isinstance(data, list) else [data]

    for spec in specs:
        prompt = compile_one(spec, compile_layout, a.width, a.height)
        if a.out_dir:
            out = Path(a.out_dir)
            out.mkdir(parents=True, exist_ok=True)
            path = out / (spec.get("name", "layout") + "_moss.json")
            path.write_text(prompt, encoding="utf-8")
            print(spec.get("name", "layout"), len(prompt), "chars ->", path)
        else:
            print(prompt)


if __name__ == "__main__":
    main()
