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

@paper("610-2022")
def ma2022():
    x,y,z=s.symbols("x y z",real=True)
    check("Q1 leading difference",s.limit((s.tan(x)-s.sin(x))/x**3,x,0)==s.Rational(1,2))
    f=s.exp(x+y*y)+s.sin(x*x*y)
    check("Q2 directional",s.diff(f,x).subs({x:0,y:0})/2+s.sqrt(3)*s.diff(f,y).subs({x:0,y:0})/2==s.Rational(1,2))
    F=z*z*y-x*z**3-1
    D=s.diff(F,z)
    check("Q2 implicit derivatives",s.simplify(s.diff(F,x)+D*z**3/D)==0 and s.simplify(s.diff(F,y)-D*z**2/D)==0)
    M=s.Matrix([[1,1,s.Rational(1,2)],[1,-s.Rational(1,2),-1]])
    rhs=s.Matrix([-s.Rational(9,2),9])
    p=M.T*(M*M.T).inv()*rhs
    check("Q3 nearest point",M*p==rhs and p.dot(p)==45,str(p.T)+" distance="+str(s.sqrt(p.dot(p))))
    h=s.symbols("h",positive=True)
    check("Q8 correct factor", ((h*h+h*h)/(h*h))==2 and ((h*h+h*h)/((2*h)**2))!=2)
    r,t=s.symbols("r t",positive=True)
    check("Q6 minimum",s.integrate(4*s.pi*(3*r**4-3*r*r),(r,0,1))==-8*s.pi/5)
    check("Q9 sum",s.integrate((1-t)/(2*(1+t*t)),(t,0,1))==s.pi/8-s.log(2)/4)
    left=s.limit((s.Abs(x-s.Rational(1,2)))/(x-s.Rational(1,2)),x,s.Rational(1,2),dir="-")
    right=s.limit((s.Abs(x-s.Rational(1,2)))/(x-s.Rational(1,2)),x,s.Rational(1,2),dir="+")
    check("Q4 continuous example not differentiable",left==-1 and right==1)
    mp.mp.dps=40
    for val in [mp.mpf('0.1'),mp.mpf('0.01'),mp.mpf('0.001')]:
        ans=mp.expm1((mp.tan(val)-mp.sin(val))*mp.log(val))/(val**3*mp.log(val))
        check("Q1 numerical "+str(val),abs(ans-mp.mpf('0.5'))<mp.mpf('0.01'),str(ans))

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", choices=list(CASES)+["all"])
    args=parser.parse_args()
    for key,fn in CASES.items():
        if args.paper in (key,"all"):
            print("\n",key)
            fn()
