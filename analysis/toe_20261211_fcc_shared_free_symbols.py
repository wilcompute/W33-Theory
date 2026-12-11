#!/usr/bin/env python3
"""Shared local free FCC scalar, Maxwell, TT and incidence walk symbol.
Common K is chosen, not dynamically derived. Walk is not a chiral Dirac
fermion: 65 flat bands. No interacting Lorentz symmetry claim.
"""
import numpy as np,itertools as it
from toe_20261211_fcc_gravity_high_order import improved,B,g0
def symbols(theta):
 a=np.sin(theta/2);q=2*a*(1+a*a/6+3*a**4/40)
 L=[]
 for i,j in it.combinations(range(3),2):
  t=(theta[i]-theta[j])/2;u=np.sin(t);f=np.cos(t)*(1+u*u/2+3*u**4/8)
  v=np.zeros(3);v[i]=1;v[j]=f;L.append(v)
  for z in [np.sqrt(5/8)*u**3,np.sqrt(15)/8*u**4,3/8*u**5]:
   v=np.zeros(3);v[j]=z;L.append(v)
 L=np.array(L);g=L.T@L;det=np.linalg.det(g);A=det*np.linalg.inv(g);v=A@q;ss=q@v
 # Cauchy-Binet: q^T adj(g) q = sum (q . cross(L_i,L_j))².
 D=det/8*np.array([q@np.cross(x,y) for x,y in it.combinations(L,2)])
 K=det**2*ss/64
 # Local Maxwell kinetic g and potential polynomial E. Both transverse
 # modes have K after canonical rescaling; longitudinal constraint q.E=0.
 E=det*(ss*A-np.outer(v,v))/64
 return q,L,g,D,K,E
for th in it.product([0,.2,1.4,np.pi],repeat=3):
 if not any(th):continue
 th=np.array(th);q,L,g,D,K,E=symbols(th)
 assert np.linalg.eigvalsh(g)[0]>0 and np.allclose(D@D,K)
 assert np.allclose(K,improved(th))
 assert np.linalg.norm(E@q)<1e-8
 a,u=np.linalg.eigh(g);J=(u*np.sqrt(a))@u.T
 assert np.allclose(np.linalg.eigvalsh(J@E@J),[0,K,K])
 # Reciprocal shift signs for L rows and minors: D components may change
 # sign, but each has fixed staggered parity (verified below).
 for j in range(3):
  q1,L1,g1,D1,K1,E1=symbols(th+2*np.pi*np.eye(3)[j])
  assert np.allclose(K1,K)
  # For pair (i,j), row characters [i,i,j,i].
  labs=[v for i,j in it.combinations(range(3),2) for v in [i,i,j,i]]
  expected=np.array([(-1)**(1+(labs[a]==j)+(labs[b]==j)) for a,b in it.combinations(range(12),2)])
  assert np.allclose(D1,D*expected)
 # D incidence Hamiltonian has +/- sqrt(K), 65 flat internal modes.
 H=np.zeros((67,67));H[0,1:]=D;H[1:,0]=D
 assert np.allclose(np.linalg.eigvalsh(H),[-np.sqrt(K)]+[0]*65+[np.sqrt(K)])
print('63 momenta: scalar K, 2 Maxwell, 2 TT and 2 dispersive incidence bands exactly match')
# Speed diagnostic: sample physical wavevector group gradient from reciprocal
# coordinates. Finite differences, not a certified global extremum.
def w(th):
 a=np.sin(th/2);q=2*a*(1+a*a/6+3*a**4/40)
 t=(th[:,None]-th[None,:])/2;u=np.sin(t)
 g=g0*np.cos(t)*(1+u*u/2+3*u**4/8);d=np.linalg.det(g)
 return np.sqrt(max(d**3*(q@np.linalg.solve(g,q))/64,0))
maxv=(0,None)
for th in it.product(np.linspace(-np.pi,np.pi,17,endpoint=False),repeat=3):
 th=np.array(th);eps=1e-5
 grad=np.array([(w(th+eps*u)-w(th-eps*u))/(2*eps) for u in np.eye(3)])
 v=np.linalg.norm(B@grad)
 if v>maxv[0]:maxv=(v,th)
print('sampled group-speed maximum',maxv,'continuum normalized c=1')
assert maxv[0]>1
print('PASS shared local free cone dispersion; high-k speed not bounded by 1')
