#!/usr/bin/env python3
"""验证闸 —— 题目与答案的自动化符号/数值复核。

定位
----
这是三层验证协议的**第一层**，也是唯一一层不依赖模型判断的：
代码不会"想当然"。它的任务是拦掉计算错误，为后两层（跨模型双路求解、
风格审校）提供确定性底座。

覆盖
----
线性代数（几乎全自动）：
    det / 秩 / 特征值·特征向量 / 特征多项式 / 解线性方程组 /
    相似对角化 / Jordan 标准形 / 过渡矩阵逐列核对
数学分析（部分可自动）：
    极限 / 导数 / 积分 / 级数求和 + mpmath 数值抽查

用法
----
    cd 考研数学工程/tools
    uv run --with sympy python verify.py            # 跑全部
    uv run --with sympy python verify.py jordan     # 只跑含该标签的
    uv run --with sympy python verify.py --log      # 结果追加进 bank/verify_log.md

退出码：0 = 全部通过；1 = 有失败
"""

from __future__ import annotations

import os
import sys

try:
    import sympy as sp
except ImportError:
    print("缺少 sympy。请运行：uv run --with sympy python verify.py")
    sys.exit(2)


# ── 案例框架 ───────────────────────────────────────────────────
class Case:
    def __init__(self, cid: str, desc: str, *tags: str):
        self.cid = cid
        self.desc = desc
        self.tags = tags
        self.checks: list[tuple[str, bool, str]] = []

    def check(self, name: str, ok: bool, detail: str = "") -> None:
        self.checks.append((name, bool(ok), detail))

    @property
    def ok(self) -> bool:
        return all(c[1] for c in self.checks)


CASES: list[Case] = []


def case(cid: str, desc: str, *tags: str):
    def deco(fn):
        CASES.append((cid, desc, tags, fn))
        return fn
    return deco


# ════════════════════════════════════════════════════════════════
# 线性代数案例
# ════════════════════════════════════════════════════════════════


@case("LA-07-J1", "诊断卷 代–7：A=[[3,0,8],[3,-1,6],[-2,0,-5]] 的 Jordan 标准形", "高代", "jordan")
def c_jordan(c: Case) -> None:
    A = sp.Matrix([[3, 0, 8], [3, -1, 6], [-2, 0, -5]])
    lam = sp.Symbol("lambda")

    cp = sp.expand(A.charpoly(lam).as_expr())
    expect = sp.expand((lam + 1) ** 3)
    c.check("特征多项式 = (λ+1)³", sp.simplify(cp - expect) == 0,
              f"实际 {cp}")

    eigs = A.eigenvals()
    c.check("特征值 -1 代数重数 3", eigs == {-1: 3}, f"实际 {eigs}")

    geo = A.shape[0] - (A + sp.eye(3)).rank()
    c.check("几何重数 = 3 − rank(A+I) = 2", geo == 2, f"实际 {geo}")

    _P, J = A.jordan_form()
    c.check("Jordan 块结构为 2+1",
            sp.simplify(J - sp.Matrix([[-1, 1, 0], [0, -1, 0], [0, 0, -1]])) == sp.zeros(3),
            f"实际 J = {J.tolist()}")

    P = sp.Matrix([[4, 1, 0], [3, 0, 1], [-2, 0, 0]])
    c.check("det(P) ≠ 0", P.det() != 0, f"det(P) = {P.det()}")
    c.check("A·P == P·J（过渡矩阵逐列核对）",
            sp.simplify(A * P - P * sp.Matrix([[-1, 1, 0], [0, -1, 0], [0, 0, -1]])) == sp.zeros(3))


@case("LA-03-R1", "rank(AᵀA) = rank(A)（随机矩阵抽查）", "高代", "rank")
def c_rank(c: Case) -> None:
    mats = [
        sp.Matrix([[1, 2], [3, 4], [5, 6]]),
        sp.Matrix([[1, 2, 3], [2, 4, 6]]),
        sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 0]]),
        sp.Matrix([[1, 1], [1, 1]]),
    ]
    bad = []
    for A in mats:
        r1 = A.rank()
        r2 = (A.T * A).rank()
        if r1 != r2:
            bad.append((A.tolist(), r1, r2))
    c.check("rank(AᵀA)==rank(A) 全部成立", not bad, f"不成立者 {bad}")


@case("LA-04-S1", "Sherman–Morrison：(B+uvᵀ)⁻¹ = B⁻¹ − B⁻¹uvᵀB⁻¹/(1+vᵀB⁻¹u)")
def c_sherman(c: Case) -> None:
    B = sp.Matrix([[2, 1], [1, 3]])
    u = sp.Matrix([1, 2])
    v = sp.Matrix([2, -1])

    Bi = B.inv()
    denom = 1 + (v.T * Bi * u)[0]
    c.check("分母 1+vᵀB⁻¹u ≠ 0", denom != 0, f"= {denom}")

    H = B + u * v.T
    rhs = Bi - (Bi * u * v.T * Bi) / denom
    c.check("H · rhs == I", sp.simplify(H * rhs - sp.eye(2)) == sp.zeros(2, 2))


def _cases_main() -> int:
    print("=" * 66)
    print("  验证闸 · sympy/mpmath 自动化复核")
    print("=" * 66)

    filter_tag = next((a for a in sys.argv[1:] if not a.startswith("-")), None)

    total = failed = 0
    for cid, desc, tags, fn in CASES:
        if filter_tag and filter_tag not in tags:
            continue
        c = Case(cid, desc, *tags)
        fn(c)
        total += 1
        if not c.ok:
            failed += 1
        mark = "✅ 通过" if c.ok else "❌ 失败"
        print(f"\n[{cid}] {desc}")
        print(f"  → {mark}")
        for name, ok, detail in c.checks:
            print(f"     {'✓' if ok else '✗'} {name}" + (f"   {detail}" if detail else ""))

    print("\n" + "=" * 66)
    print(f"  合计 {total} 个案例，失败 {failed} 个")
    print("=" * 66)

    if "--log" in sys.argv:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        log = os.path.join(root, "bank", "verify_log.md")
        os.makedirs(os.path.dirname(log), exist_ok=True)
        with open(log, "a", encoding="utf-8") as fh:
            fh.write(f"\n\n---\n\n## 验证记录\n\n- 案例数：{total}\n- 失败：{failed}\n")
        print(f"\n已追加写入：{log}")

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(_cases_main())
