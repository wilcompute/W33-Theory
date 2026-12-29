"""A strict infinite-precision certificate of PPT entanglement at zero mana.
Quadratic irrational interval bounds are rational; floating SVD is a control.
"""
from fractions import Fraction as F
import numpy as np,json
import sympy as S
from magic_pair import group,wigner,pair,pt
# exact positive definite: leading principal minors of the INTEGER Hermitian matrix
a,b,c=53,24,23
u,v,w=22,20,complex(4,13)
minors=[a,a*b-u*u,a*b*c-a*(4*4+13*13)-b*v*v-c*u*u+2*u*v*4]
assert minors==[53,788,2239] and all(x>0 for x in minors)
# Wigner rows are (61,49+13sqrt3,49−13sqrt3)/300;
# (64,4,4)/300 ; (67,1,1)/300.
sqrt_lo=F(1732,1000);sqrt_hi=F(1733,1000)
assert sqrt_lo**2<3<sqrt_hi**2
wmin=F(1,300);assert F(49,300)-F(13,300)*sqrt_hi>wmin
# |four Weyl coefficients|² from exact cyclotomic Fourier calculation.
lo=[F(871,10000),F(457,2000),F(461,10000)-F(13,5000)*sqrt_hi,F(461,10000)+F(13,5000)*sqrt_lo]
mags=[F(295,1000),F(478,1000),F(203,1000),F(224,1000)]
assert all(y*y<x for x,y in zip(lo,mags))
norm_lb=(1+2*sum(mags))/3
assert norm_lb==F(17,15)>1
# Independently derive exact Wigner and Weyl expressions from integer density.
z=(-1+S.I*S.sqrt(3))/2; A=S.Matrix([[53,22,20],[22,24,4+13*S.I],[20,4-13*S.I,23]])
assert A.det()==2239
target=[[61,49+13*S.sqrt(3),49-13*S.sqrt(3)],[64,4,4],[67,1,1]]
for x in range(3):
 for b0 in range(3):
  V=S.simplify(S.expand_complex(sum(z**(b0*d)*A[(x+2*d)%3,(x-2*d)%3] for d in range(3))))
  assert S.simplify(V-target[x][b0])==0
target2=[S.Rational(871,10000),S.Rational(457,2000),S.Rational(461,10000)-13*S.sqrt(3)/5000,S.Rational(461,10000)+13*S.sqrt(3)/5000]
for (a0,b0),tar in zip([(0,1),(1,0),(1,1),(1,2)],target2):
 u0=S.expand_complex(sum(A[x,(x+a0)%3]*z**(b0*x) for x in range(3))/100)
 assert S.simplify(u0*S.conjugate(u0)-tar)==0
r=np.array([[a,u,v],[u,b,w],[v,w.conjugate(),c]],complex)/100
g,ad,su,ha,ch=group([3]);W=wigner(r,ad,su,ha,ch);R=pair(r,ad,su)
Ra=R.reshape(3,3,3,3).transpose(0,2,1,3).reshape(9,9)
rn=np.linalg.svd(Ra,compute_uv=False).sum()
assert rn>float(norm_lb) and np.linalg.eigvalsh(pt(R,3)).min()>0
assert abs(np.abs(W).sum()-1)<1e-12
print(json.dumps(dict(integerDensityReal=(r.real*100).round().astype(int).tolist(),integerDensityImag=(r.imag*100).round().astype(int).tolist(),denominator=100,leadingPrincipalMinors=minors,minWignerExact=str(wmin),realignmentLowerBound=str(norm_lb),realignmentNorm=float(rn),rhoMin=float(np.linalg.eigvalsh(r).min()),PTMin=float(np.linalg.eigvalsh(pt(R,3)).min()),Wigner=W.tolist(),mana=float(np.log(np.abs(W).sum()))),indent=2))
