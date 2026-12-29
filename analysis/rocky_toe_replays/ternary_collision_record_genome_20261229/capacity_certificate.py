"""Certify positive coherent information for one physical ternary collision.
All entropy endpoints use rational root isolations and log Taylor remainder.
"""
import sympy as S, json
from fractions import Fraction as F
I=S.I
v=S.Matrix([-2-I,1-2*I,1-I])
A=S.Matrix([[2+I,-1+I],[-2+2*I,I],[-2+2*I,-2+I]])
r=v*v.H;r=r/S.trace(r)
s=A*A.H;s=s/S.trace(s)
P=S.Matrix([[1,0,0],[0,0,1],[0,1,0]])
def channel(r,s):
 out=S.zeros(3)
 for x in range(3):
  for y in range(3):
   for u in range(3):
    w=(u+y-x)%3
    out[(x-2*u)%3,(y-2*w)%3]+=s[x,y]*r[u,w]
 return S.simplify(out)
y=channel(r,s);e=channel(P*r*P,s)
def frac(v):return F(int(v.p),int(v.q))
def logbound(x,m=160):
 t=(x-1)/(x+1);a=sum((2*t**(2*k+1)/F(2*k+1) for k in range(m)),F(0))
 b=2*abs(t)**(2*m+1)/((2*m+1)*(1-t*t))
 return a-b,a+b
def entropy_bounds(M):
 p=S.Poly(M.charpoly().as_expr())
 iv=p.intervals(eps=S.Rational(1,10**11));lo=F(0);hi=F(0);xs=[]
 for (a,b),m in iv:
  l,u=frac(a),frac(b);assert l>0 and u<1
  lnlo=logbound(l)[0];lnhi=logbound(u)[1]
  lo+=m*l*(-lnhi);hi+=m*u*(-lnlo)
  xs.append([float(l),float(u),m])
 L,U=logbound(F(2));return lo/U,hi/L,xs
yl,yu,ye=entropy_bounds(y);el,eu,ee=entropy_bounds(e)
l,u=yl-eu,yu-el;assert l>F(6,100)
print(json.dumps(dict(programVector=[str(x) for x in v],inputFactor=[[str(x) for x in row] for row in A.tolist()],receiver=[[str(S.simplify(x)) for x in row] for row in y.tolist()],environment=[[str(S.simplify(x)) for x in row] for row in e.tolist()],receiverRoots=ye,environmentRoots=ee,coherentInformationLower=float(l),coherentInformationUpper=float(u),certifiedLowerRational="3/50 bits"),indent=2))
