"""Numerical second-order high-sea contraction on uniform E8, with exact strong endpoint."""
import inspect,json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations,product
import numpy as np
import sympy as sp
from scipy.special import roots_legendre
from scipy.linalg import eigh
import toe_20261212_e8_variance_gap as prior
from toe_20261212_exceptional_observability import roots

def onsite():
 s=inspect.getsource(prior.run);i=s.index(' # certified absolute coefficient envelope')
 body=s[:i]+"""    # marker
 return H
"""
 body=body.replace('def run():','def get():',1).replace('    # marker\n','')
 ns=dict(vars(prior));exec(compile(body,'<quartic extraction>','exec'),ns);H=ns['get']()
 weights=[F(1),F('0.921849807657362'),F('-0.15375712562714414'),F('0.4614700373644869')]
 return {m:float(sum(w*F(int(h.get(m,0j).real),64) for w,h in zip(weights,H))) for m in set().union(*H)-{0}}
def run(root):
 R,A,_=roots();S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
 for i in range(6):
  v=[0]*8;v[i]=-2;v[i+1]=2;S.append(tuple(v))
 M=sp.Matrix(S).T;G=np.array(M.T*M/4,dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
 C=np.array([tuple(map(int,M.inv()*sp.Matrix(r))) for r in R])
 B=A*(1-2*(C@L@C.T%2))
 o=json.loads((root/'data/toe_20261212_e8_coxeter_gap_results.json').read_text(encoding='utf-8-sig'))['orbits']
 T=np.array([[B[a[0],b] for b in o] for a in o]);Z=np.fft.fft(T,axis=-1).transpose(2,0,1)
 E,U=np.linalg.eigh(1j*Z);pos=E>1e-9
 assert pos.sum()==116
 lo=E[pos].min();hi=E[pos].max()
 def kernel(t):
  z=2*(U*(np.exp(-t*np.maximum(E,0))*pos)[:,None,:])@U.conj().transpose(0,2,1)
  return np.fft.ifft(z,axis=0)
 # direct spectral crosscheck at t=.1
 e,u=np.linalg.eigh(1j*B);p=e>1e-9
 K=2*(u[:,p]*np.exp(-.1*e[p])[None,:])@u[:,p].conj().T
 KK=kernel(.1)
 err=min(max(np.max(abs(K[a[0],b]-KK[ix,i,j])) for i,a in enumerate(o) for j,b in enumerate(o) for ix in [np.arange(30)*sign%30]) for sign in (-1,1))
 assert err<1e-10,err
 def integrals(order):
  q,w=roots_legendre(order);ends=[0.,1/hi]
  while ends[-1]<40/lo:ends.append(2*ends[-1])
  out={k:np.zeros((8,8),complex) for k in (2,3,4)}
  for a,b in zip(ends,ends[1:]):
   for t,v in zip((a+b)/2+(b-a)/2*q,(b-a)/2*w):
    K=kernel(t)
    for k in out:out[k]+=v*30*np.sum(K**k,axis=0)/30**(4-k)
  return out,ends[-1]
 a,tmax=integrals(12);b,_=integrals(24)
 convergence=max(np.max(abs(a[k]-b[k])) for k in b);assert convergence<1e-8,convergence
 for k,x in b.items():
  assert np.max(abs(x-x.conj().T))<1e-10 and np.linalg.eigvalsh(x).min()>-1e-10
 H=onsite();H={m:v for m,v in H.items() if v}
 # split each monomial into high indices J, signed remaining low word.
 pair=list(combinations(range(64),2));pix={v:i for i,v in enumerate(pair)}
 L2=np.zeros((len(pair),len(pair)));L3=defaultdict(dict)
 for m,c in H.items():
  inds=[i for i in range(64) if m>>i&1]
  for J in combinations(inds,2):
   K=tuple(i for i in inds if i not in J);sg=prior.sgn(sum(1<<i for i in J),sum(1<<i for i in K))
   L2[pix[J],pix[K]]=sg*c
  for J in combinations(inds,3):
   K=next(i for i in inds if i not in J);L3[J][K]=prior.sgn(sum(1<<i for i in J),1<<K)*c
 L3mat=np.zeros((len(L3),64))
 for i,v in enumerate(L3.values()):
  for j,x in v.items():L3mat[i,j]=x
 G2=L2.T@L2;G3=L3mat.T@L3mat
 assert np.max(abs(G3-np.eye(64)*G3.trace()/64))<1e-10
 # Each local projected response sum Ldag L: diagonal scalar and quartic.
 local=defaultdict(float);pm=[sum(1<<i for i in p) for p in pair]
 for i,j in zip(*np.nonzero(abs(G2)>1e-12)):
  local[pm[i]^pm[j]]-=prior.sgn(pm[i],pm[j])*G2[i,j]
 assert max((abs(v) for m,v in local.items() if m.bit_count()==2),default=0)<1e-10
 local4={m:v for m,v in local.items() if m.bit_count()==4 and abs(v)>1e-10}
 # Sum of absolute coefficient bounds on the non-scalar second-order term.
 # Offsite pair products commute, offsite singleton products anticommute.
 d2=sum(abs(b[2][r,r].real) for r in range(8))*sum(abs(v) for v in local4.values())
 off2=2*sum(abs(b[2][r,s].real) for r,s in combinations(range(8),2))*np.sum(abs(G2))
 off3=2*sum(abs(b[3][r,s].imag) for r,s in combinations(range(8),2))*np.sum(abs(G3))
 scalar4=sum(b[4][r,s].real for r,s in product(range(8),repeat=2))*sum(v*v for v in H.values())
 # Local quartic shape comparison: does the second-order self energy align with original H?
 z=np.array([local4.get(k,0) for k in set(H)|set(local4)]);h=np.array([H.get(k,0) for k in set(H)|set(local4)])
 align=float(z@h/(h@h));rel=float(np.linalg.norm(z-align*h)/np.linalg.norm(z))
 # strong-coupling endpoint rigorous via Weyl with centered hopping
 # norm <= 16 sqrt(240 tr B^TB) = 16*sqrt(240*13440) <28740.
 assert int(np.sum(B*B))==13440
 norm_bound=28740;assert norm_bound**2>256*240*13440
 lam=10000;strong=F(153,25)*lam-2*norm_bound;assert strong>0
 return dict(positive_hopping_poles=116,free_gap=float(lo),spectral_kernel_error=float(err),quadrature_difference=float(convergence),quadrature_end=float(tmax),
  kernels={str(k):dict(real=x.real.tolist(),imag=x.imag.tolist()) for k,x in b.items()},
  local_quartic_count=len(local4),pair_gram_nonzero=int(np.count_nonzero(abs(G2)>1e-12)),single_gram_diagonal=float(G3[0,0]),
  local_self_energy_alignment=align,local_shape_relative_residual=rel,non_scalar_l1_bounds=dict(local=float(d2),offsite_quartic=float(off2),offsite_bilinear=float(off3),total=float(d2+off2+off3)),
  four_high_scalar=float(scalar4),strong_lambda=lam,strong_gap_lower=str(strong),
  scope='second-order coefficient numerical quadrature with replay not rigorous interval; exact strong-coupling Weyl endpoint, no path connectivity or thermodynamic result')
if __name__=='__main__':
 import sys
 print(json.dumps(run(Path(sys.argv[1])),indent=2))
