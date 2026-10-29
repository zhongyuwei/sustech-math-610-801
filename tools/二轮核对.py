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
    h=s.symbols("h",nonzero=True)
    z=s.symbols("z")
    for size in range(1,8):
        root=sum(h*s.binomial(s.Rational(1,2),j)*(z/h**2)**j for j in range(size))
        residue=s.rem(s.expand(root**2-(h*h+z)),z**size,z)
        check("Q4 formal root identity modulo N^"+str(size),s.simplify(residue)==0)
    A=s.Matrix([[1,2,0],[0,0,0],[0,0,3]])
    T=s.diag(A,A)
    check("Q5 two-column representation and endpoint ranks",T.rank()==2*A.rank())
    check("Q5 zero and invertible endpoints",s.zeros(6).rank()==0 and s.eye(6).rank()==6)

@paper("610-2022")
def ma2022():
    x=s.symbols("x",positive=True)
    u=(s.tan(x)-s.sin(x))*s.log(x)
    ratio=(s.exp(u)-1)/(x**3*s.log(x))
    check("Q1 full expression on positive domain",s.limit(ratio,x,0,dir="+")==s.Rational(1,2))
    check("Q1 recalled denominator power two",s.limit(x*ratio,x,0,dir="+")==0)
    p=s.Matrix([2,-4,-5]);a=s.Matrix([1,1,s.Rational(1,2)]);b=s.Matrix([1,-s.Rational(1,2),-1])
    check("Q3 Lagrange multipliers",2*p==-4*a+8*b)
    t=s.symbols("t",real=True);d=s.Matrix([-1,2,-2])
    check("Q3 global line minimum",s.expand((p+t*d).dot(p+t*d))==45+9*t*t)
    y,z=s.symbols("y z",real=True)
    field=s.Matrix([y*y-y,z*z-z,x*x-x])
    e=s.Matrix([1,-1,0])/s.sqrt(2);f=s.Matrix([1,1,-2])/s.sqrt(6)
    curve=e*s.cos(t)+f*s.sin(t)
    expr=field.subs({x:curve[0],y:curve[1],z:curve[2]},simultaneous=True).dot(s.diff(curve,t))
    direct=s.integrate(s.expand_trig(expr),(t,0,2*s.pi))
    check("Q5 direct oriented line integral",s.simplify(direct-s.sqrt(3)*s.pi)==0)
    div=s.diff(x**3-x,x)+s.diff(y**3-y,y)+s.diff(z**3-z,z)
    check("Q6 divergence",s.expand(div-3*(x*x+y*y+z*z-1))==0)
    m=s.symbols("m",real=True)
    h=s.symbols("h",positive=True)
    fa,fm,fb=s.symbols("fa fm fb")
    q=fm+(fb-fa)*(t-m)/(2*h)+(fa+fb-2*fm)*(t-m)**2/(2*h*h)
    check("Q8 three-node interpolation",s.simplify(q.subs(t,m-h)-fa)==s.simplify(q.subs(t,m)-fm)==s.simplify(q.subs(t,m+h)-fb)==0)
    check("Q8 second derivative factor",s.simplify(s.diff(q,t,2)-(fa+fb-2*fm)/h**2)==0)
    check("Q9 Wolfram result equals local result",s.simplify((s.pi-s.log(4))/8-(s.pi/8-s.log(2)/4))==0)
    k=s.symbols("k",integer=True,positive=True)
    check("Q10 no constant term",s.Sum(s.Function("c")(k)*s.Integer(0)**k,(k,1,s.oo)).doit()==0)

@paper("801-2022")
def la2022():
    p,q=2,3
    Np=s.zeros(p);Nq=s.zeros(q)
    for i in range(p-1):Np[i,i+1]=1
    for i in range(q-1):Nq[i,i+1]=1
    K=s.kronecker_product(s.eye(q),Np)-s.kronecker_product(Nq.T,s.eye(p))
    check("Q3 commutator nilpotency bound",K**(p+q-1)==s.zeros(p*q) and K**(p+q-2)!=s.zeros(p*q))
    N=s.Matrix([[0,1],[0,0]])
    adN=s.kronecker_product(s.eye(2),N)-s.kronecker_product(N.T,s.eye(2))
    check("Q3 exponent need not be original dimension",adN**2!=s.zeros(4) and adN**3==s.zeros(4))
    d=s.symbols("d",nonzero=True)
    inverse=s.zeros(p*q)
    for j in range(p+q-1):inverse+=(-1)**j*K**j/d**(j+1)
    check("Q3 unequal-root block invertible",s.simplify((d*s.eye(p*q)+K)*inverse-s.eye(p*q))==s.zeros(p*q))
    A=s.diag(s.Matrix([[0,1],[0,0]]),s.Matrix([[1]]))
    ad=s.kronecker_product(s.eye(3),A)-s.kronecker_product(A.T,s.eye(3))
    check("Q3 generalized zero space dimension",9-(ad**5).rank()==5)
    units=[]
    for i in range(3):
        for j in range(3):
            E=s.zeros(3);E[i,j]=1;units.append(E)
    comm=[(E*F-F*E).reshape(9,1) for E in units for F in units]
    C=s.Matrix.hstack(*comm)
    check("Q5 commutators span traceless subspace at n=3",C.rank()==8 and all(s.trace(E*F-F*E)==0 for E in units for F in units))
    a,b,c,u,v,w=s.symbols("a b c u v w",real=True)
    A=s.Matrix([[a,b],[b,c]]);S=s.Matrix([[u,v],[v,w]])
    check("Q7 real symmetric similar representative",s.simplify(S*(A*S*S)-(S*A*S)*S)==s.zeros(2) and s.simplify(S*A*S-(S*A*S).T)==s.zeros(2))
    f,g,beta=s.symbols("f g beta",real=True)
    alpha=s.Matrix([f,g]);Ai=A.inv();h=Ai*alpha
    M=A.row_join(alpha).col_join(alpha.T.row_join(s.Matrix([[beta]])))
    P=s.eye(3);P[:2,2]=-h
    target=s.diag(A,s.Matrix([[beta-(alpha.T*h)[0]]]))
    check("Q8 symbolic Schur congruence",s.simplify(P.T*M*P-target)==s.zeros(3) and P.det()==1)
    kernel=s.Matrix.vstack(-h,s.Matrix([1]))
    check("Q8 kernel branch residual",s.simplify(M*kernel-s.Matrix([0,0,beta-(alpha.T*h)[0]]))==s.zeros(3,1))

@paper("610-2020")
def ma2020():
    x=s.symbols("x",real=True)
    n=s.symbols("n",integer=True,positive=True)
    check("Q7 cosine coefficient of sum function",s.simplify(s.integrate(x*x*s.cos(n*x)/4,(x,-s.pi,s.pi))/s.pi-(-1)**n/n**2)==0)
    check("Q7 constant coefficient",s.integrate(x*x/4,(x,-s.pi,s.pi))/s.pi==s.pi*s.pi/6)
    k=s.symbols("k",positive=True)
    lower=s.pi/(3*s.sqrt(2*s.pi*k+s.pi/3))
    check("Q6 absolute-integral lower-bound order",s.simplify(s.limit(s.sqrt(k)*lower,k,s.oo)-s.sqrt(s.pi)/(3*s.sqrt(2)))==0)
    g=s.exp(-x*x)
    check("Q10 signed Dirichlet counterexample absolute values",s.simplify(s.Abs(g)-g)==0 and s.simplify(s.Abs(-g)-g)==0)
    check("Q10 absolute integrals are finite",s.integrate(g,(x,-s.oo,s.oo))==s.sqrt(s.pi) and s.integrate(s.Abs(x)*g,(x,-s.oo,s.oo))==1)
    gap=2*s.integrate(g,(x,0,1))
    check("Q10 positive Darboux gap on [0,1]",s.simplify(gap-s.sqrt(s.pi)*s.erf(1))==0 and gap.evalf()>0)
    u=s.symbols("u",positive=True)
    smooth=s.exp(-u*x)*s.sin(x)/x
    check("diagnostic01 regular integrand at zero",s.limit(smooth,x,0)==1)
    check("diagnostic01 parameter derivative",s.simplify(s.diff(smooth,u)+s.exp(-u*x)*s.sin(x))==0)
    check("diagnostic01 integrable derivative majorant",s.integrate(s.exp(-u*x),(x,0,s.oo))==1/u)

@paper("801-2021")
def la2021():
    u=s.Matrix(s.symbols("u1:4"));v=s.Matrix(s.symbols("v1:4"))
    A=u*v.T;k=(v.T*u)[0]
    check("Q1 rank-one trace identity",s.simplify(s.trace(A)-k)==0 and s.simplify(A*A-k*A)==s.zeros(3))
    check("Q1 inverse residual under k=0",s.simplify((s.eye(3)-A)*(s.eye(3)+A)-s.eye(3)+k*A)==s.zeros(3))
    entries=s.symbols("a0:9",real=True);B=s.Matrix(3,3,entries)
    norm=sum((B[i,j]-B[j,i])**2 for i in range(3) for j in range(3))
    check("Q2 Frobenius identity",s.expand(norm-2*(s.trace(B*B.T)-s.trace(B*B)))==0)
    a,b,c=s.symbols("a b c")
    S=s.Matrix([[1,a,b],[0,1,c],[0,0,1]])
    for m in (1,2,3):
        H=S.inv()[m:,:];basis=S[:,:m]
        check("Q3 construction with m="+str(m),s.simplify(H*basis)==s.zeros(3-m,m) and H.rank()==3-m and basis.rank()==m)
    for n in range(1,5):
        aa=s.symbols("a0:"+str(n));bb=s.symbols("b0:"+str(n))
        M=s.diag(*aa)+s.Matrix(bb)*s.ones(1,n)
        expected=s.prod(aa)+sum(bb[i]*s.prod(aa[j] for j in range(n) if j!=i) for i in range(n))
        check("Q4 division-free polynomial determinant n="+str(n),s.expand(M.det()-expected)==0)

@paper("610-2019")
def ma2019():
    x=s.symbols("x",real=True)
    xp=s.symbols("xp",positive=True)
    delta=s.atan(xp)-xp/(1+xp*xp)
    check("Q4 monotone amplitude justification",s.simplify(s.diff(delta,xp)-2*xp*xp/(1+xp*xp)**2)==0 and s.limit(delta,xp,0,dir="+")==0)
    n=s.symbols("n",integer=True,positive=True)
    S=s.pi*s.pi/6-s.pi*x/2+x*x/4
    check("Q5 cosine coefficients of explicit sum",s.simplify(s.integrate(S*s.cos(n*x),(x,0,2*s.pi))/s.pi-1/n**2)==0)
    check("Q5 sine and constant coefficients",s.integrate(S*s.sin(n*x),(x,0,2*s.pi))==0 and s.integrate(S,(x,0,2*s.pi))==0)
    check("Q5 failure of differentiability at zero",s.diff(S,x).subs(x,0)==-s.pi/2 and s.diff(S,x).subs(x,2*s.pi)==s.pi/2)
    a=1/(2*s.pi*n);b=1/(2*s.pi*n+1/n)
    actual=(b*b*s.sin(1/b)-a*a*s.sin(1/a))/(b-a)
    expected=-n*s.sin(1/n)*(2*s.pi*n)/(2*s.pi*n+1/n)
    check("Q7 exact counterexample quotient",s.simplify(actual-expected)==0)
    check("Q7 positive distinct vanishing nodes",a.is_positive and b.is_positive and s.simplify(a-b).is_positive and s.limit(a,n,s.oo)==s.limit(b,n,s.oo)==0)
    check("Q7 actual quotient limit",s.limit(actual,n,s.oo)==-1)
    c,a0=s.symbols("c a0",real=True)
    l=s.symbols("l",positive=True)
    point=c/(1-l)+l**n*(a0-c/(1-l))
    previous=point.subs(n,n-1)
    check("Q8 model recurrence respects contraction formula",s.simplify(point-c-l*previous)==0)

@paper("801-2020")
def la2020():
    def coefficient(C):
        a,b,c,d=C[0,0],C[0,1],C[1,0],C[1,1]
        return s.Matrix([[2*a,c,b,0],[b,a+d,0,b],[c,0,a+d,c],[0,c,b,2*d]])
    examples=[(s.zeros(2),4),(s.Matrix([[0,1],[0,0]]),2),(s.diag(1,-1),2),(s.diag(0,1),1),(s.diag(1,2),0)]
    for C,nullity in examples:
        check("Q3 solution-space dimension "+str(nullity)+" for "+str(list(C)),4-coefficient(C).rank()==nullity)
    a,b=s.symbols("a b")
    u=s.Matrix([1,a]);v=s.Matrix([-1-a*b,b]);M=s.eye(2)+u*v.T
    check("Q5 singular update branch",(v.T*u)[0]==-1 and s.simplify(M*u)==s.zeros(2,1) and M.det()==0 and s.trace(M)==1)
    for n in range(1,7):
        D=s.zeros(n+1,n);D[0,0]=1;D[n,n-1]=1
        for i in range(1,n):D[i,i-1]=-1;D[i,i]=1
        A=s.Matrix(n,n,lambda i,j:2 if i==j else (-1 if abs(i-j)==1 else 0))
        check("Q6 explicit Gram factor n="+str(n),D.T*D==A and D.rank()==n)
    a,b,c,lam,mu=s.symbols("a b c lam mu")
    P=s.Matrix([[1,a,b],[0,1,c],[0,0,1]])
    J=s.Matrix([[lam,1,0],[0,lam,0],[0,0,mu]])
    R=s.Matrix([[0,1,0],[1,0,0],[0,0,1]])
    A=P*J*P.inv();S=P.inv().T*R*P.inv()
    check("Q9 explicit transpose-similarity certificate",s.simplify(S*A-A.T*S)==s.zeros(3) and s.simplify(S.det())==-1)

@paper("801-2019")
def la2019():
    x=s.Matrix(s.symbols("x1:6"));y=s.Matrix(s.symbols("y1:6"))
    A=s.eye(5)+x*y.T;d=1+(y.T*x)[0]
    check("Q4 full five-dimensional symbolic determinant",s.expand(A.det(method="domain-ge")-d)==0)
    check("Q4 symbolic inverse residual",s.simplify(A*(s.eye(5)-x*y.T/d)-s.eye(5))==s.zeros(5))
    a,b,c,u,v,z1,z2=s.symbols("a b c u v z1 z2",real=True)
    H=s.Matrix([[a,b],[b,c]]);y=s.Matrix([u,v]);z=s.Matrix([z1,z2])
    dy=(y.T*H*y)[0];yz=(y.T*z)[0]
    C=s.eye(2)-y*y.T*H/dy
    updated=H-H*y*y.T*H/dy+z*z.T/yz
    check("Q6 projection-plus-positive-term identity",s.simplify(updated-C.T*H*C-z*z.T/yz)==s.zeros(2))
    B=s.Matrix(2,2,s.symbols("b0:4"));R=s.Matrix(2,2,s.symbols("r0:4"))
    expected=-B.T*H.inv()*B+(R+H.inv()*B).T*H*(R+H.inv()*B)
    check("Q8 matrix completion of square",s.simplify(R.T*B+R.T*H*R+B.T*R-expected)==s.zeros(2))
    transform=s.Matrix([[0,1],[0,0]]);basis=s.Matrix([0,1]);image=transform*basis
    check("Q9 restriction need not preserve U",s.Matrix.hstack(basis,image).rank()==2 and image.rank()==basis.rank()==1)
    a=s.symbols("a",real=True)
    A=s.Matrix([[1,a],[0,1]]);U=(A.T*A+s.eye(2))/s.sqrt(a*a+4)
    T=A*U.inv()
    check("Q10 polar decomposition parameter family",s.simplify(U*U-A.T*A)==s.zeros(2) and s.simplify(T.T*T-s.eye(2))==s.zeros(2) and s.simplify(T*U-A)==s.zeros(2))
    A=s.diag(-1,2);U=s.diag(1,2);T=s.diag(-1,1)
    check("Q10 negative determinant is allowed",T*U==A and T.T*T==s.eye(2) and T.det()==-1)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper",choices=list(CASES)+["all"])
    args=parser.parse_args()
    for key,fn in CASES.items():
        if args.paper in (key,"all"):
            print(key)
            fn()
