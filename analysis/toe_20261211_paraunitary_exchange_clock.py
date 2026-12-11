"""Outside idea 2: exact finite-range paraunitary walk by spectral factorization.
Two-band gapless walk, sixth-order quasienergy match, strict radius3.
Numerical factor coefficients; exact existence follows Fejer-Riesz.
"""
import numpy as np,sympy as s
from numpy.polynomial import Polynomial as Poly
from scipy.optimize import brentq
x=s.symbols('x');c=s.Rational(1,2)
# cos(2c asin sqrt(x))=sqrt(1-x) for c=1/2.
p=1-x/2-x*x/8-x**3/16
assert s.series(s.sqrt(1-x)-p,x,0,4).removeO()==0
assert p.subs(x,1)==s.Rational(5,16)
# theta'= -p'(x) sqrt(x(1-x))/sqrt(1-p²).
# Exact positivity proves |theta'|<=1/2 globally, not merely a grid scan.
assert s.expand(1-p*p-4*x*(1-x)*s.diff(p,x)**2-7*x**4*(5*x*x+8*x+20)/256)==0
print('exact global quasienergy group speed cap 1/2')
# Laurent p(z) with x=(2-z-z^-1)/4
z=s.symbols('z');pl=s.expand(p.subs(x,(2-z-1/z)/4))
F=s.expand(z**6*(1-pl**2));assert s.Poly(F,z).degree()==12
Q=s.div(F,(z-1)**2,z);assert Q[1]==0
# Fejer-Riesz: 1-p²>=0 on circle; single double root at z=1.
# Remaining roots reciprocal conjugate pairs. Pick five inside.
roots=np.roots(np.array(s.Poly(Q[0],z).all_coeffs(),float))
inside=roots[abs(roots)<1];assert len(inside)==5
q=np.poly(np.r_[1,inside])
scale=np.sqrt((1-float(p.subs(x,1))**2)/abs(np.polyval(q,-1))**2);q=q*scale
coef=np.array([complex(pl.coeff(z,i)) for i in range(-3,4)])
def U(k):
 zz=np.exp(1j*k);pp=np.sum(coef*zz**np.arange(-3,4));qq=np.polyval(q,zz)*zz**-3
 return np.array([[pp,qq],[-qq.conjugate(),pp.conjugate()]])
ks=np.linspace(-np.pi,np.pi,4096,endpoint=False);u=np.array([U(k) for k in ks])
err=max(np.linalg.norm(a.conj().T@a-np.eye(2)) for a in u);assert err<1e-10
a=np.fft.fft(u,axis=0)/len(ks);a=np.fft.fftshift(a,axes=0)
mid=len(a)//2;assert np.linalg.norm(np.r_[a[:mid-3],a[mid+4:]])<1e-11
# Quasienergy arccos(p); p agrees cos(k/2) to k^8, theta=k/2+O(k^7).
k=s.symbols('k',real=True)
print('trace error',s.series(p.subs(x,s.sin(k/2)**2)-s.cos(k/2),k,0,10))
print('factor residual',err,'strict radius3, determinant winding zero')
# Direct wavepacket: exact support within 3n; compare group velocity.
for steps in [1,4,12]:
 f=np.array([np.linalg.matrix_power(v,steps)[:,0] for v in u])
 v=np.fft.fftshift(np.fft.fft(f,axis=0)/len(f),axes=0);prob=np.sum(abs(v)**2,axis=1)
 assert abs(prob.sum()-1)<1e-10 and prob[:mid-3*steps].sum()+prob[mid+3*steps+1:].sum()<1e-20
 print('steps',steps,'RMS displacement',np.sqrt(prob@np.arange(-mid,mid)**2),'outside strict cone',prob[:mid-3*steps].sum()+prob[mid+3*steps+1:].sum())
k=np.linspace(1e-4,np.pi,10000);x=np.sin(k/2)**2;pv=1-x/2-x*x/8-x**3/16
v=(.5+x/4+3*x*x/16)*np.sin(k)/2/np.sqrt(1-pv*pv)
print('sampled max group velocity',max(v),'continuum .5, strict cone radius3 per step')
assert max(v)<.50001
print('PASS exact group speed cap 1/2; strict discrete-time cone and high-order gapless dispersion; no universal matching of strict and continuum speed')
