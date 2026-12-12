"""E8 Coxeter zero-mode decomposition and direct interaction-generated gap.
Exact integer/modular certificates; no dense manybody diagonalization."""
from itertools import combinations,product
from fractions import Fraction as F
import numpy as np
import sympy as sp
import json
from toe_20261212_exceptional_observability import roots,modular_rank
def run():
 R,A,_=roots();S=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0)]
 for i in range(6):
  v=[0]*8;v[i]=-2;v[i+1]=2;S.append(tuple(v))
 M=sp.Matrix(S).T;G=np.array(M.T*M/4,dtype=int);L=np.tril(G,-1)+np.eye(8,dtype=int)
 C=np.array([tuple(map(int,M.inv()*sp.Matrix(r))) for r in R])
 B=A*(1-2*((C@L@C.T)%2));assert np.array_equal(B,-B.T)
 ix={tuple(v):i for i,v in enumerate(R)}
 f=np.arange(240)
 for a in np.array(S):
  X=R-(R@a//4)[:,None]*a
  f=np.array([ix[tuple(v)] for v in X])[f]
 W=-np.array(sp.Matrix(L).inv(),int)@L.T
 assert np.array_equal(W.T@L@W,L) and np.array_equal(C[f],C@W.T)
 assert np.array_equal(B[np.ix_(f,f)],B)
 orb=[];remaining=set(range(240))
 while remaining:
  a=min(remaining);o=[a];b=int(f[a])
  while b!=a:o.append(b);b=int(f[b])
  assert len(o)==30;orb.append(o);remaining-=set(o)
 assert len(orb)==8
 U=np.zeros((240,8),np.int64)
 for j,o in enumerate(orb):U[o,j]=1
 J=U@U.T
 assert np.array_equal(U.T@U,30*np.eye(8,dtype=int)) and not (B@U).any()
 T=np.array([[B[o[0],q] for q in orb] for o in orb])
 p=151;z=23
 assert pow(z,30,p)==1 and all(pow(z,30//i,p)!=1 for i in (2,3,5))
 ranks=[modular_rank(T@np.array([pow(z,m*k,p) for k in range(30)]),p) for m in range(30)]
 assert ranks==[0]+[8]*29
 # exact projector J/30, complement nonzero spectrum bound.
 X=np.rint(10**8*np.linalg.inv(B+J/30)).astype(np.int64)
 assert 240*31*np.max(abs(X))<2**63
 err=int(np.max(abs((30*B+J)@X-30*10**8*np.eye(240,dtype=np.int64)).sum(1)))
 norm=int(np.max(abs(X).sum(1)))
 delta=F(30*10**8-err,30*norm);assert delta>F(17,1000)
 Z=np.fft.fft(T,axis=-1);mn=[float(min(abs(np.linalg.eigvalsh(1j*Z[:,:,m])))) for m in range(1,30)]
 Q=np.array([[A[o[0],q].sum() for q in orb] for o in orb])
 assert np.array_equal(A@U,U@Q) and np.array_equal((Q+4*np.eye(8,dtype=int))@(Q-8*np.eye(8,dtype=int))@(Q-56*np.eye(8,dtype=int)),np.zeros((8,8),int))
 contacts=[12,66,76,111,137,146,165,173];assert np.array_equal(J[np.ix_(contacts,contacts)],np.eye(8,dtype=int))
 # All uniform hopping remains. Onsite fixed-point interactions at eight
 # selected roots, weak lambda. Filled negative sea, eight zero orbitals.
 # One-site high Majorana covariance off-diagonal vanishes; quartic
 # projection scales by (1/30)^2, no quadratic term by real PH.
 gap=F(153,25)/900;V=40000;lam=F(1,10**15)
 errcoef=lam*V*V/(delta-2*lam*V)
 assert gap-2*errcoef>F(6,1000)
 # Stronger: translation/Coxeter-invariant onsite H_* on every root.
 # Each orbit has 30 identical projected operators, scale 1/30.
 Ugap=F(153,25)/30;UV=240*5000;ulam=F(1,10**16)
 uerr=ulam*UV*UV/(delta-2*ulam*UV)
 assert Ugap-2*uerr>F(18,100)
 uniform=dict(onsite_count=240,projection_scale='1/30',lambda_bound=str(ulam),
   gap_lower_coefficient=str(Ugap-2*uerr),gap_lower_coefficient_numeric=float(Ugap-2*uerr))
 return dict(uniform_interaction=uniform,orbits=orb,quotient=Q.tolist(),prime=p,root=z,sector_ranks=ranks,nonzero_sector_gaps=mn,
  nonzero_gap_numeric=min(mn),nonzero_gap_lower=str(delta),inverse_residual_integer=err,inverse_norm_integer=norm,
  old_contacts=contacts,contact_projection='I/30',minimal_contact_choices=30**8,
  interaction_projection_scale='1/900',lambda_bound=str(lam),manybody_gap_lower_coefficient=str(gap-2*errcoef),
  scope='uniform iB E8 hopping all edges + eight local fixed-point quartet interactions, 7680 fermion modes; exact finite interaction-generated gap conditional on prior bath certificate; no infinite spatial model or physical mass prediction')
if __name__=='__main__':print(json.dumps(run(),indent=2))
