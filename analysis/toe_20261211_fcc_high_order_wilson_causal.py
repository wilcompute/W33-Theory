#!/usr/bin/env python3
"""High-order FCC Wilson-Dirac control with exact free group-speed cap.
Single 4-component massless Dirac point, no chiral gauge theory claim.
Standard quadratic Wilson mass spoils high-order subluminal dispersion.
Gauge-covariant static-link extension; interacting operator norm bound
does NOT follow from commuting free Clifford symbols.
"""
import numpy as np,itertools as it
import sympy as s
from scipy.sparse import coo_matrix,eye,kron
t=s.symbols('t',real=True);u=s.sin(t)
d=u*(1+u*u/6+3*u**4/40);w=s.Rational(2,3)-s.cos(t)+s.cos(t)**3/3
assert s.simplify(s.diff(w,t)-u**3)==0
assert s.series(d,t,0,9).removeO()==t-s.Rational(5,112)*t**7
assert s.series(w,t,0,6).removeO()==t**4/4
# derivative deficit exactly as earlier improved half-angle derivative.
x=s.symbols('x')
assert s.expand(1-(1-x)*(1+x/2+3*x*x/8)**2)==5*x**3/8+15*x**4/64+9*x**5/64
R=np.array([np.eye(3)[i]+e*np.eye(3)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]],int)
assert np.allclose(R.T@R,4*np.eye(3))
lam=.75;assert lam**2<=5/8
def sym(k):
 t=R@k;u=np.sin(t);c=np.cos(t);d=u*(1+u*u/6+3*u**4/40)
 p=R.T@d/4;w=lam*np.sum(2/3-c+c**3/3)/(2*np.sqrt(6))
 dp=R.T@np.diag(c*(1+u*u/2+3*u**4/8))@R/4
 dw=lam*u**3@R/(2*np.sqrt(6));E=np.sqrt(p@p+w*w)
 return p,w,E,dp,dw
# P=R^T/2 has operator norm1; p=P(d_r/2).
# directional derivative of W squared <= lambda²/4 sum sin^6(t)(n.r)^2.
# Sum with projected derivative norm <=1 by exact polynomial deficit.
X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);I2=np.eye(2)
G=[np.kron(X,a) for a in [X,Y,Z]];beta=np.kron(Z,I2)
for a,b in it.product(G+[beta],repeat=2):assert np.allclose(a@b+b@a,2*np.eye(4) if a is b else 0)
maxv=0
for th in it.product(np.linspace(-np.pi,np.pi,31,endpoint=False),repeat=3):
 k=np.linalg.solve(B.T,th);p,w,E,dp,dw=sym(k)
 if E<1e-12:continue
 speed=np.linalg.norm((p@dp+w*dw)/E);maxv=max(maxv,speed)
 assert np.linalg.norm(np.vstack([dp,dw]),2)<=1+1e-12
assert sym(np.zeros(3))[2]<1e-12
# Wilson w>=0, equality iff cos t=1; roots generate FCC, so sole zero Gamma.
for th in it.product([0,np.pi],repeat=3):
 p,w,E,*_=sym(np.linalg.solve(B.T,th))
 if any(th):assert w>0 and E>0
 print('TRIM',th,'mass',w,'energy',E)
for k in [np.array([.2,.3,.5]),np.array([1.,2.,3.])]:
 p,w,E,*_=sym(k);H=sum(a*b for a,b in zip(G,p))+beta*w
 assert np.allclose(np.linalg.eigvalsh(H),[-E,-E,E,E])
 for perm in it.permutations(range(3)):
  for signs in it.product([-1,1],repeat=3):
   pp,ww,EE,*_=sym(k[list(perm)]*signs)
   assert np.allclose(pp,p[list(perm)]*signs) and np.isclose(ww,w)
print('free max sampled group speed',maxv)
# Standard Wilson mass quadratic causes E(k)=|k|+positive O(k^3)
# with the improved derivative, whereas new mass O(k^4) preserves O(k^8)
# squared continuum accuracy and the exact speed cap.
for m in [.05,.1,.2]:
 k=np.array([m,0,0]);p,w,E,dp,dw=sym(k)
 W=.3*np.sum(1-np.cos(R@k));dW=.3*np.sin(R@k)@R
 v=np.linalg.norm((p@dp+W*dW)/np.sqrt(p@p+W*W))
 assert v>1
 print('axis',m,'improved Wilson E²',E*E,'ordinary Wilson group speed',v)
# Gauge covariant 3^3 FCC primitive cells, 6 independent oriented root links.
L=3;pts=list(it.product(range(L),repeat=3));lookup={v:i for i,v in enumerate(pts)};N=len(pts)
rng=np.random.default_rng(20261211);shifts=[]
for r in R:
 a=np.rint(np.linalg.solve(B,r)).astype(int);j=[lookup[tuple((np.array(v)+a)%L)] for v in pts]
 phase=np.exp(2j*np.pi*rng.integers(0,12,size=N)/12)
 U=coo_matrix((phase,(j,np.arange(N))),shape=(N,N)).tocsr();shifts.append(U)
def Hcov(Us):
 P=[0,0,0];W=0
 for r,U in zip(R,Us):
  C=(U+U.conj().T)/2
  S=sum(c*(U**j-(U.conj().T)**j)/(2j) for c,j in []) if False else sum(float(c)*(U**j-(U.conj().T)**j)/(2j*1j/j) for c,j in [])
  # use integer powers by repeated sparse multiplication; avoid shadowing imaginary literal.
  D=sum(float(c)*(U**j-(U.conj().T)**j)/(2j) for c,j in zip([s.Rational(75,64),-s.Rational(25,384),s.Rational(3,640)],[1,3,5]))
  # above coefficients are half f, correct d(t).
  for i in range(3):P[i]=P[i]+r[i]*D/4
  W=W+lam*(2*eye(N)/3-C+C**3/3)/(2*np.sqrt(6))
 return sum(kron(G[i],P[i]) for i in range(3))+kron(beta,W)
H=Hcov(shifts).tocsr();assert np.linalg.norm((H-H.conj().T).data)<1e-10
phase=np.exp(2j*np.pi*rng.integers(0,12,N)/12);V=coo_matrix((phase,(np.arange(N),np.arange(N))),shape=(N,N)).tocsr()
H1=Hcov([V@U@V.conj().T for U in shifts]).tocsr();V4=kron(np.eye(4),V).tocsr()
assert np.linalg.norm((H1-V4@H@V4.conj().T).data)<1e-10
print('static Z12 FCC gauge covariance 108x108, spectral extrema',np.linalg.eigvalsh(H.toarray())[[0,-1]])
print('PASS free high-order Wilson-Dirac speed cap and gauge covariance; no interacting Dirac cap or anomaly conclusion')
