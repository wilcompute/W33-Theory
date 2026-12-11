#!/usr/bin/env python3
"""Velocity-locking RG benchmark and interacting tagged-particle control.
Published continuum beta functions: Anber & Donoghue PRD 83,105027 (2011),
arXiv:1102.0789 eqs 18,41. NOT matched to exceptional UV lattice.
Fixed-coupling mixed-sector Jacobian at common c=1; full running Yukawa
numerical integration. Tagged-particle bound is not a signal cone theorem.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix,eye,kron,diags
from scipy.sparse.linalg import expm_multiply
from math import log,pi
def rhs(l,z):
 f,b,g=z
 return [-g*g*(f-b)/(6*pi*pi*b*(f+b)**2),-g*g*(b*b-f*f)/(8*pi*pi*b*f**3),-g**3*(3*b*f*f+2*b*b*f+b**3+4*f**3)/(8*pi*pi*b*f**3*(f+b)**2)]
times=[0,10,19*log(10),100,1000,10000,1e6]
for g0 in [.5,1.]:
 s=solve_ivp(rhs,[0,times[-1]],[.8,1.2,g0],t_eval=times,rtol=1e-10,atol=1e-12)
 assert s.success
 gaps=s.y[1]-s.y[0]
 assert all(gaps>0) and all(np.diff(gaps)<0)
 print('Yukawa g0',g0,'ell,cf,cb,g,relative mismatch',list(zip(times,*s.y,gaps/.4)))
 if g0==.5:assert abs(gaps[2]/.4-.7068837455)<1e-8
 else:assert abs(gaps[2]/.4-.4429622354)<1e-8
# At c=1, linearized delta beta=7g² delta/(24 pi²),
# beta_g=5g³/(16 pi²): delta(l)/delta(0)=(1+5g0² l/(8pi²))^(-7/15).
from fractions import Fraction as F
assert F(7,24)/F(5,8)==F(7,15)
# Mixed (fermion, scalar, photon) linearization at c=1:
# weighted Laplacian with stationary weights (6,1,12).
P=np.diag([6.,1.,12.])
for g,e in [(1,1),(1,.1),(1,.01),(.1,1)]:
 a=g*g/24;b=e*e/6
 L=np.array([[a+2*b,-a,-2*b],[-6*a,6*a,0],[-b,0,b]])
 assert np.allclose(P@L,L.T@P) and np.allclose(L@np.ones(3),0)
 vals=np.linalg.eigvalsh(np.sqrt(P)@L@np.linalg.inv(np.sqrt(P)))/pi**2
 assert abs(vals[0])<1e-12 and vals[1]>0
 assert np.isclose(vals[1]*vals[2],19*g*g*e*e/(144*pi**4))
 print('mixed fixed-coupling',g,e,'rates',vals,'weighted invariant (6cf+cb+12cg)/19')
# Extra: interacting two labeled particles, axial quotient of the FCC
# positive incidence stencil. Parallel bonds combine to weights 64/75 and
# 11/300 for directed pairs of lengths 1 and 2, respectively.
# H_A tensor I + I tensor H_B + arbitrary real diagonal collision potential.
# Exponential conjugation in x_A commutes with H_B and collision potential:
# tagged particle tail bounded by its own c_A times the free v_lambda.
# On a finite periodic ring test dynamics, not direct infinite-lattice bound.
N=48;d=3*N;w=[64/75,11/300];assert np.isclose(w[0]+4*w[1],1)
r=[];c=[];v=[]
for x in range(N):
 for j,ww in enumerate(w,1):
  for y,sgn in [(x,-1),((x+j)%N,1)]:
   i=3*x+j;k=3*y
   r.extend([i,k]);c.extend([k,i]);v.extend([sgn*np.sqrt(ww)]*2)
H=coo_matrix((v,(r,c)),shape=(d,d)).tocsr()
xy=np.arange(d)//3;collision=(xy[:,None]==xy[None,:]).ravel().astype(float)
H0=kron(.7*H,eye(d))+kron(eye(d),1.3*H)
psi=np.zeros(d*d,complex);psi[0]=1
rad=np.minimum(xy,N-xy);t=8
for U in [0,2,8]:
 p=expm_multiply(-1j*t*(H0+U*diags(collision)),psi);P2=abs(p.reshape(d,d))**2
 assert abs(P2.sum()-1)<1e-10
 print('collision U',U,'prob same cell',P2.ravel()@collision,'tagged radial rms',np.sqrt(P2.sum(1)@rad**2),np.sqrt(P2.sum(0)@rad**2))
print('PASS: actual collision dynamics, distinct bare tagged bounds; no universal interacting signal speed proved')
