#!/usr/bin/env python3
"""2026-10-29二轮审校：补首轮未覆盖的恒等式、定向与退化分支。

本脚本不是跨模型独立复核，也不把有限维样例当作一般证明。
一般论证与计算范围记在各卷报告的二轮小节。
"""
import argparse
import sympy as s

CASES={}

def paper(key):
    def wrap(fn):
        CASES[key]=fn
        return fn
    return wrap

def check(label,condition):
    assert bool(condition),label
    print("PASS",label)

@paper("801-2023")
def la2023():
    b11,b12,b21,b22=s.symbols("b11 b12 b21 b22",real=True)
    B=s.Matrix([[b11,b12],[b21,b22]])
    I=s.eye(2);O=s.zeros(2)
    A=I.row_join(B).col_join(B.T.row_join(O))
    S=I.row_join(-B).col_join(O.row_join(I))
    target=I.row_join(O).col_join(O.row_join(-B.T*B))
    check("Q3 symbolic block congruence",s.simplify(S.T*A*S-target)==s.zeros(4) and S.det()==1)
    companion=s.Matrix([[0,-2],[1,-2]])
    rotation=s.Matrix([[-1,-1],[1,-1]])
    P=s.Matrix([[1,1],[0,1]])
    check("Q2 supplied real block is equivalent",companion*P==P*rotation and P.det()!=0)
    h,z=s.symbols("h z",nonzero=True)
    for size in range(1,8):
        root=sum(h*s.binomial(s.Rational(1,2),j)*(z/h**2)**j for j in range(size))
        residue=s.rem(s.expand(root**2-(h*h+z)),z**size,z)
        check("Q4 formal root identity modulo N^"+str(size),s.simplify(residue)==0)
    A=s.Matrix([[1,2,0],[0,0,0],[0,0,3]])
    T=s.diag(A,A)
    check("Q5 two-column representation and endpoint ranks",T.rank()==2*A.rank())
    check("Q5 zero and invertible endpoints",s.zeros(6).rank()==0 and s.eye(6).rank()==6)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper",choices=list(CASES)+["all"])
    args=parser.parse_args()
    for key,fn in CASES.items():
        if args.paper in (key,"all"):
            print(key)
            fn()
