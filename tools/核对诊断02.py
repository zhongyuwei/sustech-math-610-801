#!/usr/bin/env python3
"""诊断02的符号/数值计算闸。一般证明与条件审查另见答案，不冒充跨模型复核。"""
import sympy as s
import mpmath as mp

def check(name, ok):
    assert bool(ok), name
    print("PASS", name)

N=s.symbols("N",integer=True,positive=True)
check("补数1 Darboux upper sums",s.limit((N+1)/(2*N),N,s.oo)==s.Rational(1,2))
check("补数2 nonmonotone ratio",s.Rational(1,1)>s.Rational(1,2)<s.Rational(2,3))
for r in (0,1):
    for t in (0,1):
        check(f"补数2 ceiling subadditivity parity={r,t}",s.ceiling(s.Rational(r+t,2))<=s.ceiling(s.Rational(r,2))+s.ceiling(s.Rational(t,2)))
x,y,z=s.symbols("x y z",real=True)
F=y*z*z-x*z**3-4
base={x:0,y:1,z:2};bad={x:1,y:3,z:2}
check("补数3 regular implicit point",F.subs(base)==0 and s.diff(F,z).subs(base)==4)
zx=-s.diff(F,x)/s.diff(F,z);zy=-s.diff(F,y)/s.diff(F,z)
check("补数3 partial and directional",zx.subs(base)==2 and zy.subs(base)==-1 and (3*zx/5+4*zy/5).subs(base)==s.Rational(2,5))
check("补数3 impossible differentiable branch",F.subs(bad)==0 and s.diff(F,z).subs(bad)==0 and s.diff(F,x).subs(bad)==-8)
r=s.symbols("r",real=True)
check("补数4 triple integral",s.integrate(s.pi*r*(8-r*r-r**4/4),(r,0,2))==28*s.pi/3)
field=s.Matrix([y*y-2*y,z*z-2*z,x*x-2*x])
curl=s.Matrix([s.diff(field[2],y)-s.diff(field[1],z),s.diff(field[0],z)-s.diff(field[2],x),s.diff(field[1],x)-s.diff(field[0],y)])
check("补数5 Stokes normal integrand",s.simplify(curl.dot(s.ones(3,1)/s.sqrt(3)).subs(z,-x-y)-2*s.sqrt(3))==0)
theta=s.symbols("theta",real=True)
u=s.Matrix([1,-1,0])/s.sqrt(2);v=s.Matrix([1,1,-2])/s.sqrt(6)
curve=2*(u*s.cos(theta)+v*s.sin(theta))
sub={x:curve[0],y:curve[1],z:curve[2]}
direct=s.integrate(s.expand_trig(field.subs(sub, simultaneous=True).dot(s.diff(curve,theta))),(theta,0,2*s.pi))
check("补数5 independent direct line integral",s.simplify(direct-8*s.sqrt(3)*s.pi)==0)
check("补数6 Gauss minimum integral",s.integrate(4*s.pi*(3*r**4-12*r*r),(r,0,2))==-256*s.pi/5)
n=s.symbols("n",integer=True,positive=True)
bn=s.integrate(x*s.sin(n*x)/2,(x,-s.pi,s.pi))/s.pi
check("补数7 Fourier coefficient",s.simplify(bn-(-1)**(n+1)/n)==0)
check("补数7 Parseval",s.integrate((x/2)**2,(x,-s.pi,s.pi))/s.pi==s.pi*s.pi/6)
mp.mp.dps=30
for val in [mp.mpf(0),mp.pi/3,mp.pi,-mp.pi]:
    partial=mp.fsum([(-1)**k*(mp.cos(k*val)-1)/(k*k) for k in range(1,2001)])
    check("补数7 numerical sum "+str(val),abs(partial-val*val/4)<mp.mpf('0.001'))
t=s.symbols("t",real=True)
check("补数8 sum",s.integrate((1-t)/(2*(1+t*t)),(t,0,1))==s.pi/8-s.log(2)/4)
bound=s.integrate(t**(n-1)*(1-t)**2/2,(t,0,1))
check("补数8 summable bound",s.simplify(bound-1/(n*(n+1)*(n+2)))==0)

p=t**3-t*t+2*t-2
check("补代1 squarefree factorization",s.expand(p-(t-1)*(t*t+2))==0 and s.gcd(p,s.diff(p,t))==1)
C=s.Matrix([[0,-2],[1,0]])
check("补代1 real block",C**3-C**2+2*C-2*s.eye(2)==s.zeros(2))
N=s.Matrix([[0,1,0],[0,0,1],[0,0,0]])
check("补代2 obstruction",N**2!=s.zeros(3) and N**3==s.zeros(3))
B=s.Matrix([[0,0,1],[0,0,0],[0,1,0]])
check("补代2 singular root",B*B==s.Matrix([[0,1,0],[0,0,0],[0,0,0]]))
B=2*s.eye(3)+N/4-N**2/64
check("补代2 invertible root",B*B==4*s.eye(3)+N)
A=s.Matrix([[1,2,0],[0,0,0],[0,0,2]])
K1=s.Matrix([[-2,0],[1,0],[0,0]]);K2=s.Matrix([[0,-2],[0,1],[0,0]])
check("补代3 kernel bases",A.rank()==2 and A*K1==A*K2==s.zeros(3,2) and s.Matrix.hstack(K1.reshape(6,1),K2.reshape(6,1)).rank()==2)
t=s.symbols("t",real=True)
M=s.Matrix([[2,1,1],[1,2,2],[1,2,t]])
P=s.Matrix([[1,0,0],[0,1,-1],[0,0,1]])
check("补代4 congruence",P.det()==1 and P.T*M*P==s.Matrix([[2,1,0],[1,2,0],[0,0,t-2]]))
check("补代4 singular kernel",M.subs(t,2)*s.Matrix([0,-1,1])==s.zeros(3,1) and M.subs(t,2).rank()==2 and s.expand(M.det()-3*(t-2))==0)
A=s.Matrix([[1,1,-1],[1,1,1],[-1,1,1]])
Q=s.Matrix.hstack(s.Matrix([1,-1,1])/s.sqrt(3),s.Matrix([1,1,0])/s.sqrt(2),s.Matrix([-1,1,2])/s.sqrt(6))
check("补代5 orthogonal basis and eigenvalues",s.simplify(Q.T*Q)==s.eye(3) and s.simplify(Q.T*A*Q)==s.diag(-1,2,2))
G=s.Matrix([[2,-1,0],[-1,2,-1],[0,-1,2]])
Gi=s.Matrix([[3,2,1],[2,4,2],[1,2,3]])/4
check("补代6 Gram and dual",[G[:i,:i].det() for i in range(1,4)]==[2,3,4] and G*Gi==s.eye(3) and Gi.T*G*Gi==Gi)
H=s.Matrix([[2,1],[1,2]])
check("补代6 dropped-condition counterexample",H[0,0]>0 and H.det()>0 and H.inv()[0,1]==-s.Rational(1,3))
u,v=s.symbols("u v")
C=s.Matrix([[t,1],[0,-t]]);D=s.Matrix([[u,v],[-2*t*u,-u]])
check("补代7 all-parameter solution",s.expand(C*D+D*C)==s.zeros(2))
check("补代7 solution basis independent",s.Matrix.hstack(s.diff(D,u).reshape(4,1),s.diff(D,v).reshape(4,1)).rank()==2)
print("All 15 questions: computational gates passed; proofs and independent review status are documented separately.")
