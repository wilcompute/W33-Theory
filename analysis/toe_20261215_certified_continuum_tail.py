"""Conservative exact rational tail majorant for the sixth-order continuum
edge coefficient. Labeled recursion denominator count and large-gap lemma.
No floating point enters bound except final display."""
import itertools as it,json,math,numpy as np,sympy as sp
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
from toe_20261215_size6_connected_flux import census
from toe_20261215_complete_sixth import comps,pattern
from toe_20261215_sixth_continuum import SCALE
P=Path(__file__).parent
Z=F(10,3) # sum_{nonzero k} k^-2 = pi²/3 < 10/3
def tail(s,K):return F(2,(s-1)*K**(s-1)) # |k|>K
def convcoef(m):return F(m**3)*Z**(m-1)
def convtail(m,K,H): # small-net |h|<=H<=K/2
 if m==1:return F(0)
 # choose large input and another >= |large|/(2(m-1)).
 return m*(m-1)*4*(m-1)**2*Z**(m-2)*tail(4,K)
# exact integer bound on number of expanded monomials. Ignore all closed
# restrictions except no singleton closes; all en6 monomials have 5 gaps.
psi=[1];en=[0]
for n in range(1,7):
 en.append(n*psi[n-1] if n>=2 else 0)
 psi.append(n*psi[n-1]+sum(math.comb(n,t)*en[t]*psi[n-t] for t in range(2,n)))
C=en[6]
@lru_cache(None)
def gapmin(pat):
 A=np.array([r for r,c in pat],int);ms=sp.Matrix(A);pv=list(ms.rref()[1]);B=A[:,pv];G=sp.Matrix(B.T@np.diag([c for r,c in pat])@B);# rank basis
 # every column integer in basis; thus each nonzero shift integer vector
 I=sp.Matrix(B);ids=list(I.T.rref()[1]);coords=I[ids,:].inv()*ms[ids,:];assert I*coords==ms and all(x.q==1 for x in coords)
 r=len(pv);bound=min(int(G[i,i]) for i in range(r))
 # certify lambda_min>integer via exact Sylvester. Binary search.
 lo=0;hi=bound
 while hi-lo>1:
  x=(hi+lo)//2;Q=G-x*sp.eye(r)
  if all(Q[:j,:j].det()>0 for j in range(1,r+1)):lo=x
  else:hi=x
 assert lo>=1
 g=np.array(G,dtype=np.int64);R=math.isqrt(bound//lo)
 for t in it.product(range(-R,R+1),repeat=r):
  norm=sum(x*x for x in t)
  if norm==0 or norm*lo>=bound:continue
  v=np.array(t);bound=min(bound,int(v@g@v))
 return bound
def single_tail(counts,d,K):
 H=K//2;cs=[convcoef(m) for m in counts[:d]];extra=counts[d:]
 assert len(extra)<=1
 # extra has net0; C_m(0)<= Z^(m-1) since last weight<=1.
 e=Z**(extra[0]-1) if extra else F(1)
 # large net: |h|>H, even if not a cutoff-excluded word
 large=math.prod(cs)*e*tail(2*d-2,H)
 # small net: union among groups having at least one large input. Other
 # groups <= C_n(h) <= constant/h². Sum h^{2-2(d-1)} over nonzero
 # h bounded by 2*(1+1/(2*d-5)).
 small=F(0)
 for j,m in enumerate(counts[:d]):
  small+=convtail(m,K,H)*math.prod(cs[:j]+cs[j+1:])*e*2*(1+F(1,2*d-5))
 if extra:
  m=extra[0];zt=m*(m-1)*(m-1)**2*Z**(m-2)*tail(4,K)
  small+=zt*math.prod(cs)*2*(1+F(1,2*d-3))
 return large+small
def adjacent_tail(K):
 # adjacent star net h, degree3 side two singleton columns; k,
 # degree4 side three singletons; shared edge h-k. target can have
 # |net| <= |h|+|k|. All elementary cutoff exclusions imply max(|h|,|k|)>K/2.
 # weight majorant (h²+k²)*2 h^-4 k^-6 (ignore shared-edge factor).
 H=K//2
 # In imbalanced sector, shared insertion >= max/2 and target
 # net squared <= (3max/2)^2, hence extra inverse power.
 # In comparable sector, both exceed K/4.
 J=K//4
 return 9*(tail(4,H)*F(12,5)+tail(6,H)*F(8,3))+2*(tail(2,J)*tail(6,J)+tail(4,J)**2)

def main(K):
 E,M,adj,L=graph();cuts,_=census(E,M,adj);low=[v for v,a in enumerate(adj) if len(a)==3];keep=[i for i in range(160) if i not in M];target=39;bounds=Counter();gs=Counter();N=Counter();major=Counter()
 def bound(A,counts,d,kind):
  pat=pattern(A);g=gapmin(pat);col=min(int(np.sum(A[:,i]**2)) for i in range(A.shape[1]));assert col>=46
  # Among the expanded recurrence term's denominators one adjacent
  # partial shift to the largest insertion must have norm >= ||col*k||/2.
  # Remaining four gaps >=g. Repeated identical insertions factorial quotient.
  x=F(4*C,g**4*col*K**2*math.prod(math.factorial(i) for i in counts))
  b=adjacent_tail(K) if kind=='adjacent' else single_tail(counts,d,K)
  bounds[kind]+=x*b;gs[g]+=1;N[kind]+=1
  if kind=='adjacent':total=2*(Z*F(12,5)+F(8,3)**2)
  else:
   total=math.prod(convcoef(m) for m in counts[:d])*2*(1+F(1,2*d-3))
   if len(counts)>d:total*=Z**(counts[d]-1)
  major[kind]+=F(C,g**5*math.prod(math.factorial(i) for i in counts))*total
 for V,S in cuts:
  if target not in S:continue
  d=len(S)
  if d==6 and len(V)==2 and all(v in low for v in V):continue
  A=L[:,S]*np.array([1 if E[i][0] in V else -1 for i in S])
  for n in comps(6,d):bound(A,n,d,'bond')
  if d<=4:
   for i in keep:
    if i in S or not np.any(np.any(A!=0,axis=1)&(L[:,i]!=0)):continue
    B=np.column_stack([A,L[:,i]])
    for m in range(2,6-d+1):
     for n in comps(6-m,d):bound(B,n+(m,),d,'zero_net')
 for a,b in [(a,b) for a in low for b,j in adj[a]]:
  S=sorted(set(i for q,i in adj[a])|set(i for q,i in adj[b]))
  if target in S:bound(L[:,S],(1,)*6,6,'adjacent')
 result={'cutoff':K,'term_count_upper':C,'whole_absolute_sum_upper':str(sum(major.values())),'whole_absolute_sum_upper_float':float(sum(major.values())),'pattern_count':dict(N),'shortest_gap_histogram':dict(gs),'dimensionless_tail_upper':str(sum(bounds.values())),'scaled_tail_upper_approx':float(sum(bounds.values()))*SCALE,'groups':{k:{'exact':str(v),'scaled_approx':float(v)*SCALE} for k,v in bounds.items()}}
 print(result,flush=True);return result
if __name__=='__main__':
 import sys
 K=int(sys.argv[1]);o=main(K);(P/f'toe_20261215_certified_continuum_tail_K{K}_results.json').write_text(json.dumps(o,indent=2)+'\n')
