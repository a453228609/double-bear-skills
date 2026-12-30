#!/usr/bin/env python3
"""静态校验电影化对手戏分镜稿的时间码、说话者、声音字段与负面约束。

用法:
    python validate_storyboard.py <storyboard.md> [--duration 25.0]
"""

import argparse
import re
import sys
from pathlib import Path

SHOT_RE = re.compile(
    r"【镜头[^\n｜|]*[｜|]\s*(\d+(?:\.\d+)?)\s*[—\-~～]\s*(\d+(?:\.\d+)?)\s*秒】"
    r"|镜头\s*\d+\s*/\s*SC\d+\s*[（(]\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*秒?\s*[）)]"
)
DIALOGUE_RE = re.compile(r"[：:]\s*[\"“]([^\"”]+)[\"”]")
HANDLE_RE = re.compile(r"@[\u4e00-\u9fffA-Za-z0-9_]+")
ANATOMY_MARKER = "ANATOMY AND PHYSICS MUST BE CORRECT"


def parse_shots(text: str):
    shots = []
    for m in SHOT_RE.finditer(text):
        start = float(m.group(1) or m.group(3))
        end = float(m.group(2) or m.group(4))
        shots.append((start, end, m.start(), m.end()))
    return shots


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", type=Path)
    ap.add_argument("--duration", type=float, default=25.0)
    args = ap.parse_args()

    text = args.file.read_text(encoding="utf-8-sig")
    shots = parse_shots(text)
    errors, warnings = [], []

    if not shots:
        errors.append("未识别到任何镜头时间码（支持【镜头一｜0.0—3.2秒】或 镜头1 / SC1（0-3.2秒））")
    else:
        for i, (start, end, _, _) in enumerate(shots, 1):
            if end <= start:
                errors.append(f"镜头{i} 时间倒挂: {start} -> {end}")
            if i > 1:
                prev_end = shots[i - 2][1]
                if abs(start - prev_end) > 0.02:
                    errors.append(
                        f"镜头{i} 时间码不连续: 上一镜结束 {prev_end}, 本镜开始 {start}"
                    )
        if abs(shots[-1][1] - args.duration) > 0.02:
            errors.append(
                f"总时长 {shots[-1][1]} 与目标 {args.duration} 不一致"
            )

        for i, (_, _, span_start, span_end) in enumerate(shots, 1):
            body_start = span_end
            body_end = shots[i][2] if i < len(shots) else len(text)
            body = text[body_start:body_end]
            dialogues = DIALOGUE_RE.findall(body)
            if len(dialogues) > 1:
                errors.append(f"镜头{i} 出现 {len(dialogues)} 句台词，违反单镜单说话者")
            for field in ("OS", "画外音"):
                for hit in re.finditer(rf"【{field}】([^\n]*)", body):
                    val = hit.group(1).strip()
                    if val and not val.startswith("无"):
                        warnings.append(f"镜头{i} 含非空【{field}】，请确认与【台词】互斥")
            for line in dialogues:
                for handle in HANDLE_RE.findall(line):
                    errors.append(f"镜头{i} 台词正文出现内部句柄 {handle}，禁止朗读或显示")
            if not dialogues:
                warnings.append(f"镜头{i} 无台词，请确认是否为有意的反应/停顿镜")

    if ANATOMY_MARKER not in text:
        errors.append("缺少解剖学与物理常识强约束块")
    if not re.search(r"no text, no watermark, no logo", text, re.I):
        warnings.append("建议写明 no text, no watermark, no logo, no signature")
    if "180度轴线" not in text and "180 度轴线" not in text:
        warnings.append("未找到 180 度轴线声明")
    if "硬切" not in text:
        warnings.append("未找到硬切说明")
    if "@" not in text:
        warnings.append("未找到 @ 角色引用句柄")

    print(f"文件: {args.file}")
    print(f"镜头数: {len(shots)} | 时长: {shots[-1][1] if shots else 0}/{args.duration}")
    print(f"错误: {len(errors)} | 警告: {len(warnings)}")
    for e in errors:
        print(f"  [FAIL] {e}")
    for w in warnings:
        print(f"  [WARN] {w}")
    if not errors and not warnings:
        print("  [OK] 全部检查通过")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
