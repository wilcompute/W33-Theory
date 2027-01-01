"""Bounded-degree unit exchange selector with arbitrary address port orders."""
from flag_parent import flag_matrices,log_canonical_partition
import itertools as it,math,json
from pathlib import Path
import numpy as np

def cycle_parent(F,rng=None):
 flags,V,W,_,_=flag_matrices(F);a=len(flags)
 I=np.eye(a);L=np.block([[I,-I],[-I,I]])
 K=np.zeros_like(L)
 for r,M in enumerate((V,W)):
  for j in range(M.shape[1]):
   x=np.flatnonzero(M[:,j])+r*a
   if rng is not None:rng.shuffle(x)
   for u,v in set(tuple(sorted((int(u),int(v))))for u,v in zip(x,np.roll(x,-1))if u!=v):
    K[u,u]+=1;K[v,v]+=1;K[u,v]-=1;K[v,u]-=1
 L+=K
 assert np.all(L.sum(axis=1)==0)and np.all(np.diag(L)<=3)
 return L,K,flags

def exact_cycle_controls():
 rows=[]
 for d in range(2,2001):
  n=1 if d==2 else 2*((d+5)//6)-1
  if d>=3:assert 9*n<=4*d
  assert 2*n<=d
  if d<=15:
   x=np.zeros((d,d))
   for i,j in set(tuple(sorted((i,(i+1)%d)))for i in range(d)):
    x[i,i]+=1;x[j,j]+=1;x[i,j]-=1;x[j,i]-=1
   assert np.count_nonzero(np.linalg.eigvalsh(x)<1-1e-8)==n
   rows.append(dict(size=d,levels_below_one=n))
 return rows
def controls():
 out=[];rng=np.random.default_rng(20270101)
 for F in range(3,14):
  for order in range(3):
   L,K,fl=cycle_parent(F,None if order==0 else rng);a=len(fl)
   e=np.linalg.eigvalsh(L);k=np.linalg.eigvalsh(K)
   lo=int(np.count_nonzero(e<1-1e-8));q=int(np.count_nonzero(k<1-1e-8))
   assert lo<=q
   E=float(e[:a].sum())
   if F==3:assert lo==a and abs(E)<1e-10
   else:assert 18*lo<=17*a and E>=a/18-1e-8
   out.append(dict(F=F,port_order=order,ports=2*a,maximum_degree=int(np.diag(L).max()),
      levels_below_one=lo,intra_levels_below_one=q,ground_energy_per_port=(E-a)/(2*a),bound_excess_per_port=0 if F==3 else 1/36,
      positive_ground_laplacian_density=E/(2*a)))
 return out

def global_mixed():
 # Across any partition into ranks, fermions redistributed unconstrained among cells.
 N=144;sp={F:np.linalg.eigvalsh(cycle_parent(F)[0])for F in (3,4,5,6)}
 rows=[]
 for n3,n4,n5,n6 in it.product(range(25),range(7),range(3),range(2)):
  c=(n3,n4,n5,n6)
  if sum(k*len(sp[F])for k,F in zip(c,sp))!=N:continue
  e=np.sort(np.concatenate([np.tile(sp[F],k)for k,F in zip(c,sp)if k]))
  bad=N-6*n3
  excess=float(e[:N//2].sum());assert excess>=bad/36-1e-8
  base=np.r_[np.zeros(N//2),np.full(N//2,2)]
  # Inter-flag term alone is a disjoint matching Laplacian; componentwise eig bound.
  assert np.all(e>=base-1e-8)
  thermal=[]
  for beta in(.1,1.,5.):
   dF=(log_canonical_partition(base,N//2,beta)-log_canonical_partition(e,N//2,beta))/beta
   assert dF>=-1e-8
   thermal.append(dict(beta=beta,free_energy_excess=float(dF)))
  rows.append(dict(counts_F3_F4_F5_F6=c,bad_ports=bad,ground_excess=excess,proved_lower=bad/36,thermal=thermal))
 return rows

def main():
 out=dict(cycle_count_controls=exact_cycle_controls(),bounded_degree_controls=controls(),global_charge_controls=global_mixed(),
    all_rank_proof={'A_cycle_low_fraction':'<=4/9 for d>=3','B_cycle_low_fraction':'<=1/2 for d>=2','bad_low_levels':'<=17a/18',
      'ground_energy_excess_per_bad_port':'1/36','max_degree':3})
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS bounded-cycle controls',len(out['bounded_degree_controls']),'max ports',max(x['ports']for x in out['bounded_degree_controls']))
if __name__=='__main__':main()
