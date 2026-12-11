#!/usr/bin/env python3
"""Oblique FCC canonical free gravity with finite staggered metric stencil.
Local on FCC primitive chart; linear first-class constraints; no full
octahedral symmetry or nonlinear constraint algebra claim.
"""
import numpy as np
from itertools import product
B=np.array([[0,1,1],[1,0,1],[1,1,0]],float)
g0=B.T@B
I=np.eye(3);H=[]
for i in range(3):
 for j in range(i,3):
  h=np.outer(I[i],I[j]);H.append(h if i==j else (h+h.T)/np.sqrt(2))
H=np.array(H)
def mat(op):return np.array([[np.sum(a*op(h)) for h in H] for a in H])
def symbols(theta):
 q=2*np.sin(theta/2)
 # Staggered off-diagonal metric coefficient shifts by half a difference.
 # g(theta)=C g0 C+S g0 S, C=diag cos(theta/2), S=diag sin(theta/2).
 g=g0*np.cos((theta[:,None]-theta[None,:])/2)
 det=np.linalg.det(g);A=det*np.linalg.inv(g) # polynomial adjugate
 v=A@q;s=q@v
 G=np.array([[(h@q)[i]*2 for h in H] for i in range(3)])
 C=np.array([v@h@v-s*np.sum(A*h) for h in H])
 T=mat(lambda p:g@p@g-.5*g*np.sum(g*p))
 E=mat(lambda h:s*A@h@A-np.outer(v,A@h@v)-np.outer(A@h@v,v)+np.outer(v,v)*np.sum(A*h)+A*(v@h@v-s*np.sum(A*h)))/np.linalg.det(g0)**3
 return q,g,det,G,C,T,E
def verify(theta):
 q,g,d,G,C,T,E=symbols(theta);s=q@np.linalg.solve(g,q)
 assert np.linalg.eigvalsh(g)[0]>=1-1e-12
 assert np.linalg.norm(G@C)<1e-8 and np.linalg.norm(G@E)<1e-8
 assert np.allclose(C@T,d*d*q@G/2)
 assert np.linalg.matrix_rank(G)==3 and np.linalg.norm(C)>0
 # Canonical change h'=g^-1/2 h g^-1/2, pi'=g^1/2 pi g^1/2.
 a,u=np.linalg.eigh(g);J=(u*np.sqrt(a))@u.T
 K=mat(lambda h:J@h@J)
 qp=np.linalg.solve(J,q)
 Gp=np.array([[(h@qp)[i]*2 for h in H] for i in range(3)])
 tr=np.trace(H,axis1=1,axis2=2)
 _,_,vh=np.linalg.svd(np.vstack([Gp,tr]));Q=vh[-2:].T
 Ki=np.linalg.inv(K)
 assert np.allclose(Q.T@Ki@T@Ki@Q,np.eye(2))
 freq2=d**3*s/np.linalg.det(g0)**3
 assert np.allclose(Q.T@K@E@K@Q,freq2*np.eye(2))
 assert freq2>0
 for j in range(3):
  shift=np.eye(3)[j]*2*np.pi;D=np.eye(3);D[j,j]=-1
  S=mat(lambda h:D@h@D)
  q1,g1,d1,G1,C1,T1,E1=symbols(theta+shift)
  assert np.allclose(g1,D@g@D) and np.allclose(G1,D@G@S)
  assert np.allclose(C1,C@S) and np.allclose(T1,S@T@S) and np.allclose(E1,S@E@S)
 return freq2
for theta in product([0,.4,1.7,np.pi],repeat=3):
 if any(theta):verify(np.array(theta))
print('63 nonzero momenta: positive metric, first class, 2 TT modes, reciprocal covariance')
# Physical continuum momentum theta=B^T k. det g(0)=4.
for k in [np.array([1,0,0]),np.array([1,1,0])/np.sqrt(2),np.ones(3)/np.sqrt(3)]:
 eps=.0001;w=verify(B.T@k*eps)
 assert abs(w/eps**2-1)<1e-6
 print('direction',k,'omega2 at k=.5',verify(B.T@k*.5))
# Locality: each g_ij and q_i is a finite Laurent polynomial of half-angle
# variables. A is the adjugate (degree 2 in g), not a rational stencil.
# T degree 2, E degree 3 in A, 2 in q. All component parity matches.
# Nonzero q implies positive omega2 by g>=I, no doublers.
print('PASS FCC chart: local, doubler-free, positive reduced linear gravity; point-group anisotropy remains')
