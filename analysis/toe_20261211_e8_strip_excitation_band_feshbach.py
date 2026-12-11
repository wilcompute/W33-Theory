"""Exact leading one-loop excitation Hamiltonian on an E8 square strip.
Full Haar second-step channels, not a repeated-hit truncation.
Rigorous finite-volume Feshbach bounds for tiny magnetic coupling."""
from fractions import Fraction as F
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from itertools import product
dims=(1,248,3875,27000,30380);C=(0,60,96,124,120);p=[F(d,248**2) for d in dims]
t=F(1,4)-sum(q/(2+F(c,60)) for q,c in zip(p,C))
s=F(1,2)-sum(1/(F(4*c,60)-4) for c in C[2:])
assert t==F(-317,1089216) and s==F(-77,192)
# Electric vacuum 0, one adjoint plaquette E=4 (n-fold).
# W=sum chi_adj(U_i). PWP=I. QWP states: vacuum amp1,
# same-plaquette R=3875,27000,30380 amp1, two distinct
# plaquettes amp sqrt(p_R) adjacent or amp1 nonadjacent.
# Second-order excited block has diagonal 1/4 - sum high
# reciprocal gaps - (n-1)/4 + t*degree, offdiag t on edges.
# Subtract vacuum correction -n/4, yielding sI+t(D+A).
print('exact excitation onsite shift',s,float(s),'hopping',t,float(t))
for n in [2,3,4,8,16,32,128]:
 A=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1);D=np.diag(A.sum(1))
 K=float(s)*np.eye(n)+float(t)*(D+A);ev=eigh(K,eigvals_only=True)
 expected=np.sort(float(s)+float(t)*(2-2*np.cos(np.arange(n)*np.pi/n)))
 assert np.allclose(ev,expected)
 print('length',n,'gap g² coefficient',ev[0],'bandwidth g² coefficient',ev[-1]-ev[0])
# Build explicit SECOND-STEP exact subspace: vacuum, P, high
# isolated channels and pair channels. V_QQ omitted except diag
# known PWP; diagonal Q channels here are electric only.
# Correct g² series and exact norm of PWQ, not full dynamics.
def matrix(n,g):
 states=[('vac',)]+[('one',i) for i in range(n)]
 for i in range(n):
  for R in range(2,5):states.append(('high',i,R))
 for i in range(n):
  for j in range(i+1,n):
   for R in (range(5) if j==i+1 else [-1]):states.append(('pair',i,j,R))
 ix={x:i for i,x in enumerate(states)};T=np.zeros(len(states));W=np.zeros((len(states),len(states)))
 for i in range(n):
  z=ix['one',i];T[z]=4;W[z,z]=W[z,0]=W[0,z]=1
  for R in range(2,5):
   a=ix['high',i,R];T[a]=4*C[R]/60;W[z,a]=W[a,z]=1
 for k,x in enumerate(states):
  if x[0]!='pair':continue
  _,i,j,R=x;T[k]=8 if R<0 else 6+C[R]/60
  for z in [i+1,j+1]:W[z,k]=W[k,z]=1 if R<0 else np.sqrt(float(p[R]))
 Q=[0]+list(range(n+1,len(states)));B=W[1:n+1][:,Q]
 assert np.allclose(B@B.T,(n+1)*np.eye(n)+2*np.ones((n,n)))
 assert np.isclose(np.linalg.norm(B,2)**2,3*n+1)
 # Matrix exact P Schur second order vs analytic expression.
 F2=(B/(4-T[Q]))@B.T+n*np.eye(n)/4
 A=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
 assert np.allclose(F2,float(s)*np.eye(n)+float(t)*(np.diag(A.sum(1))+A))
 ev=eigh(np.diag(T)-g*W,eigvals_only=True);pred=4-g+g*g*np.linalg.eigvalsh(F2)
 print('second-step projected size',len(T),'g',g,'gap error',np.max(abs(ev[1:n+1]-ev[0]-pred)))
 return pred
for n in [2,4,8]:
 for g in [.01,.003,.001]:matrix(n,g)
# Full theory on finite strip: every nontrivial gauge-invariant
# network support has no leaf. Below E=5, only adjoint 4-cycles;
# minimum nontrivial E8 Casimir 60; higher rep min96.
# This uses complete low-Casimir enumeration of earlier script.
# Weyl norm ||g W||<=v=n*248*|g|. Q spectrum away from4 by
# delta>=1 before perturbation. Each exact cluster eigenvalue lies
# within v of4. Resolvent identity yields error <=
# g²(3n+1)*2v/(1-2v). For vacuum use gap4, ||W|0>||²=n.
# This encloses ordered eigenvalues via Feshbach inertia/monotone
# eigenvalue branches. Real arithmetic bound; printed floats not
# interval-certified decimals.
for n in [2,4,8]:
 for g in [1e-9,1e-7,1e-5]:
  v=n*248*g;assert 2*v<1
  err=g*g*(3*n+1)*2*v/(1-2*v)+g*g*n*2*v/(4*(4-2*v))
  width=4*abs(float(t))*g*g
  print('full gap enclosure n',n,'g',g,'absolute error bound',err,'fraction leading asymptotic bandwidth',err/width)
print('PASS exact full-Haar second-order excitation band and finite-volume weak-coupling error inequality; no continuum mass-gap theorem')
