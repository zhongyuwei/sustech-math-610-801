#!/usr/bin/env python3
"""探测真题 PDF 的字体编码问题：判断文本层损坏是系统性的还是随机的。"""
import sys
from collections import Counter

import pymupdf

# 观察到的乱码字符 → 真实数学符号（仅列高置信、无歧义的）
SUSPECT = {
    "ż": "∫",
    "¿": "∮",
    "£": "∬",
    "ď": "≤",
    "ą": "≥",
    "‰": "≠",
    "Ñ": "→",
    "ÿ": "∑",
    "¨": "…",
    "´": "⁻",
}
# 需要上下文才能判断的（易误伤，只标记不自动替换）
AMBIGUOUS = {"8": "∞", "B": "∂", "?": "√"}


def probe(path: str) -> None:
    doc = pymupdf.open(path)
    print(f"\n{'=' * 60}\n{path.split('/')[-1]}")
    print(f"页数={doc.page_count}")

    fonts = Counter()
    for i in range(doc.page_count):
        for f in doc[i].get_fonts():
            fonts[f[3]] += 1
    print("字体:", dict(fonts))

    text = "\n".join(doc[i].get_text() for i in range(doc.page_count))
    print(f"文本量={len(text)}字符")

    found = Counter()
    for ch in text:
        if ch in SUSPECT:
            found[ch] += 1
        elif ch in AMBIGUOUS:
            found[ch] += 1
    print("乱码字符统计:")
    for ch, n in found.most_common():
        kind = "安全替换" if ch in SUSPECT else "需人工判断"
        print(f"   {ch!r} × {n:3d}  应→ {SUSPECT.get(ch) or AMBIGUOUS[ch]!r}  [{kind}]")


if __name__ == "__main__":
    for p in sys.argv[1:]:
        probe(p)
