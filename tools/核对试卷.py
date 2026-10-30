#!/usr/bin/env python3
"""用户 OCR 逐卷计算证据；证明仍须读 papers/科目/年份/核对记录.md，不把抽查当证明。"""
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
    check("Q1 answer OCR misrecognized beta is NOT null", bad != s.zeros(3,1), str(bad.T))
    correct=s.Matrix([2,0,-1,0])
    gamma=s.Matrix([4,-1,0,0])
    check("Q1 user-confirmed PDF beta forms a nullspace basis", A*correct==s.zeros(3,1) and A*gamma==s.zeros(3,1) and s.Matrix.hstack(correct,gamma).rank()==2)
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
    a,b,c,d=s.symbols("a b c d")
    B=s.Matrix([[a,b],[c,d]])
    gb=s.groebner(list(B*B-s.Matrix([[0,1],[0,0]])),a,b,c,d)
    check("Q4 J2(0) has no complex square root",len(gb.polys)==1 and gb.polys[0].as_expr()==1)
    a=s.eye(3)
    b=s.Matrix([[1,0,1],[0,1,1],[1,1,1]])
    check("Q7 distinct admissible determinants", a.det()==1 and b.det()==-1)
    a,b=s.symbols("a b",real=True)
    U=s.Matrix([[a,-b],[b,a]])
    check("Q8 real two-dimensional invertible subspace",s.expand(U.det()-a*a-b*b)==0)
    check("Q8 arbitrary zero ambient counterexample",s.zeros(1).rank()==0 and s.zeros(1).det()==0)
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

@paper("801-2022")
def la2022():
    A=s.Matrix([[1,2,3,1,4,1],[1,0,1,0,1,0],[2,1,3,1,1,2],[1,1,2,0,2,-1]])
    u,v=s.symbols("u v")
    sol=s.Matrix([1-u,1-u+v,u,-2-3*v,0,v])
    check("Q1 solution and rank",A*sol==s.Matrix([1,1,1,2]) and A.rank()==4)
    A=s.diag(1,1,0);B=s.Matrix([[0,0,0],[1,0,0],[0,1,0]])
    check("Q2 counterexample",(A*B)**2==s.zeros(3) and (B*A)**2!=s.zeros(3),str((B*A)**2))
    a=s.symbols("a")
    C=s.Matrix(5,5,lambda i,j:a+(i+j)%5+1)
    check("Q4 determinant",s.simplify(C.det()-625*(a+3))==0)
    A=s.Matrix([[4,4,4],[-2,3,6],[1,3,6]])
    t=s.symbols("t")
    check("Q6 characteristic and geometric",s.factor(A.charpoly(t).as_expr())==(t-2)**2*(t-9) and (A-2*s.eye(3)).rank()==2)
    P=s.Matrix([[2,1,24],[-2,0,11],[1,0,19]])
    J=s.Matrix([[2,1,0],[0,2,0],[0,0,9]])
    check("Q6 basis columns",P.det()==49 and A*P==P*J)
    G=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
    check("Q9 Gram inverse example",all(x>=0 for x in G.inv()),str(G.inv()))

@paper("610-2020")
def ma2020():
    x,y,r,t=s.symbols("x y r t",real=True)
    check("Q1 limit",s.limit((s.exp(s.tan(x))-s.exp(s.sin(x)))/(x*s.log(s.cos(x))),x,0)==-1)
    check("Q3 zero distance family",s.expand(2*t-(2*t+5)+5)==0)
    check("Q4 triple integral",s.integrate(s.pi*r*(3-r*r-r**4/4),(r,0,s.sqrt(2)))==5*s.pi/3)
    n=s.symbols("n",integer=True,positive=True)
    bn=s.integrate(x*s.sin(n*x),(x,-s.pi,s.pi))/s.pi
    check("Q7 Fourier sine coefficient",s.simplify(bn-2*(-1)**(n+1)/n)==0)
    P=s.exp(y*y-x*x)*s.cos(2*x*y)
    Q=s.exp(y*y-x*x)*s.sin(2*x*y)
    check("Q9 Green closed form",s.simplify(s.diff(P,y)-s.diff(Q,x))==0)
    check("Q9 arc limit sign",-s.integrate(s.exp(-x*x),(x,-s.oo,s.oo))==-s.sqrt(s.pi))

@paper("801-2021")
def la2021():
    t=s.symbols("t")
    Ao=s.Matrix([[3,0,8],[3,-1,8],[-2,0,-6]])
    As=s.Matrix([[-3,0,8],[3,-1,8],[2,0,-6]])
    Ab=s.Matrix([[3,0,8],[3,-1,6],[-2,0,-5]])
    check("Q6 problem polynomial",s.expand(Ao.charpoly(t).as_expr()-(t+1)*(t*t+3*t-2))==0)
    check("Q6 supplied solution polynomial mismatch",s.expand(As.charpoly(t).as_expr()-(t+1)*(t*t+9*t+2))==0 and s.expand(As.charpoly(t).as_expr()-(t+1)**2*(t+2))!=0)
    check("Q6 old bank polynomial",s.expand(Ab.charpoly(t).as_expr()-(t+1)**3)==0)
    lp=(-3+s.sqrt(17))/2; lm=(-3-s.sqrt(17))/2
    def v(l): return s.Matrix([8*l+8,8*l,-5*l-1])
    P=s.Matrix.hstack(s.Matrix([0,1,0]),v(lp),v(lm))
    J=s.diag(-1,lp,lm)
    check("Q6 diagonal Jordan basis",s.simplify(P.det())!=0 and s.simplify(Ao*P-P*J)==s.zeros(3))
    A=s.Matrix([[0,0,0],[0,0,0],[1,s.I,0]])
    check("Q2 complex-domain counterexample",A*A.T==A*A==s.zeros(3) and A!=A.T)
    check("Q4 invalid determinant split",(s.eye(2)+s.ones(2)).det()==3 and s.eye(2).det()+s.ones(2).det()==1)
    Rx=s.diag(1,-1,-1);Ry=s.diag(-1,1,-1)
    check("Q8 circle counterexample",Rx.det()==Ry.det()==1 and Ry*Rx==s.diag(-1,-1,1) and (Ry*Rx-s.eye(3)).nullspace()==[s.Matrix([0,0,1])])

@paper("610-2019")
def ma2019():
    x=s.symbols("x",positive=True)
    n=s.symbols("n",positive=True)
    check("Q3 limit",s.limit((s.sin(x)-s.atan(x))/(s.tan(x)-s.sin(x)),x,0)==s.Rational(1,3))
    check("Q4 logarithmic comparison",s.limit(s.log(s.sin(x))/s.log(x),x,0,dir="+")==1)
    check("Q7 derivative at zero",s.limit(x*s.sin(1/x),x,0,dir="+")==0)
    slope=-n*s.sin(1/n)*(2*s.pi*n)/(2*s.pi*n+1/n)
    check("Q7 secant limit differs",s.limit(slope,n,s.oo)==-1)
    mp.mp.dps=30
    for k in [10,100]:
        a=1/(2*mp.pi*k);b=1/(2*mp.pi*k+mp.mpf(1)/k)
        actual=(b*b*mp.sin(1/b)-a*a*mp.sin(1/a))/(b-a)
        check("Q7 numerical counterexample n="+str(k),abs(actual+1)<mp.mpf('0.004'),str(actual))

@paper("801-2020")
def la2020():
    a,b,c,d,u,v,w=s.symbols("a b c d u v w")
    K=s.Matrix([[2*a,c,b,0],[b,a+d,0,b],[c,0,a+d,c],[0,c,b,2*d]])
    check("Q3 determinant",s.factor(K.det()-4*(a*d-b*c)*(a+d)**2)==0)
    C=s.Matrix([[a,b],[c,-a]]);D=s.Matrix([[u,v],[w,-u]])
    check("Q3 trace-zero branch",s.simplify(C*D+D*C-(2*a*u+c*v+b*w)*s.eye(2))==s.zeros(2))
    A=s.Matrix([[0,1,1,-1],[1,0,-1,1],[1,-1,0,1],[-1,1,1,0]])
    Q=s.Matrix([[1,1,1,1],[-1,1,1,-1],[-1,1,-1,1],[1,1,-1,-1]])/2
    check("Q4 orthogonal diagonalization",Q.T*Q==s.eye(4) and Q.T*A*Q==s.diag(-3,1,1,1))
    u=s.Matrix(s.symbols("u1 u2"));v=s.Matrix(s.symbols("v1 v2"))
    den=1+(v.T*u)[0]
    check("Q5 rank-one inverse",s.simplify((s.eye(2)+u*v.T)*(s.eye(2)-u*v.T/den)-s.eye(2))==s.zeros(2))
    for n in range(1,8):
        A=s.Matrix(n,n,lambda i,j:2 if i==j else (-1 if abs(i-j)==1 else 0))
        check("Q6 det n="+str(n),A.det()==n+1)

@paper("801-2019")
def la2019():
    C=s.Matrix([1,s.I])
    check("Q2 complex counterexample",C.rank()==1 and (C.T*C).rank()==0)
    x=s.Matrix([1,2,0,-1,3]);y=s.Matrix([2,0,1,1,-1])
    A=s.eye(5)+x*y.T;den=1+(y.T*x)[0]
    check("Q4 determinant and inverse",A.det()==den and A*(s.eye(5)-x*y.T/den)==s.eye(5))
    A=s.Matrix([[1,-3,3],[-2,-6,13],[-1,-4,8]])
    t=s.symbols("t");N=A-s.eye(3)
    check("Q5 characteristic and nullities",s.expand(A.charpoly(t).as_expr()-(t-1)**3)==0 and N.rank()==2 and (N*N).rank()==1 and N**3==s.zeros(3))
    P=s.Matrix([[3,0,1],[1,-2,0],[1,-1,0]])
    J=s.Matrix([[1,1,0],[0,1,1],[0,0,1]])
    check("Q5 Jordan basis",P.det()==1 and A*P==P*J)
    G=s.diag(1,-1);u=s.Matrix([1,1]);v=s.Matrix([1,-1])
    check("Q7 indefinite zero set not subspace",(u.T*G*u)[0]==(v.T*G*v)[0]==0 and ((u+v).T*G*(u+v))[0]==4)
    a,b,c,r=s.symbols("a b c r")
    check("Q8 completion of square",s.expand(c+2*r*b+r*r*a-(c-b*b/a+(r+b/a)**2*a))==0)

if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", choices=list(CASES)+["all"])
    args=parser.parse_args()
    for key,fn in CASES.items():
        if args.paper in (key,"all"):
            print("\n",key)
            fn()
