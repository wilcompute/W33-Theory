"""Exact support-optimal native S11 central syndrome-energy repairs."""
from functools import lru_cache
from fractions import Fraction as F
from collections import Counter
import math,json
import numpy as np
from scipy.optimize import linprog
@lru_cache(None)
def parts(n,cap=99):
 if n==0:return ((),)
 return tuple((k,)+r for k in range(1,min(n,cap)+1) for r in parts(n-k,k))
def cells(l):return {(i,j) for i,k in enumerate(l) for j in range(k)}
@lru_cache(None)
def char(l,mu):
 if not mu:return int(not l)
 n=sum(l);k=mu[0];C=cells(l);v=0
 for nu in parts(n-k):
  D=cells(nu)
  if not D<=C:continue
  S=C-D
  if any((i+1,j) in S and (i,j+1) in S and (i+1,j+1) in S for i,j in S):continue
  todo=[next(iter(S))];seen=set(todo)
  for i,j in todo:
   for p in [(i-1,j),(i+1,j),(i,j-1),(i,j+1)]:
    if p in S and p not in seen:seen.add(p);todo.append(p)
  if len(seen)!=k:continue
  v+=(-1)**(len({i for i,j in S})-1)*char(nu,mu[1:])
 return v
def z(mu):return math.prod(k**a*math.factorial(a) for k,a in Counter(mu).items())
def dim(l):return char(l,(1,)*sum(l))
@lru_cache(None)
def restrict(l,a):
 if sum(l)==sum(a):return int(l==a)
 n=sum(l);out=0
 for i,L in enumerate(l):
  if i+1<len(l) and L==l[i+1]:continue
  q=list(l);q[i]-=1
  if q[i]==0:q.pop(i)
  out+=restrict(tuple(q),a)
 return out
def full(mu):return tuple(sorted(mu+(1,)*(11-sum(mu)),reverse=True))
def gap(l,mu):return 1-F(char(l,mu),dim(l))
P=parts(11);V=(6,5);mult={l:sum(F(char(V,p)**4*char(l,p),z(p)) for p in P) for l in P}
assert all(m.denominator==1 and m>=0 for m in mult.values())
assert sum(dim(l)*m for l,m in mult.items())==132**4
assert mult[(11,)]==27 and mult[(1,)*11]==5
std=(10,1);quad=(9,2)
# Orthogonality certificate for exact character formulas.
assert all(sum(F(char(l,p)*char(m,p),z(p)) for p in P)==int(l==m) for l in P for m in P)
def central(classes):
 return {l:sum(a*gap(l,full(mu)) for mu,a in classes) for l in P}
def summarize(name,G):
 actual={l:g for l,g in G.items() if mult[l]}
 assert actual[(11,)]==0 and all(g>0 for l,g in actual.items() if l!=(11,))
 assert G[std]==G[quad]
 gmin=min(g for l,g in actual.items() if l!=(11,));gmax=max(actual.values())
 return dict(name=name,target_equal_gap=str(G[std]),actual_min_gap=str(gmin),actual_max_gap=str(gmax),minimum_shapes=[list(l) for l,g in actual.items() if g==gmin],kernel_dimension=sum(int(mult[l])*dim(l) for l,g in actual.items() if g==0),all_global_irrep_gaps={str(l):str(g) for l,g in G.items()})
def dual_obstruction(s,even=False):
 cls=[p for p in P if 0<11-p.count(1)<=s and (not even or (11-len(p))%2==0)]
 keep=[l for l in P if mult[l] and l!=(11,) and (not even or l!=(1,)*11)]
 G=np.array([[float(gap(l,p)) for p in cls] for l in keep])
 T=np.array([[float(gap(l,p)) for p in cls] for l in [std,quad]])
 r=linprog([0]*len(cls)+[-1],A_ub=np.hstack((-G,np.ones((len(keep),1)))),b_ub=np.zeros(len(keep)),
  A_eq=np.hstack((T,np.zeros((2,1)))),b_eq=[1,1],bounds=[(None,None)]*len(cls)+[(None,1)],method='highs')
 assert r.success and r.x[-1]<0
 ww=[-F(float(x)).limit_denominator(100000) for x in r.ineqlin.marginals]
 ee=[F(float(x)).limit_denominator(100000) for x in r.eqlin.marginals]
 # Find sign convention by exact equality, then verify all identities.
 assert all(x>=0 for x in ww) and sum(ww)==1
 lhs=[sum(w*gap(l,p) for w,l in zip(ww,keep)) for p in cls]
 rhs=[ee[0]*gap(std,p)+ee[1]*gap(quad,p) for p in cls]
 if lhs!=rhs:ee=[-x for x in ee];rhs=[-x for x in rhs]
 assert lhs==rhs and sum(ee)<0
 return dict(max_moved_support=s,even_classes_only=even,nonnegative_witness_weights={str(l):str(w) for l,w in zip(keep,ww) if w},target_coefficients=list(map(str,ee)),upper_bound_on_min_gap=str(sum(ee)),class_equalities_verified=len(cls))
def main():
 # Positive class-only repair: H2+(18/5)H_(4,2,2,2), local support 10.
 class_G=central([((2,),F(1)),((4,2,2,2),F(18,5))])
 class_out=summarize('positive_class_H2_plus_18_over_5_H4222',class_G);assert class_G[std]==F(19,5)
 # Positive local projector on standard irrep of S7, twirled over seven rays.
 # Its local term is truly PSD and annihilates every global invariant.
 alpha=(6,1)
 loc={l:F(restrict(l,alpha)*dim(alpha),dim(l)) for l in P}
 pos_G={l:gap(l,full((2,)))+3*loc[l] for l in P}
 pos_out=summarize('H2_plus_3_average_P_standard_S7',pos_G);assert pos_G[std]==2
 # Signed central support-six repair, positive whole Hamiltonian, no frustration-free term claim.
 signed_classes=[((2,),F(31,4)),((2,2),F(-12)),((2,2,2),F(7)),((3,),F(1,6))]
 signed_G=central(signed_classes);signed_out=summarize('signed_support6',signed_G);assert signed_G[std]==1
 # Native parity-even class-only alternative preserving old sign zero sector.
 even_classes=[((2,2),F(2)),((3,),F(-22,9)),((3,3),F(-112,9)),((4,2),F(14))]
 even_G=central(even_classes);assert even_G[std]==even_G[quad]==1
 assert all(g>=1 for l,g in even_G.items() if mult[l] and l not in ((11,),(1,)*11))
 # Support projection branching census proves sharp local-PSD obstruction k<=6.
 branching=[]
 for k in range(2,12):
  p=parts(k);r10={l:restrict(std,l) for l in p};r44={l:restrict(quad,l) for l in p}
  assert sum(dim(l)*r for l,r in r10.items())==10 and sum(dim(l)*r for l,r in r44.items())==44
  standard=(k-1,1);qshape=(k-2,2) if k>=4 else None
  if k>=4:
   assert r10[standard]==1 and r44[standard]==11-k
   assert r44[qshape]==1
  ratios=[F(r44[l]*10,r10[l]*44) for l in p if l!=(k,) and r10[l]>0]
  ratio=min(ratios) if ratios else None
  if k<=6:assert ratio is None or ratio>1
  if k==7:assert ratio==F(10,11)
  branching.append(dict(k=k,min_gap_ratio_for_nontrivial_loc_proj=str(ratio),restriction_std={str(l):r for l,r in r10.items() if r},restriction_44={str(l):r for l,r in r44.items() if r}))
 # Exact positive class support lower bound: all classes support<=9 target difference positive.
 classes=[p for p in P if 0<11-p.count(1)<=9]
 assert all(gap(quad,p)>gap(std,p) for p in classes)
 # Degree2 polynomial repair of old H3 has wrong sign above g1+g2.
 G3=central([((3,),F(1))]);x,y=G3[std],G3[quad]
 assert (x,y)==(F(3,10),F(6,11))
 assert G3[(6,5)]>x+y and mult[(6,5)]>0
 cubic={l:t*((t-x-y)**2+x*y) for l,t in G3.items()}
 assert cubic[std]==cubic[quad] and all(g>=0 for g in cubic.values())
 # Exact dual support<=5 obstruction derived numerically then verified rationally.
 dual=[dual_obstruction(5,False),dual_obstruction(5,True)]
 out=dict(native_full_dimension=132**4,actual_irrep_multiplicities={str(l):int(m) for l,m in mult.items()},
 positive_class_support10=class_out,positive_local_PSD_support7=pos_out,signed_central_support6=signed_out,
 even_signed_central_support6=dict(equal_gap='1',kernel_dimension=32,actual_min_gap=str(min(g for l,g in even_G.items() if mult[l] and l not in ((11,),(1,)*11)))),
 branching_support_obstruction=branching,positive_class_support_le9_obstruction_checks=len(classes),signed_support_le5_dual_certificates=dual,
 polynomial_filter=dict(cubic_formula='x*((x-3/10-6/11)^2+9/55)',equal_gap=str(cubic[std]),max_H3_gap=str(max(G3.values())),quadratic_witness_shape=[6,5],quadratic_witness_old_gap=str(G3[(6,5)])))
 print(json.dumps(out,indent=2));open('repair.json','w').write(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
