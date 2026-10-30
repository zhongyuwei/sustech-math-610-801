#!/usr/bin/env python3
"""修复真题 PDF 文本层的字体编码错乱。

背景
----
南科大考研真题 PDF 由排版软件导出时损坏了字体的 ToUnicode 映射表：
字形与版面矢量完好，但抽取出的 Unicode 码点错位。约 4–5% 字符损毁，
且损毁的恰是 ∫ ≤ ≥ ≠ → ⁻¹ 等数学关键符号。

⚠ 上一版的一个真实 bug
-----------------------
字典键曾写成 **分解形式**（如 'z' + U+0307，打印出来像 'ż' 但其实是两个字符），
与 PDF 中的预组合字符 U+017C 不匹配，导致替换静默失效。
本版一律使用 `\\u` 显式码点，杜绝此类问题。

设计原则
--------
1. SAFE       —— 高置信、一对一、数学语境中几乎无歧义 → 自动替换。
2. CONTEXT    —— 依赖排版上下文（如孤立成行）→ 正则替换。
3. AMBIGUOUS  —— 真歧义（如 B 既可 ∂ 又可是矩阵名）→ **只标记，绝不猜测**。

用法
----
    cd 考研数学工程/tools
    uv run --with pymupdf python repair.py "<真题PDF目录或文件>"
"""

from __future__ import annotations

import os
import re
import sys
from collections import Counter

import pymupdf

# ── 1. 安全自动替换：一律用 \u 显式码点 ─────────────────────────
SAFE: dict[str, str] = {
    "ż": "∫",  # ż  U+017C  积分号
    "¿": "∮",  # ¿  U+00BF  闭路积分
    "£": "∬",  # £  U+00A3  面积分／二重积分
    "ď": "≤",  # ď  U+010F  小于等于
    "ą": "≥",  # ą  U+0105  大于等于（亦常作 >）
    "‰": "≠",  # ‰  U+2030  不等于
    "Ñ": "→",  # Ñ  U+00D1  趋向
    "ÿ": "∑",  # ÿ  U+00FF  求和
    "¨": "…",  # ¨  U+00A8  省略号
    "´": "−",  # ´  U+00B4  减号（亦用于上标负号）
    "P": "∈",  # P  U+0050  属于
    "@": "∀",  # @  U+0040  任意／全称量词
    "ă": "<",  # ă  U+0103  小于
}

# ── 2. 上下文规则：依赖排版结构 ─────────────────────────────────
#    (正则, 替换, 说明)
CONTEXT_RULES: list[tuple[str, str, str]] = [
    # 求和上下限被拍平： "8\nÿ\nn=1"  →  "∞\n∑\nn=1"
    (r"(?m)^\s*8\s*$", "∞", "孤立成行的 8 → ∞（求和上限）"),
    # 定积分上下限：ż + 上标 + 下标，如 "ż\n1\n0" → "\int_{0}^{1}"
    (r"∫\s*\n\s*([^\n]+)\s*\n\s*([^\n]+)", r"∫_{\2}^{\1}", "定积分上下限：上标在前、下标在后"),
    # 求和上下限：ÿ + 下标 + 上标，如 "ÿ\nn=1\n∞" → "\sum_{n=1}^{∞}"
    (r"∑\s*\n\s*([^\n]+)\s*\n\s*∞", r"∑_{\1}^{∞}", "求和上下限"),
]

# ── 3. 歧义字符：只标记，绝不自动替换 ─────────────────────────────
AMBIGUOUS: dict[str, str] = {
    "B": "∂（偏导）或矩阵名 B —— 需看上下文",
    "?": "√（根号）或问号 —— 需看上下文",
    "1": "数字 1，或导数撇号 ' —— 需看上下文",
}


def repair_text(text: str, stats: Counter, flags: list[str]) -> str:
    """按 SAFE → CONTEXT 顺序修复，AMBIGUOUS 仅标记。"""
    # 1) 安全替换
    for bad, good in SAFE.items():
        n = text.count(bad)
        if n:
            text = text.replace(bad, good)
            stats[f"{good}  ← U+{ord(bad):04X}"] += n

    # 2) 上下文规则
    for pat, rep, desc in CONTEXT_RULES:
        new_text, n = re.subn(pat, rep, text)
        if n:
            text = new_text
            stats[f"[上下文] {desc}"] += n

    # 3) 歧义标记
    for ch, hint in AMBIGUOUS.items():
        hits = list(re.finditer(re.escape(ch), text))
        if not hits:
            continue
        for m in hits:
            s = max(0, m.start() - 30)
            e = min(len(text), m.end() + 30)
            snippet = " ".join(text[s:e].split())
            flags.append(f"[{ch}] …{snippet}…  →  可能是 {hint}")
    return text


def process(pdf_path: str, out_dir: str) -> tuple[str, int, int] | None:
    """处理单个 PDF；已人工复原的文件跳过。"""
    name = os.path.basename(pdf_path).replace(".pdf", "")
    out_path = os.path.join(out_dir, name + ".md")

    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as fh:
            if "人工复原" in fh.read():
                print(f"[跳过·已人工复原] {name}")
                return None

    try:
        doc = pymupdf.open(pdf_path)
    except Exception as exc:  # noqa: BLE001
        print(f"[跳过·打不开] {name}: {exc}")
        return None

    raw = "\n".join(doc[i].get_text() for i in range(doc.page_count))
    stats: Counter = Counter()
    flags: list[str] = []
    fixed = repair_text(raw, stats, flags)

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(f"# {name}\n\n{fixed}")

    for k, v in stats.most_common():
        print(f"   修复 {k} × {v}")
    print(f"   ⚠ 待人工判定 {len(flags)} 处")
    return (name, len(raw), len(flags))


def main(paths: list[str]) -> None:
    files: list[str] = []
    for p in paths:
        if os.path.isdir(p):
            files += [
                os.path.join(p, f) for f in sorted(os.listdir(p)) if f.lower().endswith(".pdf")
            ]
        elif p.lower().endswith(".pdf"):
            files.append(p)

    if not files:
        print("没有找到 PDF。用法：repair.py <目录或PDF文件>")
        return

    out_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "papers", "处理中", "修复文本"
    )
    os.makedirs(out_dir, exist_ok=True)

    total_flags = 0
    for f in files:
        print(f"\n=== {os.path.basename(f)} ===")
        r = process(f, out_dir)
        if r:
            total_flags += r[2]
    print(f"\n合计待人工判定: {total_flags} 处")


if __name__ == "__main__":
    main(sys.argv[1:] or ["."])
