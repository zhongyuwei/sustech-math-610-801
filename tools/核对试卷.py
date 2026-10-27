#!/usr/bin/env python3
"""用户 OCR 逐卷计算证据；证明仍须读 bank/核对-*.md，不把抽查当证明。"""
import argparse
import sympy as s
import mpmath as mp

CASES = {}

def paper(name):
    def deco(fn):
        CASES[name] = fn
        return fn
    return deco

def check(name, condition, detail=""):
    assert bool(condition), (name, detail)
    print("PASS", name, detail)

@paper("801-2023")
def la2023():
    A = s.Matrix([[1,4,2,3],[3,12,6,8],[2,8,4,8]])
    v = s.Matrix([-3,0,0,s.Rational(9,4)])
    check("Q1 particular", A*v == s.Matrix([s.Rational(15,4),9,12]))
    N = s.Matrix([[-4,-2],[1,0],[0,1],[0,0]])
    check("Q1 correct null basis", A*N == s.zeros(3,2) and N.rank()==2)
    bad = A*s.Matrix([2,0,0,-1])
    check("Q1 supplied beta is NOT null", bad != s.zeros(3,1), str(bad.T))
    x = s.symbols("x")
    check("Q2 factorization", s.expand((x-2)*(x*x+2*x+2)) == x**3-2*x-4)
    C = s.Matrix([[-1,-1],[1,-1]])
    check("Q2 real block", C**3-2*C-4*s.eye(2)==s.zeros(2))
    for size in range(1,7):
        N=s.zeros(size)
        for i in range(size-1): N[i,i+1]=1
        R=s.zeros(size)
        for j in range(size): R += 2*s.binomial(s.Rational(1,2),j)*(N/4)**j
        check("Q4 root block size="+str(size), R**2 == 4*s.eye(size)+N)
    a=s.eye(3)
    b=s.Matrix([[1,0,1],[0,1,1],[1,1,1]])
    check("Q7 distinct admissible determinants", a.det()==1 and b.det()==-1)
    vec=[s.Matrix(v) for v in [(1,0),(-1,0),(0,1),(0,-1)]]
    check("Q9 literal counterexample", vec[0].dot(vec[1])<0 and len(vec)>2+1)

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", choices=list(CASES)+["all"])
    args=parser.parse_args()
    for key,fn in CASES.items():
        if args.paper in (key,"all"):
            print("\n",key)
            fn()
