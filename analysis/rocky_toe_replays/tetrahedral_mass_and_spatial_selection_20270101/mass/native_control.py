"""Simultaneous onsite quaternionic Lie rank from primitive moving-blank words."""
import numpy as np
from pathlib import Path
from sectors import t,group,key,conf,C
from native_words import HP,CS,MATCH
import json
HERE=Path(__file__).resolve().parent
lookup={key(P):(R,P)for R,P in group}
MODE=['trivial','four','five','triplets']
def rep(mode,P):
 R,P=lookup[key(P)]
 return {'trivial':np.ones((1,1),int),'four':P,'five':abs(R),'triplets':R}[mode]
def gens_for(mode):
 r=rep(mode,np.eye(5,dtype=int)).shape[0]
 I=np.eye(r,dtype=int)
 c=[C(np.eye(3,dtype=int)[j]).imag.astype(int)for j in range(3)]
 B=[np.kron(u,I)for u in c]
 A=[np.block([[u[i,j]*rep(mode,t[i]@t[j])for j in range(4)]for i in range(4)])for u in c]
 # Real matrices iB_j and iA_j differ by overall sign from these.
 T=np.zeros((4*r,4*r),dtype=int)
 for k in range(4):T[k*r:(k+1)*r,k*r:(k+1)*r]=rep(mode,HP[k])
 assert np.array_equal(T.T@T,np.eye(4*r,dtype=int))
 # In the Klein port gauge, all generators are left quaternion times symmetric involution.
 # This proves exact containment in compact sp on each real representation block.
 for j in range(3):
  hj=HP[j+1]
  a=rep(mode,t[0]@t[MATCH[j][0]]@hj);b=rep(mode,hj)
  assert np.array_equal(a,a.T) and np.array_equal(a@a,I)
  assert np.array_equal(b,b.T) and np.array_equal(b@b,I)
  assert np.array_equal(T.T@A[j]@T,np.kron(c[j],a))
  assert np.array_equal(T.T@B[j]@T,np.kron(c[j],b))
  if mode in ('four','five'):
   assert np.array_equal(a.sum(axis=0),np.ones(r)) and np.array_equal(b.sum(axis=0),np.ones(r))
  if mode=='triplets':
   assert np.array_equal(a@conf,conf@a) and np.array_equal(b@conf,conf@b)
 return B+A
def rank(modes,p):
 G=[tuple(g%p for g in gs)for gs in zip(*(gens_for(m)for m in modes))]
 dims=[u.shape[0]for u in G[0]]
 triu=[np.triu_indices(n,k=1)for n in dims]
 cuts=np.cumsum([n*(n-1)//2 for n in dims])
 def vec(M):return np.concatenate([m[z]for m,z in zip(M,triu)])%p
 def mats(v):
  out=[]
  for n,z,r in zip(dims,triu,np.split(v,cuts[:-1])):
   a=np.zeros((n,n),dtype=np.int64);a[z]=r;out.append((a-a.T)%p)
  return out
 basis={}; queue=[]
 def add(M):
  a=vec(M)
  for i in sorted(basis):
   if a[i]: a=(a-a[i]*basis[i])%p
  q=np.flatnonzero(a)
  if len(q):
   i=int(q[0]);a=a*pow(int(a[i]),-1,p)%p;basis[i]=a;queue.append(mats(a))
 for g in G:add(g)
 qidx=0
 while qidx<len(queue):
  a=queue[qidx];qidx+=1
  for g in G:add([(b@c-c@b)%p for b,c in zip(g,a)])
 return len(basis),sorted(basis)
def main():
 assert np.array_equal(conf@conf,5*np.eye(6,dtype=int)) and np.trace(conf)==0
 # Both nontrivial uniform permutation models include the same trivial factor.
 # On signed6 the conference eigenvalues ±sqrt(5) split the two triplets.
 assert all(np.array_equal(R@conf,conf@R)for R,P in group)
 expected=[3,39,58,42,136]
 data=[]
 for p in (1009,1013):
  row=[]
  for modes,b in zip([[m]for m in MODE]+[MODE],expected):
   r,piv=rank(modes,p);assert r==b
   row.append(dict(models=modes,rank=r,pivots=piv))
  data.append(dict(prime=p,rows=row))
 out=dict(exact_real_lie_dimension=136,individual_irrep_dimensions=[3,21,21,36,55],
  simultaneous_modular_rank_certificates=data,
  quaternionic_upper_bound='sp(1)+sp(3)+sp(3)+sp(4)+sp(5)',
  basis_generation='commutators with six primitive generators; Jacobi closes span',
  scope='continuous reversible local controls; no autonomous sector selection or symmetry breaking')
 (HERE/'native_control.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
 print('PASS exact 136-dimensional quaternionic Lie algebra rank')
if __name__=='__main__':main()
