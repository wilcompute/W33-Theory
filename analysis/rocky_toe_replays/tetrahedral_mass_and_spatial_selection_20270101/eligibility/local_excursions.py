"""Physical transposition paths with subextensive commutator and spectral barriers."""
from native_geometry import *
import json
from pathlib import Path
from functools import reduce
from fractions import Fraction as F
from collections import Counter

def distance(P,Q):return int(np.count_nonzero(P!=Q))
def centered(x,p):return min(x%p,(-x)%p)
def multiplier(p,increments):
 # explicit simultaneous pigeonhole certificate
 s=len(increments);m=1
 while (m+1)**s<p:m+=1
 width=(p+m-1)//m
 seen={}
 for x in range(p):
  box=tuple((x*g%p)//width for g in increments)
  if box in seen:
   k=x-seen[box];break
  seen[box]=x
 else:raise AssertionError('pigeonhole failed')
 assert 0<k<p and all(centered(k*g,p)<width for g in increments)
 # We can improve the certificate by selecting the smallest attained D; the
 # existence proof is the above single collision, not an optimization assumption.
 scores=[max(centered(z*g,p)for g in increments)for z in range(1,p)]
 k2=1+int(np.argmin(scores));D=min(scores)
 assert D<=width and m**s<p
 return k2,D,width,k
def apply_steps(old,new,changed):
 """Physical image transpositions, each intermediate yielded."""
 if not changed:return
 for i in changed:
  if old[i]==new[i]:continue
  j=next(j for j in changed if old[j]==new[i])
  assert i!=j
  old[i],old[j]=old[j],old[i]
  yield (int(i),int(j))
 assert all(old[j]==new[j]for j in changed)
class RunRotation:
 def __init__(self,p,d):
  self.p=p;self.d=d%p;self.R=np.arange(p);self.inv=np.arange(p);self.A=np.zeros(p,bool);self.count=0
 def add(self,x):
  p,d,R,inv,A=self.p,self.d,self.R,self.inv,self.A
  assert not A[x]
  self.count+=1
  if not d:
   A[x]=True
   return {}
  u,v=(x-d)%p,(x+d)%p
  left,right=A[u],A[v]
  if not left and not right:updates={}
  elif left and not right:updates={u:x,x:int(R[u])}
  elif not left and right:updates={int(inv[v]):x,x:v}
  elif self.count==p:
   assert R[u]==v and inv[v]==u
   updates={u:x,x:v}
  else:
   a,b=int(R[u]),int(inv[v]);assert b!=u
   updates={u:x,x:v,b:a}
  assert set(updates.values())=={int(R[j])for j in updates}
  for j,y in updates.items():R[j]=y;inv[y]=j
  A[x]=True
  return updates

def direct_check(m):
 # independent direct scan in the reference d-cycle
 p,d,R,A=m.p,m.d,m.R,m.A
 expected=np.arange(p)
 if d:
  if A.all():expected=(expected+d)%p
  else:
   for a in range(p):
    if A[a]and not A[(a-d)%p]:
     run=[a]
     while A[(run[-1]+d)%p]:run.append((run[-1]+d)%p)
     for j,k in zip(run,run[1:]+run[:1]):expected[j]=k
 assert np.array_equal(expected,R)
def diffcount(a,b):
 return int(np.count_nonzero(a[b]!=b[a]))
def energy_bound(P,Q0,Q1,A_mask,D):
 p=len(A_mask);mix=0;en=0;nu=0
 for kind in ('native','aux'):
  H,s=physical_parent(P,kind);H0,_=physical_parent(Q0,kind);H1,_=physical_parent(Q1,kind)
  keep=A_mask[s];both=keep[:,None]&keep[None,:];neither=(~keep[:,None])&(~keep[None,:])
  M=H1*both+H0*neither
  H0cut=H0*(both|neither);H1cut=H1*(both|neither)
  mix+=(1-A_mask.mean())*negtrace(H0)+A_mask.mean()*negtrace(H1)
  en+=negtrace(H)
  # Entry absolute sum is an explicit nuclear-norm bound. Compression Jensen
  # bounds each restricted trace between the weighted endpoint and this error.
  nu+=float(np.abs(H-M).sum()+np.abs(H0-H0cut).sum()+np.abs(H1-H1cut).sum())
 assert nu<=300*D+120+1e-9
 assert abs(en-mix)<=nu+1e-8
 return dict(fraction=float(A_mask.mean()),actual_band_energy=en,endpoint_mixture=mix,entry_norm_bound=nu,
             certified_upper=300*D+120,actual_mixture_error=abs(en-mix))
def build_path(p,a,b,energy=False,deep=False):
 # both kernels use the same reference coordinate 0 with label 1
 assert a[0]==b[0]==1 and a!=b
 inc=(1,a[1],a[2],b[1],b[2])
 k,D,width,collision=multiplier(p,inc)
 order=(pow(k,-1,p)*np.arange(p,dtype=np.int64))%p
 models=[RunRotation(p,b[i]-a[i])for i in (1,2)]
 Q=flat(a,p);Q0=flat(a,p);Q1=flat(b,p)
 ref=Q[RES[0]]
 assert np.array_equal(ref,(np.arange(p)+1)%p)
 A_mask=np.zeros(p,bool)
 max_def=0;max_at=0;steps=0;energy_rows=[];cur_bound=36*D+24
 for m,x0 in enumerate(order):
  x=int(x0);A_mask[x]=True
  for j,model in enumerate(models):
   updates=model.add(x);i=RES[j+1]
   old=Q[i]
   # compute complete desired permutation only on the actually changed rows
   new=old.copy()
   for l,y in updates.items():new[l]=(a[j+1]+y)%p
   changed=[l for l in updates if old[l]!=new[l]]
   assert len(changed)<=3
   nswap=0
   for pair in apply_steps(old,new,changed):
    steps+=1;nswap+=1
    ds=[diffcount(Q[u],Q[v])for u,v in it.combinations(RES,2)]
    s=sum(ds)
    assert s<=cur_bound
    if s>max_def:max_def=s;max_at=m
    if deep:
     assert sum(defects(Q))==s
     assert len(set(old))==p
   assert nswap<=2
  if deep: 
   for model in models:direct_check(model)
  if energy and m in {0,p//4,p//2,3*p//4,p-1}:
   energy_rows.append(energy_bound(Q,Q0,Q1,A_mask,D))
 # No relabeling at endpoint; regular reference stays fixed throughout.
 assert all(np.array_equal(x,y)for x,y in zip(Q,Q1))
 assert steps<=4*p and max_def<=36*D+24 and sum(defects(Q))==0
 if deep:assert all(np.array_equal(Q[i],np.arange(p))for i in range(21)if i not in RES)
 return dict(prime=p,start=list(a),end=list(b),multiplier=k,max_centered_increment=D,pigeonhole_width=width,
             explicit_collision_multiplier=collision,swap_count=steps,peak_commutator_defects=max_def,
             peak_at_prefix=max_at,proved_barrier=cur_bound,normalized_peak=max_def/p,
             supplied_log_penalty_barrier=float(max_def*math.log(p)),
             energy_controls=energy_rows)
def shortest(a,p):
 # search bounded L1 witness for generic endpoint test; returns exact shortest
 R=1
 while True:
  for u in range(-R,R+1):
   for v in range(-R,R+1):
    t=R-abs(u)-abs(v)
    if t<0:continue
    for w in [t,-t]:
     if (a[0]*u+a[1]*v+a[2]*w)%p==0:return R
  R+=1
def main():
 small=[]
 for p in (3,5):
  states=[(1,a,b)for a,b in it.product(range(p),repeat=2)]
  count=0;mx=0;maxs=0
  for a,b in it.permutations(states,2):
   q=build_path(p,a,b,deep=True);count+=1;mx=max(mx,q['peak_commutator_defects']);maxs=max(maxs,q['swap_count'])
  small.append(dict(prime=p,ordered_paths=count,worst_defects=mx,worst_swaps=maxs))
 rng=np.random.default_rng(8134);rows=[]
 for p in (7,17,31,127,509,2039,8191):
  opts=[(1,int(rng.integers(1,p)),int(rng.integers(1,p)))for _ in range(8)]
  opts=sorted(set(opts),key=lambda a:(-shortest(a,p),a))
  a,b=opts[:2]
  q=build_path(p,a,b,energy=p<=17,deep=p<=17)
  q['endpoint_shortest_relations']=[shortest(a,p),shortest(b,p)]
  rows.append(q)
 out=dict(three_prime_complete_paths=small,scaling=rows,barrier_constant='36D+24 commutator defects, O(p^(4/5))',
    bare_band_barrier_constant='300D+120 energy units above endpoint mixture',
    route_cost_upper_per_defect=1500000*729,
    soft_log_penalty_barrier='(300D+120)+(36D+24)*(1500000*729+Jlogp) = o(p)')
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
 print('PASS',small,'p8191',rows[-1])
if __name__=='__main__':main()
