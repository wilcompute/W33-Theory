#!/usr/bin/env python3
"""Staggered canonical free spin two on an orthogonal spatial chart.
Supplied linear constraints, not intrinsic FCC/D4 Regge or nonlinear gravity.
Component h_ij and pi_ij offset (ei+ej)/2; gauge xi_i offset ei/2.
Fourier signs under 2pi reciprocal shifts act on tensor indices.
"""
import numpy as np
from itertools import product
I=np.eye(3);H=[]
for i in range(3):
 for j in range(i,3):
  h=np.outer(I[i],I[j]);H.append(h if i==j else (h+h.T)/np.sqrt(2))
H=np.array(H);trace=np.trace(H,axis1=1,axis2=2);T=np.eye(6)-np.outer(trace,trace)/2
def symbols(q):
 s=q@q
 G=np.array([[(h@q)[i]*2 for h in H] for i in range(3)])
 C=np.array([q@h@q-s*np.trace(h) for h in H])
 E=np.array([[np.sum(a*(s*h-np.outer(q,h@q)-np.outer(h@q,q)+np.outer(q,q)*np.trace(h)+I*(q@h@q-s*np.trace(h)))) for h in H] for a in H])
 return G,C,E
for th in product([0,.3,np.pi],repeat=3):
 q=2*np.sin(np.array(th)/2);s=q@q
 if not s:continue
 G,C,E=symbols(q)
 assert np.linalg.norm(G@E)<1e-10 and np.linalg.norm(G@C)<1e-10
 _,_,vh=np.linalg.svd(np.vstack([G,trace]));Q=vh[-2:].T
 assert np.allclose(Q.T@E@Q,s*np.eye(2)) and np.allclose(Q.T@T@Q,np.eye(2))
 assert np.allclose(C@T,q@G/2)
 assert np.linalg.matrix_rank(G)==3 and np.linalg.norm(C)>0
 # Staggered reciprocal periodicity: shift one reciprocal component by 2pi.
 for j in range(3):
  D=np.eye(3);D[j,j]=-1
  S=np.array([[np.sum(a*(D@h@D)) for h in H] for a in H])
  G1,C1,E1=symbols(D@q)
  assert np.allclose(G1,D@G@S) and np.allclose(C1,C@S) and np.allclose(E1,S@E@S)
print('PASS 26 nonzero modes: first-class constraints, preserved scalar constraint,')
print('two positive TT oscillators, consistent staggered reciprocal signs.')
# q vanishes iff all theta=0 modulo 2pi. Zero modes require separate treatment.
# Locality: q_i connects staggered positions by half-step centered differences;
# products q_i q_j connect appropriate tensor sublattices by finite shifts.
