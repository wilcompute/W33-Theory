"""Complete native sixth-order charge-dependent coefficient, via squarefree
multivariate Rayleigh-Schrodinger recurrence on labeled Fourier insertions.
Handles repeated edges, added zero-net arms and two-potential six-edge sets."""
import itertools as it,json,numpy as np,math,sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
from toe_20261215_size6_connected_flux import census
from toe_20261215_full_next_cut_series import fhat,lead
P=Path(__file__).parent
def comps(n,k):
 if k==1:
  if n>=1:yield (n,)
  return
 for a in range(1,n-k+2):
  for v in comps(n-a,k-1):yield (a,)+v
SUB=[tuple(j for j in range(6) if S>>j&1) for S in range(64)]
PRE=[[S^(1<<j) for j in SUB[S]] for S in range(64)]
PROPER=[[T for T in range(1,S) if T&S==T and 2<=T.bit_count()<=S.bit_count()-1] for S in range(64)]
BITS=np.array([[int(j in b) for j in range(6)] for b in SUB],dtype=np.int16)
@lru_cache(None)
def harmonic(N,counts,kind,d):
 # desired net per edge: common h on first d, zero on optional external;
 # two-cut nets handled separately.
 k=len(counts);free=sum(counts)-k
 vv=np.array(list(it.product(range(1,N),repeat=1+free)),dtype=int)
 h=vv[:,0];cols=[];nets=[];idx=1
 for j,m in enumerate(counts):
  z=h if j<d else np.zeros(len(h),dtype=int)
  a=vv[:,idx:idx+m-1];idx+=m-1
  b=(z-a.sum(1))%N;cols.extend([*a.T,b]);nets.append(z)
 X=np.array(cols).T;Z=np.array(nets).T;ok=np.all(X!=0,axis=1)
 return X[ok],Z[ok]
def pattern(A):
 C=Counter()
 for row in A:
  if not np.any(row):continue
  r=tuple(map(int,row))
  if next(i for i in r if i)!=1:r=tuple(-i for i in r)
  C[r]+=1
 return tuple(sorted(C.items()))
@lru_cache(maxsize=None)
def one(N,pat,counts,d):
 X,Z=harmonic(N,counts,0,d);return calc(N,pat,counts,X,Z)
def calc(N,pat,counts,X,Z):
 if not len(X):return np.zeros(len(counts))
 pos=np.repeat(np.arange(len(counts)),counts);A=np.array([r for r,c in pat],dtype=int)[:,pos];c=np.array([c for r,c in pat],dtype=int)
 g=N*N*(1-np.cos(2*np.pi*np.arange(N)/N));f=fhat(N);out=np.zeros(len(counts),np.longdouble)
 for start in range(0,len(X),128):
  H=X[start:start+128]; net=Z[start:start+128]
  # Fourier magnetic gap for each subset, using reduced row patterns.
  shifts=(np.einsum('sj,rj,bj->srb',BITS,A,H,optimize=True)%N).astype(int)
  gap=np.einsum('srb,r->sb',g[shifts],c).astype(np.longdouble)
  closed=np.all(shifts==0,axis=1);assert np.all(closed[63])
  psi=np.zeros((64,len(H)),np.longdouble);en=psi.copy();psi[0]=1
  for S in range(1,64):
   v=psi[PRE[S]].sum(0);en[S]=np.where(closed[S],v,0)
   if S==63:break
   q=-v
   for T in PROPER[S]:
    if np.any(closed[T]):q+=en[T]*psi[S^T]
   nz=~closed[S];psi[S,nz]=q[nz]/gap[S,nz]
  amp=en[63]*np.prod(f[H].astype(np.longdouble),axis=1)
  ph=np.cos(2*np.pi*net/N)-1
  out+=np.sum(amp[:,None]*ph,axis=0)
 return np.asarray(out*N*N/math.prod(math.factorial(i) for i in counts),float)
def main(N):
 E,M,adj,L=graph();cuts,checked=census(E,M,adj)
 low=[v for v,a in enumerate(adj) if len(a)==3];keep=[i for i in range(160) if i not in M]
 groups={k:np.zeros(160) for k in ['bond_repeats','bond_plus_zero_net_edge','disjoint_two_stars','adjacent_two_stars']}
 multi=[];hist=Counter();support_seen=set()
 for V,S in cuts:
  d=len(S)
  if d==6 and len(V)==2 and all(v in low for v in V):continue
  ori=np.array([1 if E[i][0] in V else -1 for i in S]);A=L[:,S]*ori;assert not np.any(A.sum(1))
  for n in comps(6,d):
   a=one(N,pattern(A),n,d);groups['bond_repeats'][S]+=a
  hist['bond'+str(d)]+=1
  if d<=4:
   for i in keep:
    if i in S:continue
    # disconnected magnetic Hamiltonians factor, so linked coefficients exactly zero
    if not np.any((np.any(A!=0,axis=1))&(L[:,i]!=0)):continue
    T=S+[i];B=np.column_stack([A,L[:,i]])
    for m in range(2,6-d+1):
     for n in comps(6-m,d):
      val=one(N,pattern(B),n+(m,),d);assert abs(val[-1])<1e-22
      groups['bond_plus_zero_net_edge'][T]+=val
    hist['bond_extra'+str(d)]+=1
 print('N',N,'single bonds finished',hist,'cache',one.cache_info(),flush=True)
 # For each 3+3 nonadjacent or 3+4 adjacent, union has 6 edges.
 for a,b in [*it.combinations(low,2),*((a,b) for a in low for b,j in adj[a])]:
  S=sorted(set(i for q,i in adj[a])|set(i for q,i in adj[b]));assert len(S)==6
  assert tuple(S) not in support_seen;support_seen.add(tuple(S))
  Va=np.array([int(E[i][0]==a)-int(E[i][1]==a) for i in S]);Vb=np.array([int(E[i][0]==b)-int(E[i][1]==b) for i in S])
  assert not np.any(L[:,S]@Va) and not np.any(L[:,S]@Vb)
  h,k=np.array(list(it.product(range(1,N),repeat=2))).T
  X=(h[:,None]*Va+k[:,None]*Vb)%N;X=X[np.all(X!=0,axis=1)]
  value=calc(N,pattern(L[:,S]),(1,)*6,X,X)
  mode='adjacent_two_stars' if b not in low else 'disjoint_two_stars'
  groups[mode][S]+=value
  multi.append({'vertices':[a,b],'mode':mode,'all_harmonic_words':len(X),'values':value.tolist()})
  hist[mode]+=1
 print('N',N,'complete',hist,flush=True)
 rows=[]
 prev=json.loads((P/'toe_20261215_size6_connected_flux_results.json').read_text())
 # Independent isolated star recurrence for bond-repeat control.
 from toe_20261215_star_connected_series import coeff
 for d in [3,4]:
  v=next(v for v,q in enumerate(adj) if len(q)==d);S=sorted(i for b,i in adj[v]);A=L[:,S]*np.array([1 if E[i][0]==v else -1 for i in S])
  counts=np.array([[np.count_nonzero((A[:,i]!=0)&(A[:,j]!=0)) if i!=j else 0 for j in range(d)] for i in range(d)])
  n=sum(one(N,pattern(A),c,d)[0] for c in comps(6,d));e=coeff(N,counts,1,6)[6]-coeff(N,counts,0,6)[6]
  assert abs(n-e)<max(1e-27,abs(e)*2e-5),(N,d,n,e)
  rows.append({'degree':d,'calculated':n,'independent_isolated_series':float(e)})
 total=sum(groups.values())
 return {'N':N,'support_counts':dict(hist),'cache_entries':one.cache_info().currsize,'multi_potential_sets':multi,'isolated_controls':rows,'per_edge':[{'edge':i,'endpoints':E[i],'sixth':float(total[i]),**{k:float(v[i]) for k,v in groups.items()}} for i in keep],'scope':'full order-6 coefficient in centered electric perturbation, scaled N², all closed net cut possibilities through support6, exact combinatorial recurrence with floating values; no physical alpha'}
if __name__=='__main__':
 N=int(sys.argv[1]);x=main(N);(P/f'toe_20261215_complete_sixth_N{N}_results.json').write_text(json.dumps(x,separators=(',',':'))+'\n')
