"""Local staggered linear spin-2 / Maxwell shared cone and nonlinear product obstruction."""
import numpy as np,json
from itertools import product
from math import sqrt,pi
# Orthonormal symmetric tensor basis: diagonals then normalized offdiagonals.
basis=[]
for i in range(3):
 z=np.zeros((3,3));z[i,i]=1;basis.append(z)
for i,j in [(0,1),(0,2),(1,2)]:
 z=np.zeros((3,3));z[i,j]=z[j,i]=1/sqrt(2);basis.append(z)
B=np.array(basis);tr=B.trace(axis1=1,axis2=2);I=np.eye(6)
K=2*I-np.outer(tr,tr) # Hkin=π^T K π/2
def symbols(k):
 k=np.array(k);k2=k@k;f=np.einsum('aij,j->ai',B,k);c=f@k-k2*tr
 # q^T L q /2, L Hessian of spatial Fierz Pauli potential
 L=.5*(k2*I-2*f@f.T+np.outer(tr,f@k)+np.outer(f@k,tr)-k2*np.outer(tr,tr))
 return f.T,c,L
r=np.random.default_rng(1212);modes=0;res=0.;max_disp=0.;eig_max=0
for n in [4,5,8,12,21]:
 for p in product(range(n),repeat=3):
  # physical staggered Fourier convention with k in [-π,π).
  kvec=2*pi*np.array(p)/n;kvec=(kvec+pi)%(2*pi)-pi;k=2*np.sin(kvec/2);k2=k@k
  if k2<1e-20:continue
  D,C,L=symbols(k)
  assert np.linalg.matrix_rank(D,tol=1e-10)==3
  assert np.linalg.norm(C)>0
  err=max(np.linalg.norm(C@D.T),np.linalg.norm(L@D.T),np.linalg.norm(C@K-2*k@D))
  res=max(res,err);assert err<1e-11
  # take TT space kernel of D & trace; C then redundant on TT. Two physical canonical pairs.
  _,ss,V=np.linalg.svd(np.vstack([D,tr]));Q=V[4:].T
  assert Q.shape==(6,2)
  Kt=Q.T@K@Q;Lt=Q.T@L@Q
  assert np.max(abs(Kt-2*np.eye(2)))<1e-12
  assert np.max(abs(Lt-k2/2*np.eye(2)))<1e-11
  freq=np.sqrt(np.linalg.eigvalsh(Kt@Lt));max_disp=max(max_disp,np.max(abs(freq-sqrt(k2))))
  # staggered Maxwell curl singular values, exact shared cone
  Cx=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
  s=np.linalg.svd(Cx,compute_uv=False)
  eig_max=max(eig_max,np.max(abs(s[:2]-freq)))
  modes+=1
# Real-space staggered difference: half-edge shift in physical-coordinate Fourier convention.
# scalar vertex->link and link->vertex both have physical symbol 2i sin(k/2).
for n in [4,5,8,11]:
 T=np.roll(np.eye(n),-1,axis=1) # row x gets column x+1?
 for m in range(n):
  q=2*pi*m/n
  v=np.exp(1j*q*np.arange(n));w=np.exp(1j*q*(np.arange(n)+.5))
  Dv=np.roll(v,-1)-v;Dw=w-np.roll(w,1)
  assert np.max(abs(Dv-2j*np.sin(q/2)*w))<1e-13
  assert np.max(abs(Dw-2j*np.sin(q/2)*v))<1e-13
# Any derivation on pointwise finite site algebra is zero, from e_i^2=e_i:
# direct witness centered difference and commutator radius growth.
n=11;Dr=(np.roll(np.eye(n),1,axis=1)-np.roll(np.eye(n),-1,axis=1))/2
e=np.eye(n)[3]
leib=Dr@e**2-2*e*(Dr@e);assert np.linalg.norm(leib)>0
# scalar advection Li_ξ=diag ξ D; commutator generates range-two entries outside supplied stencil.
xi=r.normal(size=n);eta=r.normal(size=n)
A=np.diag(xi)@Dr;C=np.diag(eta)@Dr;M=A@C-C@A
far=max(abs(M[i,(i+2)%n]) for i in range(n));assert far>.001
# Finite-difference source warning for standard lattice free scalar: group energy current vs derivative momentum.
# With a=1, q=2sin(k/2), omega=sqrt(m²+q²), E*v=q cos(k/2)=sin k.
disp=[]
for a in [1.,.5,.25,.125,.0625]:
 p=.8;k=a*p;q=2*np.sin(k/2)/a;energy=np.sqrt(.4**2+q*q);j=np.sin(k)/a
 mismatch=abs(q-j);disp.append(dict(a=a,energy=float(energy),staggered_momentum=float(q),energy_flux=float(j),mismatch=float(mismatch),mismatch_over_a2=float(mismatch/a**2)))
assert abs(disp[-1]['mismatch_over_a2']-p**3/8)<1e-4
print(json.dumps(dict(modes=modes,max_constraint_residual=float(res),max_TT_dispersion_error=float(max_disp),max_Maxwell_cone_mismatch=float(eig_max),leibniz_witness=float(np.linalg.norm(leib)),range_two_commutator=float(far),source_dispersion=disp),indent=2))
