"""Exact common visible-nonsplit and hidden line-pair Kähler chamber.
Integral topological anomaly, not local anomaly PDE or moduli fixing.
Also classify filtered nonsplit visible cubic up to GL3."""
import numpy as np,sympy as s,itertools as it
from pathlib import Path
p=Path(__file__).with_name('explore_pass12882a_balanced_tianyau_bundles.py')
exec(p.read_text().split('# search balanced triples')[0])
R=Hcls-sum(X['line_cls'][i] for i in [0,13,18])
A=X['K']@np.array([0,-1,2]);B=Y['K']@np.array([0,1,-2])
assert A@Q@Hcls==B@Q@Hcls==A@Q@R==B@Q@R==0
assert A@Q@A==B@Q@B==-6
assert np.array_equal(X['M']@A,A) and np.array_equal(Y['M']@B,B)
h=s.Matrix(Hcls.tolist());r=s.Matrix(R.tolist());a=s.Matrix(A.tolist());b=s.Matrix(B.tolist());q=s.diag(1,*[-1]*6);zero=s.zeros(7,1)
dot=lambda x,y:(x.T*q*y)[0]
def T(D1,D2,D3):
 (x,y),(z,w),(u,v)=D1,D2,D3
 return dot(x,z)*dot(v,h)+dot(x,u)*dot(w,h)+dot(z,u)*dot(y,h)+dot(x,h)*dot(w,v)+dot(z,h)*dot(y,v)+dot(u,h)*dot(y,w)
Ls=[(2*h+r,-h),(-h+r,h),(-h-2*r,zero)]
Lp=(a,b)
e=s.symbols('epsilon',real=True)
J=(h+s.Rational(5,6)*r,s.Rational(29,72)*h+(s.sqrt(2262)/144+e)*r)
assert s.simplify(T(Lp,J,J))==0
q0=6*e**2+s.sqrt(2262)*e/12
assert all(s.simplify(T(L,J,J)-v)==0 for L,v in zip(Ls,[-2*q0,q0,q0]))
# Check all invariant integral divisor pairings, divide by free degree3.
divs=[(s.Matrix(X['K'][:,i].tolist()),zero) for i in range(3)]+[(zero,s.Matrix(Y['K'][:,i].tolist())) for i in range(3)]
W=[s.simplify((12*(dot(x,h)+dot(y,h))+sum(T(l,l,(x,y)) for l in Ls)/2+T(Lp,Lp,(x,y)))/3) for x,y in divs]
assert W==[0]*6
# Uses prior torsion-free H4 quotient certificate; exact H4 equality
# not just rational Chern cancellation. Hidden Lp descends by cyclic
# linearization, choose any flat twist; pair inverse gives det trivial.
assert T(Lp,Lp,Lp)==0 and dot(a,h)+dot(b,h)==0
print('hidden classes',A.tolist(),B.tolist(),'norms -6, H and R orthogonal; exact hidden slope zero for entire visible path')
print('quotient Bianchi residual',W,'hidden line index0')
# Hidden spectrum: ambient H² dimension4, shifted H² dim4 for Lp,
# exact H1/H2 equal kernel/cokernel of same matrix, rank not computed.
# For 2Lp surface norm -24, h1=11; ambient H² dim121,
# shifted same. No chiral net index, not a claim of absence of matter.
for k in [1,2]:
 n=3*k*k-1
 assert n=={1:2,2:11}[k]
 print('hidden L^'+str(k),'cover H1=H2=kernel dimension of',n*n,'square multiplication map; rank unresolved')
# Stable visible V from prior Yoneda kernel and slope proof. Cohom
# filtration dim1<dim2<dim3, all classes in E12 have wedge³ zero;
# two in L1 wedge zero. Thus same-character symmetric Yukawa cubic
# necessarily z*(Axy+By²+Cxz+Dyz+Ez²). A nonzero by filtered cup:
# slots L1,L2,L3 factor to determinant using associated graded,
# no choice of lifts affects that mixed coefficient.
x,y,z,AA,BB,CC,DD,EE=s.symbols('x y z A B C D E',nonzero=True)
F=z*(AA*x*y+BB*y*y+CC*x*z+DD*y*z+EE*z*z)
# y'=y+C/A*z, x'=A*x+B*y'+(D-2BC/A)*z,
# remaining coefficient k=E-DC/A+B C²/A².
Yp=y+CC/AA*z;Xp=AA*x+BB*Yp+(DD-2*BB*CC/AA)*z
kap=EE-DD*CC/AA+BB*CC**2/AA**2
assert s.simplify(F-z*(Xp*Yp+kap*z*z))==0
k=s.symbols('k');f=z*(x*y+k*z*z)
H=s.hessian(f,(x,y,z));assert s.expand(H.det()-2*z*(x*y-3*k*z*z))==0
print('filtered cubic normal form z(xy+k z²); Hessian determinant',s.factor(H.det()))
print('two GL3 types: three lines k=0 or line plus smooth conic k!=0; k not computed, no Wilson-resolved physical masses')
print('PASS exact common hidden/visible chamber and filtered cubic normal form; no SM vacuum, HYM metric or local Bianchi solution')
