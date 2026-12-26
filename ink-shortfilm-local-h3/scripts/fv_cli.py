#!/usr/bin/env python3
"""Wrapper around the local FreeVideo agent CLI.

Auto-discovers the FreeVideo engine root and unified Python interpreter, so the
caller never hardcodes launcher timestamps or long command lines.

Examples:
  python fv_cli.py status
  python fv_cli.py guide
  python fv_cli.py upload style/s01.png
  python fv_cli.py generate-image --prompt-file pack/moss_s01.json --model moss-image-sft --width 1344 --height 768 --label s01 --wait
  python fv_cli.py generate --job pack/h3_s01.json --out takes/s01.mp4
  python fv_cli.py download --url <url> --out takes/s01.mp4
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

DEFAULT_ROOT = Path(r"H:/Program Files (x86)/FreeVideo/FreeVideo-engine")


def find_root():
    env = os.environ.get("FREEVIDEO_ROOT")
    if env:
        return Path(env)
    for cand in (DEFAULT_ROOT, Path("C:/Program Files (x86)/FreeVideo/FreeVideo-engine")):
        if (cand / "envs/unified/Scripts/python.exe").exists():
            return cand
    raise SystemExit("FreeVideo engine root not found; set FREEVIDEO_ROOT")


def find_source(root):
    globs = sorted((root / "launcher/source").glob("*/freevideo_engine/agent/cli.py"), reverse=True)
    if not globs:
        raise SystemExit("freevideo_engine.agent.cli not found under " + str(root / "launcher/source"))
    return globs[0].parents[2]


def run_cli(root, *args):
    py = root / "envs/unified/Scripts/python.exe"
    src = find_source(root)
    env = os.environ.copy()
    env["PYTHONPATH"] = str(src) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    cmd = [str(py), "-B", "-I", "-X", "utf8", "-m", "freevideo_engine.agent.cli",
           "--root", str(root), *[str(a) for a in args]]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)


def parse_json(text):
    i = text.find("{")
    if i < 0:
        raise ValueError("No JSON in output: " + text[-800:])
    return json.loads(text[i:])


def download(root, url, target):
    if url.startswith("/"):
        url = "http://127.0.0.1:8188" + url
    tok = (root / "agent/token").read_text(encoding="utf-8").strip()
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok})
    data = urllib.request.urlopen(req, timeout=300).read()
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return len(data)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", default=None, help="FreeVideo engine root override")
    sub = ap.add_subparsers(dest="cmd", required=True)

    for name in ("status", "guide", "capabilities", "schema", "jobs"):
        sub.add_parser(name)

    p_job = sub.add_parser("job")
    p_job.add_argument("id")

    p_up = sub.add_parser("upload")
    p_up.add_argument("file")

    p_img = sub.add_parser("generate-image")
    p_img.add_argument("--prompt", default=None, help="Prompt text")
    p_img.add_argument("--prompt-file", default=None, help="Read prompt text from file")
    p_img.add_argument("--model", default="moss-image-sft")
    p_img.add_argument("--width", type=int, default=1344)
    p_img.add_argument("--height", type=int, default=768)
    p_img.add_argument("--aspect", default=None)
    p_img.add_argument("--label", default="keyframe")
    p_img.add_argument("--wait", action="store_true")

    p_gen = sub.add_parser("generate")
    p_gen.add_argument("--job", required=True, help="Job JSON file")
    p_gen.add_argument("--out", default=None, help="Download resulting video here")
    p_gen.add_argument("--no-plan", action="store_true")
    p_gen.add_argument("--no-wait", action="store_true")

    p_dl = sub.add_parser("download")
    p_dl.add_argument("--url", required=True)
    p_dl.add_argument("--out", required=True)

    a = ap.parse_args()
    root = Path(a.root) if a.root else find_root()

    if a.cmd == "download":
        size = download(root, a.url, a.out)
        print(json.dumps({"ok": True, "out": a.out, "bytes": size}, ensure_ascii=False))
        return

    args = [a.cmd]
    if a.cmd == "job":
        args.append(a.id)
    elif a.cmd == "upload":
        args.append(str(Path(a.file).resolve()))
    elif a.cmd == "generate-image":
        prompt = Path(a.prompt_file).read_text(encoding="utf-8") if a.prompt_file else a.prompt
        if not prompt:
            raise SystemExit("provide --prompt or --prompt-file")
        args += ["--model", a.model, "--width", str(a.width), "--height", str(a.height),
                 "--prompt", prompt, "--label", a.label]
        if a.aspect:
            args += ["--aspect", a.aspect]
        if a.wait:
            args.append("--wait")
    elif a.cmd == "generate":
        job_path = str(Path(a.job).resolve())
        if not a.no_plan:
            pl = run_cli(root, "plan", job_path)
            if pl.returncode != 0:
                raise SystemExit("plan failed: " + pl.stdout + pl.stderr)
            print("PLAN " + pl.stdout.strip(), flush=True)
        args += ["submit", job_path]
        if not a.no_wait:
            args.append("--wait")

    r = run_cli(root, *args)
    if r.returncode != 0:
        print(r.stdout, end="")
        print(r.stderr, end="", file=sys.stderr)
        raise SystemExit(r.returncode)
    out = r.stdout.strip()
    print(out)

    if a.cmd == "generate" and a.out:
        try:
            res = parse_json(out)
            if res.get("status") != "succeeded":
                raise SystemExit("generation not succeeded: " + out[-800:])
            url = res["result"]["video"]["url"]
            size = download(root, url, a.out)
            print(json.dumps({"ok": True, "out": a.out, "bytes": size}, ensure_ascii=False))
        except SystemExit:
            raise
        except Exception as e:
            raise SystemExit("cannot parse/download result: " + str(e) + "\n" + out[-800:])


if __name__ == "__main__":
    main()
