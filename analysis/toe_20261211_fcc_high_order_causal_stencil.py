#!/usr/bin/env python3
"""Exact FCC point-group scalar/incidence stencil with sixth-order dispersion
improvement AND global speed bound. Not yet a matched rank-two graviton or
Maxwell construction. Free single-particle direction bound only.
"""
import numpy as np,itertools as it
import sympy as s
t=s.symbols('t');u=s.sin(t/2)
f=2*u*(1+u*u/6+3*u**4/40)
df=s.cos(t/2)*(1+u*u/2+3*u**4/8)
assert s.trigsimp(s.diff(f,t)-df)==0
x=s.symbols('x')
assert s.expand(1-(1-x)*(1+x/2+3*x*x/8)**2)==5*x**3/8+15*x**4/64+9*x**5/64
assert s.series(f-t,t,0,7).removeO()==0
print('derivative f prime bounded by 1 from exact polynomial identity')
I=np.eye(3,dtype=int);R=np.array([I[i]+e*I[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
assert np.array_equal(R.T@R,4*I)
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
A=np.rint(np.linalg.solve(B,R.T)).astype(int).T;assert np.array_equal(A@B.T,R)
# A spans Z3: three directions are primitive basis.
assert {tuple(v) for v in I}.issubset({tuple(v) for v in A}|{tuple(-v) for v in A})
def d(p):
 u=np.sin(p/2);return u*(1+u*u/6+3*u**4/40)
def dd(p):
 u=np.sin(p/2);return .5*np.cos(p/2)*(1+u*u/2+3*u**4/8)
def K(k):return float(d(R@k)@d(R@k))
# D=f/2. ||dD/dk along n||² <= sum(n.r)^2/4=1.
# Thus |grad ||D|||<=1 everywhere away from Gamma. Also H=[0,D^T;D,0]
# directional derivative operator norm <=1. For complex shift,
# Im H(k+i eta n)=eta n.grad H(k)+O(eta³) uniformly (finite Laurent
# polynomials); gives limiting directional exponential speed <=1.
# Physical staggered basis puts channel r at r/2; half-angle phases
# transform with the correct reciprocal sign.
m=0
for th in it.product(np.linspace(-np.pi,np.pi,31,endpoint=False),repeat=3):
 k=np.linalg.solve(B.T,th);p=R@k;D=d(p);w=np.linalg.norm(D)
 if w<1e-12:continue
 speed=np.linalg.norm((D*dd(p))@R)/w;m=max(m,speed)
 assert speed<=1+1e-12
print('sampled max group speed',m)
for a in [.2,.5,1]:
 vals=[K(a*n) for n in [np.array([1,0,0]),np.array([1,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)]]
 print('radius',a,'omega² axis face body',vals)
 assert max(abs(v-a*a) for v in vals)<a**8*.05
# Point group acts by signed permutation of the six opposite root pairs,
# so K is exactly invariant. q_r zeros jointly only Gamma. Free walk
# seven internal channels, two bands +/-sqrt(K), five flat bands.
for th in [[.3,.5,.7],[1,2,3]]:
 k=np.linalg.solve(B.T,th);D=d(R@k);H=np.zeros((7,7));H[0,1:]=D;H[1:,0]=D
 assert np.allclose(np.linalg.eigvalsh(H),[-np.linalg.norm(D)]+[0]*5+[np.linalg.norm(D)])
 for P in it.permutations(range(3)):
  for signs in it.product([-1,1],repeat=3):assert np.isclose(K(k),K(k[list(P)]*signs))
# Uniform complex-direction sampled slopes demonstrate convergence to bound.
for eta in [.1,.05,.01]:
 vals=[]
 for th in it.product(np.linspace(-np.pi,np.pi,9,endpoint=False),repeat=3):
  k=np.linalg.solve(B.T,th)
  for n in [I[0],np.array([1,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)]:
   vals.append(np.linalg.norm(d(R@(k+1j*eta*n)).imag)/eta)
 print('eta',eta,'sampled exponential-bound slope',max(vals))
print('PASS exact global free speed cap, O(k^8), point-group invariant FCC scalar/walk')
