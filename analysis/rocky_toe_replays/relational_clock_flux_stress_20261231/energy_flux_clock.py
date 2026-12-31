"""Two local energy budgets and a finite flux reference for relative-clock coherence."""
import numpy as np,json
from math import pi
def overlap(p,q):
 return sum(np.sqrt(p.get(e,0)*q.get(e,0)) for e in p.keys()|q.keys())
def tv(p,q):
 return sum(abs(p.get(e,0)-q.get(e,0)) for e in p.keys()|q.keys())/2
def code(d,M0,smooth):
 q=d-1; L=2*M0+1;t=np.arange(-M0,M0+1)
 f=np.sqrt(2/(L+1))*np.sin(pi*np.arange(1,L+1)/(L+1)) if smooth else np.ones(L)/np.sqrt(L)
 env=[[],[]]
 for n in range(d):
  r=q-n
  e1=t+r//2; e2=-t+(r+1)//2
  assert np.all(n+e1+e2==q) and np.all(q-n-e1-e2==0)
  assert np.max(abs(np.r_[e1,e2]))<=M0+(q+1)//2
  env[0].append(dict(zip(e1,f*f)));env[1].append(dict(zip(e2,f*f)))
 fs=[];tvs=[]
 for j in range(2):
  Gram=np.array([[overlap(p,q) for q in env[j]] for p in env[j]])
  assert np.min(np.linalg.eigvalsh(Gram))>=-1e-12
  fs.append(float(Gram.mean()));tvs.append(float(tv(env[j][0],env[j][-1])))
 M=M0+(q+1)//2
 bound=(q/(4*M))**2/d**2
 assert max(1-x for x in fs)>=bound-1e-12
 if d==3:
  expect=(5+4*np.cos(pi/(L+1)))/9 if smooth else 1-4/(9*L)
  assert max(abs(x-expect) for x in fs)<1e-12
 return dict(d=d,L=L,capacity=M,smooth=smooth,entanglement_fidelity=fs,extreme_clock_distinguishability=tvs,universal_worst_erasure_infidelity_lower=bound)
rows=[code(d,M,s) for d in [3,5,9] for M in [2,4,8,16,32,64,128] for s in [False,True]]
# Explicit endpoint and flux constraints on chain; phase offsets indistinguishable
# after erasing ANY edge. Direct small tensor reductions in sparse computational basis.
def chain(d,ell):
 q=d-1; omega=np.exp(2j*pi/d)
 labels=[(n,q-n)+tuple([q-n]*ell) for n in range(d)]
 V=np.array([[omega**(n*k) for k in range(d)] for n in range(d)])/np.sqrt(d)
 assert np.linalg.norm(V.conj().T@V-np.eye(d))<1e-12
 reduced=[]
 for site in range(ell+2):
  # trace a site, all its values distinguish n, yields same diagonal distribution.
  vals=[x[site] for x in labels];assert len(set(vals))==d
  states=[]
  for k in range(d):
   R=V[:,k,None]*V[:,k].conj()[None,:]
   R*=np.equal.outer(vals,vals);states.append(R)
  res=max(np.linalg.norm(R-states[0]) for R in states)
  assert res<1e-12
  reduced.append(res)
 # minimal support of arbitrary off-diagonal operator n→m touches every register.
 assert all(all(a[i]!=b[i] for i in range(ell+2)) for n,a in enumerate(labels) for m,b in enumerate(labels) if m!=n)
 return dict(d=d,ell=ell,minimum_phase_operator_support=ell+2,phase_marginal_residual=max(reduced))
print(json.dumps(dict(codes=rows,chains=[chain(d,l) for d in [3,5,9] for l in [1,2,4,8,16]]),indent=2))
