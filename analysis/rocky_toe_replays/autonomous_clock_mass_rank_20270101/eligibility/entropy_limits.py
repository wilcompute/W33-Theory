"""Burnside entropy after gauge quotient; local generation alone not a cure."""
import itertools as it,math,json
from pathlib import Path
from collections import Counter
import numpy as np

def partitions(n,lo=1):
 if n==0:yield ()
 for j in range(lo,n+1):
  for p in partitions(n-j,j):yield (j,)+p
def rep(p):
 x=0;T=[]
 for j in p:
  T.extend(range(x+1,x+j));T.append(x);x+=j
 return np.array(T,int)
def z(p):
 c=Counter(p);return math.prod(k**n*math.factorial(n)for k,n in c.items())

def census():
 rows=[]
 for N in range(2,9):
  P=np.array(list(it.permutations(range(N))),dtype=int);I=np.arange(N)
  Fix=np.count_nonzero(P==I,axis=1);Tall=[]
  for p in partitions(N):
   T=rep(p);commute=np.all(P[:,T]==T[P],axis=1)
   assert int(commute.sum())==z(p)
   Tall.append((z(p),Fix[commute]))
  total=sum(c**7 for c,_ in Tall);assert total>=math.factorial(N)**7
  event=[]
  for k in (1,(N+1)//2,N):
   ep=sum(int(np.count_nonzero(f>=k))*c**6 for c,f in Tall)
   ep5=sum(int(np.count_nonzero(f>=k))**5*c**2 for c,f in Tall)
   assert ep*math.factorial(k)<=len(Tall)*total
   assert ep5*math.factorial(k)**5<=len(Tall)*total
   event.append(dict(k=k,singleton_event_orbits=ep,singleton_orbit_fraction=ep/total,all_five_event_orbits=ep5,all_five_fraction=ep5/total))
  rows.append(dict(N=N,partition_types=len(Tall),gauge_orbits=total,ungauged_configs=math.factorial(N)**8,controls=event))
 return rows

def local_generators():
 # Every adjacent swap is physically local in a fixed record ordering,
 # but the reachable Hilbert space remains S_N, not exponentially small.
 rows=[]
 for N in range(2,9):
  start=tuple(range(N));seen={start:0};Q=[start]
  for p in Q:
   for i in range(N-1):
    q=list(p);q[i],q[i+1]=q[i+1],q[i];q=tuple(q)
    if q not in seen:seen[q]=seen[p]+1;Q.append(q)
  assert len(seen)==math.factorial(N)
  assert max(seen.values())==N*(N-1)//2
  rows.append(dict(N=N,adjacent_generators=N-1,reachable=len(seen),diameter=max(seen.values())))
 return rows

def main():
 out=dict(burnside_census=census(),local_kinetic_reachability=local_generators(),
   no_go={'orbit_dimension':'sum_(lambda partition N) z_lambda^7',
          'singleton_event_fraction_bound':'p(N)/k!',
          'finite_temperature':'for k=ceil(epsilon*N), exp(beta C N) p(N)/k! ->0 when beta=o(log N)',
          'scope':'any O(N)-width Hamiltonian including local generating-set dynamics in gauge invariant full-cover Hilbert space'})
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS Burnside/local generator controls through N=8')
if __name__=='__main__':main()
