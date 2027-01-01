"""Interval-certified large-deck obstruction, exact Fourier-loop signs and thermal comparator."""
from rank_dynamics import prepare,orbit_compress,span
from quantum_lift import ground
from vacuum import plane
from cover import exact
from collections import Counter,defaultdict
from pathlib import Path
import json,math
import numpy as np
import sympy as sp

def e_intervals():
 B=plane(2);edges,D,C,F,k,chords,info=exact(B,6)
 Q=10**18;keys=[];bounds={}
 for x in range(256):
  A=B.copy()
  for j,i in enumerate(chords):
   if x>>j&1:
    u,v=edges[i];A[u,v-len(B)]*=-1
  poly=sp.Matrix(A@A.T).charpoly()
  key=tuple(int(z) for z in poly.all_coeffs());keys.append(key)
  if key not in bounds:
   lo=hi=0
   for (a,b),mult in poly.intervals(eps=sp.Rational(1,10**28)):
    a,b=1+a/4,1+b/4
    floor=lambda z:math.isqrt(int(z.p)*Q*Q//int(z.q))
    lo+=mult*floor(a);hi+=mult*(floor(b)+1)
   bounds[key]=(-hi,-lo)
 lo0,hi0=bounds[keys[0]]
 e_int=[(0,0)]+[(bounds[k][0]-hi0,bounds[k][1]-lo0) for k in keys[1:]]
 assert min(a for a,b in e_int[1:])>0
 return Q,e_int,edges,keys

def interval_exp_minus(xnum,xden):
 # e^x between fixed-point rounded Taylor partial sum and bounded geometric tail.
 # xnum,xden positive integers, x<=20. Output bounds in units 10^-24.
 assert 0<=xnum<=20*xden
 S=10**24; lo=hi=L=H=S
 for j in range(1,101):
  lo=lo*xnum//(xden*j)
  hi=(hi*xnum+xden*j-1)//(xden*j)
  L+=lo;H+=hi
 H+=hi # tail after term 100 smaller than term 100 since x<=20
 return S*S//H,(S*S+L-1)//L

def main():
 E,lifts,en=prepare();Q,ints,edges,keys=e_intervals();
 assert all(keys[x]==keys[a[x]] for a in lifts for x in range(256))
 reps,rank,cost,orbit,index=orbit_compress(E,lifts,en)
 lo8=sum(a for a,b in ints);hi8=sum(b for a,b in ints)
 # Each subspace cost average in units 1/(256*Q), since 2^r divides 256.
 w_lo=[];w_hi=[];edge_n=[];gaps=[]
 for r,b in zip(rank,reps):
  c=span(b);l=sum(ints[x][0] for x in c)*(256//len(c));u=sum(ints[x][1] for x in c)*(256//len(c))
  k=sum(x in c for x in E);w_lo.append(l);w_hi.append(u);edge_n.append(k)
  # exact integer lower bound of gap times 21*256*Q
  gaps.append(21*l-k*hi8)
 assert min(gaps[1:-1])*100000>745*21*256*Q
 rmax_edge=max(edge_n[1:-1]);assert rmax_edge==15
 gapbyrank=[]
 for r in range(1,8):
  ids=np.flatnonzero(rank==r)
  lo=min(gaps[i] for i in ids);i=min(ids,key=lambda j:gaps[j])
  gapbyrank.append(dict(rank=r,max_native_edges=max(edge_n[j] for j in ids),certified_gap_lower=lo/(21*256*Q),witness_basis=reps[i]))
 # Projection K_e converges to diag(1_{e in W}); finite deck quantum intermediate rank bound.
 # For g<=g_c, gap>=delta; above g_c, gap>=delta+(g-g_c)*(6/21).
 # Ratio g/gap maximized at g_c since (6/21)*g_c>delta.
 delta=.00745;gcrit=hi8/(256*Q)
 assert 6*lo8*100000>745*21*256*Q
 limit=[]
 for R in [8,10,12,16,20,24,32]:
  eps=2**((7-R)/2)+1/(2**R-1)
  limit.append(dict(R=R,sheets=2**R,operator_norm_bound=eps,all_g_intermediate_rank_probability_bound=min(1.,2*gcrit*eps/delta)))
 # Exact Wilson expansion: Fourier coefficients of e(s) on F2^8; cycle indexed by pairing.
 cycles=defaultdict(list);max_reconstruct=0
 coeff=[]
 for x in range(256):
  l=u=0
  for s,(a,b) in enumerate(ints):
   if (x&s).bit_count()%2:l-=b;u-=a
   else:l+=a;u+=b
  assert l>0 or u<0
  es=[edges[i] for i,e in enumerate(E) if (x&e).bit_count()%2];vs={z for edge in es for z in edge};visited=set();cc=0
  while vs-visited:
   v=min(vs-visited);visited.add(v);S=[v];cc+=1
   for z in S:
    for a,b in es:
     w=b if z==a else a if z==b else None
     if w is not None and w not in visited:visited.add(w);S.append(w)
  assert all(sum(v in edge for edge in es)==2 for v in visited)
  cycles[(len(es),cc,'positive' if l>0 else 'negative')].append((l,u));coeff.append((l,u))
 classes=[dict(weight=w,components=c,sign=s,count=len(vals),lower=min(x for x,y in vals)/(256*Q),upper=max(y for x,y in vals)/(256*Q)) for (w,c,s),vals in sorted(cycles.items())]
 for R in range(9):
  b=list(1<<i for i in range(R));W=span(b)
  direct=float(np.mean(en[W]));f=sum((l+u)/(2*256*Q) for x,(l,u) in enumerate(coeff) if all(not ((v&x).bit_count()%2) for v in W))
  max_reconstruct=max(max_reconstruct,abs(f-direct))
 assert max_reconstruct<1e-12
 # Thermal exact modal interval, gauge-quotient measure (one state per rowspace).
 # β is inverse temperature times sheet count, not physical inverse temperature at fixed total energy.
 beta_lo,beta_hi=350,351
 Zlo=[0]*9;Zhi=[0]*9
 for r,L,U,m in zip(rank,w_lo,w_hi,orbit):
  a,_=interval_exp_minus(beta_hi*U,256*Q);_,b=interval_exp_minus(beta_lo*L,256*Q)
  Zlo[int(r)]+=int(m)*a;Zhi[int(r)]+=int(m)*b
 assert Zlo[3]>max(Zhi[:3]+Zhi[4:]), (Zlo,Zhi)
 thermal=[]
 for b in [1.,100.,200.,300.,340.,345.,400.,450.,500.,1000.]:
  a=np.log(orbit)-b*cost;a=np.exp(a-a.max())
  p=np.bincount(rank,weights=a,minlength=9)/a.sum()
  thermal.append(dict(beta_density=b,rank_prob=p.tolist()))
 result=dict(exact_subspace_count=len(index),orbits=len(reps),critical_g_interval=[lo8/(256*Q),hi8/(256*Q)],gap_lower_by_rank=gapbyrank,uniform_proper_rank_gap=delta,limit_bounds=limit,cycle_classes=classes,max_fourier_reconstruction_error=max_reconstruct,thermal_exact_rank3_interval=[beta_lo,beta_hi],thermal_certificate=dict(rank3_partition_lower=Zlo[3]/1e24,all_other_partition_upper=[x/1e24 for x in Zhi]),thermal_comparator=thermal)
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in result.items() if k!='thermal_comparator'},indent=2))
if __name__=='__main__':main()
