#!/usr/bin/env python3
"""Sixth-order isotropy improvement for oblique FCC canonical gravity.
Exact Taylor cancellation and uniform positive metric bound. Same finite
staggered first-class operator architecture as previous chart.
"""
import numpy as np
import sympy as s
from itertools import product
from toe_20261211_fcc_oblique_canonical_gravity import B,g0,H,I,mat,symbols as original
t=s.symbols('t')
q0=2*s.sin(t/2)
q=q0*(1+s.sin(t/2)**2/6+3*s.sin(t/2)**4/40)
f=s.cos(t/2)*(1+s.sin(t/2)**2/2+3*s.sin(t/2)**4/8)
assert s.series(q-t,t,0,7).removeO()==0
assert s.series(f-1,t,0,6).removeO()==0
print('improved derivative and metric series',s.series(q,t,0,9),s.series(f,t,0,8))
def improved(theta):
 a=np.sin(theta/2);q=2*a*(1+a*a/6+3*a**4/40)
 d=(theta[:,None]-theta[None,:])/2
 a=np.sin(d);g=g0*np.cos(d)*(1+a*a/2+3*a**4/8)
 # |f-cos| <= (7/8)|cos|sin² <= 7/(12sqrt3).
 # Each row has two offdiagonals, so ||g-g_base|| <= 7/(6sqrt3).
 lower=1-7/(6*np.sqrt(3))
 assert np.linalg.eigvalsh(g)[0]>=lower-1e-12
 det=np.linalg.det(g);A=det*np.linalg.inv(g);v=A@q;ss=q@v
 G=np.array([[(h@q)[i]*2 for h in H] for i in range(3)])
 C=np.array([v@h@v-ss*np.sum(A*h) for h in H])
 T=mat(lambda p:g@p@g-.5*g*np.sum(g*p))
 E=mat(lambda h:ss*A@h@A-np.outer(v,A@h@v)-np.outer(A@h@v,v)+np.outer(v,v)*np.sum(A*h)+A*(v@h@v-ss*np.sum(A*h)))/64
 assert np.linalg.norm(G@C)<1e-8 and np.linalg.norm(G@E)<1e-8
 assert np.allclose(C@T,det*det*q@G/2)
 a,u=np.linalg.eigh(g);J=(u*np.sqrt(a))@u.T;K=mat(lambda h:J@h@J);Ki=np.linalg.inv(K)
 qp=np.linalg.solve(J,q);tr=np.trace(H,axis1=1,axis2=2)
 Gp=np.array([[(h@qp)[i]*2 for h in H] for i in range(3)])
 _,_,vh=np.linalg.svd(np.vstack([Gp,tr]));Q=vh[-2:].T
 freq=det**3*(q@np.linalg.solve(g,q))/64
 assert freq>0 and np.allclose(Q.T@Ki@T@Ki@Q,np.eye(2)) and np.allclose(Q.T@K@E@K@Q,freq*np.eye(2))
 return freq
for theta in product([0,.3,1.3,np.pi],repeat=3):
 if any(theta):improved(np.array(theta))
# Taylor: q=theta+O(theta^7), g=g0+O(theta^6), det(g)^3/64=1+O(theta^6)
# so physical omega^2=|k|²+O(|k|^8), exact cancellation of degree4 and6.
for m in [.2,.5,1.]:
 vals=[]
 for k in [np.array([1,0,0]),np.array([1,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)]:
  theta=B.T@k*m;q,g,d,*_=original(theta)
  f0=d**3*q@np.linalg.solve(g,q)/64
  f1=improved(theta)
  vals.append((f0,f1))
 print('radius',m,'original/improved squared dispersions',vals)
 if m<=.5:assert max(abs(y-m*m) for x,y in vals)<max(abs(x-m*m) for x,y in vals)
print('PASS local improved positive FCC TT omega²=k²+O(k^8); not exact finite-k point symmetry')
