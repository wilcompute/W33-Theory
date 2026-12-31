"""Exact all-state exchange spectral moments and geometry-only redshift obstruction."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import combinations,product
import json
import numpy as np
def moments(n,edges,weights,d):
 # integer weighted transposition sum, compute its trace from permutation word counts
 v={tuple(range(n)):1};u=[F(1)]
 for k in range(1,5):
  nxt=defaultdict(int)
  for p,a in v.items():
   for (i,j),w in zip(edges,weights):
    q=list(p);q[i],q[j]=q[j],q[i];nxt[tuple(q)]+=a*w
  v=nxt;u.append(sum(F(c,d**(n-cycle_count(p))) for p,c in v.items()))
 m=u[1]
 return [u[2]-m*m,u[3]-3*m*u[2]+2*m**3,u[4]-4*m*u[3]+6*m*m*u[2]-3*m**4]
def cycle_count(p):
 seen=set();c=0
 for i in range(len(p)):
  if i not in seen:
   c+=1
   while i not in seen:seen.add(i);i=p[i]
 return c
def formulas(n,edges,weights,d):
 w=dict(zip(edges,weights));m=F(1,d);v=1-m*m
 tris=[]
 for a,b,c in combinations(range(n),3):
  t=((a,b),(a,c),(b,c))
  if all(e in w for e in t):tris.append(t)
 squares=set()
 for a,b,c,e in combinations(range(n),4):
  for order in [(a,b,c,e),(a,b,e,c),(a,c,b,e)]:
   t=tuple(sorted(tuple(sorted((order[i],order[(i+1)%4]))) for i in range(4)))
   if all(z in w for z in t):squares.add(t)
 W2=sum(a*a for a in weights);W3=sum(a**3 for a in weights);W4=sum(a**4 for a in weights)
 tri3=sum(w[a]*w[b]*w[c] for a,b,c in tris)
 tri4=sum(w[a]*w[b]*w[c]*(w[a]+w[b]+w[c]) for a,b,c in tris)
 quad4=sum(np.prod([w[e] for e in z],dtype=object) for z in squares)
 pairs=sum(w[a]**2*w[b]**2 for a,b in combinations(edges,2))
 adjacent=sum(w[a]**2*w[b]**2 for a,b in combinations(edges,2) if len(set(a)&set(b))==1)
 return [v*W2,2*m*v*(3*tri3-W3),(1+2*m*m-3*m**4)*W4+6*v*v*pairs-2*v*adjacent+4*v*(1-6*m*m)*tri4+24*m*m*v*quad4],(len(tris),len(squares),adjacent)
rng=np.random.default_rng(13160);N=0
for n in (2,3,4,5,6):
 es=list(combinations(range(n),2));masks=range(1,1<<len(es)) if n<=5 else rng.integers(1,1<<len(es),size=80)
 for mask in masks:
  e=[z for j,z in enumerate(es) if int(mask)>>j&1]
  for d in (2,3,4):
   wt=[1]*len(e) if d!=4 else rng.integers(-3,4,size=len(e)).tolist()
   a=moments(n,e,wt,d);b,_=formulas(n,e,wt,d);assert a==b,(n,e,wt,d,a,b);N+=1
# Full qutrit matrix spectra: compare connected vs rewired equal edge count, triangular and square examples.
def mat(n,edges,d):
 st=list(product(range(d),repeat=n));ix={x:i for i,x in enumerate(st)};H=np.zeros((len(st),len(st)))
 for i,j in edges:
  for k,x in enumerate(st):
   y=list(x);y[i],y[j]=y[j],y[i];H[ix[tuple(y)],k]+=1
 return H
graphs=dict(P4=(4,[(0,1),(1,2),(2,3)]),star=(4,[(0,1),(0,2),(0,3)]),triangle_tail=(4,[(0,1),(0,2),(1,2),(2,3)]),square=(4,[(0,1),(1,2),(2,3),(0,3)]),P5=(5,[(i,i+1) for i in range(4)]),K23=(5,[(i,j) for i in (0,1) for j in (2,3,4)]))
spectrum=[]
for name,(n,e) in graphs.items():
 e=[tuple(sorted(x)) for x in e];h=mat(n,e,3);a=np.linalg.eigvalsh(h);a-=a.mean();mom=[float(np.mean(a**k)) for k in [2,3,4]]
 b,stats=formulas(n,e,[1]*len(e),3);assert np.max(abs(np.array(mom)-np.array(list(map(float,b)))))<1e-12
 spectrum.append(dict(name=name,n=n,edges=len(e),triangles=stats[0],four_cycles=stats[1],centered_moments=[str(x) for x in b],std=float(np.std(a)),skew=float(np.mean(a**3)/np.std(a)**3)))
# W33 point graph: each of 40 lines K4 has 4 triangles; graph has 240 edges. Levi graph 160 edges girth8.
pts=[v for v in product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
def sp(a,b):return (a[0]*b[2]+a[1]*b[3]-a[2]*b[0]-a[3]*b[1])%3
edges=[(i,j) for i,j in combinations(range(40),2) if sp(pts[i],pts[j])==0];ed=set(edges)
lines=set()
for i,j in edges:
 line=tuple(k for k in range(40) if k in (i,j) or (tuple(sorted((i,k))) in ed and tuple(sorted((j,k))) in ed))
 assert len(line)==4;lines.add(line)
le=[(i,40+j) for j,line in enumerate(lines) for i in line]
# Efficient fourth counts via common-neighbor sums, count adjacent edges and 4-cycles.
def unweighted(n,e,d):
 A=np.zeros((n,n),dtype=int)
 for i,j in e:A[i,j]=A[j,i]=1
 sq=A@A;m=F(1,d);v=1-m*m;M=len(e);T=int(np.trace(sq@A)//6);adj=int(sum(x*(x-1)//2 for x in A.sum(0)));Q=sum(int(sq[i,j]*(sq[i,j]-1)//2) for i,j in combinations(range(n),2))//2
 out=[v*M,2*m*v*(3*T-M),(1+2*m*m-3*m**4)*M+6*v*v*(M*(M-1)//2)-2*v*adj+12*v*(1-6*m*m)*T+24*m*m*v*Q]
 return dict(n=n,M=M,T=T,Q=Q,adjacent_pairs=adj,moments=[str(a) for a in out],skew=float(out[1]/float(out[0])**1.5),kurtosis=float(out[2]/out[0]**2))
# Two local dimensions distinguish touching-pair and 4-cycle contributions without reconstructing full spectra.
def recover(n,es):
 rec=[]
 for d in [2,3]:
  b=unweighted(n,es,d);z2,z3,z4=map(F,b['moments']);m=F(1,d);v=1-m*m
  M=z2/v;T=(z3/(2*m*v)+M)/3
  R=(z4-(1+2*m*m-3*m**4)*M-3*v*v*M*(M-1)-12*v*(1-6*m*m)*T)/v
  rec.append((M,T,R))
 M,T,R2=rec[0];M3,T3,R3=rec[1];assert M==M3 and T==T3
 Q=F(3,10)*(R2-R3);A=(24*F(1,4)*Q-R2)/2
 truth=unweighted(n,es,3)
 assert [M,T,A,Q]==[truth['M'],truth['T'],truth['adjacent_pairs'],truth['Q']]
 return dict(M=int(M),T=int(T),A=int(A),Q=int(Q))
recoveries={name:recover(n,[tuple(sorted(x)) for x in e]) for name,(n,e) in graphs.items()}
recoveries['W33_point']=recover(40,edges);recoveries['W33_incidence']=recover(80,le)
print(json.dumps(dict(exact_graph_dimension_weight_cases=N,matrix_controls=spectrum,W33_point=unweighted(40,edges,3),W33_incidence=unweighted(80,le,3),two_dimension_moment_recovery=recoveries),indent=2))
