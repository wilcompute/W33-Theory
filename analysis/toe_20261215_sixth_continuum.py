"""Continuum limit of complete sixth-order cut-word coefficient.
Signed Fourier cutoff |k|<=K, integer gaps in units 2*pi^2.
All elementary insertions bounded, including split harmonics."""
import itertools as it,json,numpy as np,math,sys
from collections import Counter
from functools import lru_cache
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
from toe_20261215_size6_connected_flux import census
from toe_20261215_complete_sixth import comps,pattern,SUB,PRE,PROPER,BITS
P=Path(__file__).parent
SCALE=(4*math.pi**2)**-6*(2*math.pi**2)**-4
@lru_cache(None)
def harmonic(K,counts,d):
 ks=[k for k in range(-K,K+1) if k];m=min(counts[:d])*K;hs=[h for h in range(-m,m+1) if h]
 free=sum(counts)-len(counts)
 vv=np.array(list(it.product(hs,*([ks]*free))),dtype=int)
 h=vv[:,0];cols=[];nets=[];idx=1
 for j,n in enumerate(counts):
  z=h if j<d else np.zeros(len(h),dtype=int);a=vv[:,idx:idx+n-1];idx+=n-1
  b=z-a.sum(1);cols.extend([*a.T,b]);nets.append(z)
 X=np.array(cols).T;Z=np.array(nets).T;ok=np.all((X!=0)&(abs(X)<=K),axis=1)
 return X[ok],Z[ok]
@lru_cache(None)
def one(K,pat,counts,d):
 X,Z=harmonic(K,counts,d);return calc(pat,counts,X,Z)
def calc(pat,counts,X,Z):
 if not len(X):return np.zeros(len(counts))
 pos=np.repeat(np.arange(len(counts)),counts);A=np.array([r for r,c in pat],dtype=int)[:,pos];c=np.array([c for r,c in pat],dtype=int)
 out=np.zeros(len(counts),np.longdouble)
 for start in range(0,len(X),256):
  H=X[start:start+256];net=Z[start:start+256]
  shifts=np.einsum('sj,rj,bj->srb',BITS,A,H,optimize=True)
  gap=np.einsum('srb,r->sb',shifts**2,c).astype(np.longdouble);closed=gap==0;assert np.all(closed[63])
  psi=np.zeros((64,len(H)),np.longdouble);en=psi.copy();psi[0]=1
  for S in range(1,64):
   v=psi[PRE[S]].sum(0);en[S]=np.where(closed[S],v,0)
   if S==63:break
   q=-v
   for T in PROPER[S]:
    if np.any(closed[T]):q+=en[T]*psi[S^T]
   nz=~closed[S];psi[S,nz]=q[nz]/gap[S,nz]
  f=np.where(H%2,-1.,1.)/(H.astype(np.longdouble)**2)
  amp=en[63]*np.prod(f,axis=1)
  out-=np.sum(amp[:,None]*net**2,axis=0)
 return np.asarray(out/math.prod(math.factorial(i) for i in counts),float)
def main(K):
 E,M,adj,L=graph();cuts,_=census(E,M,adj);low=[v for v,a in enumerate(adj) if len(a)==3];keep=[i for i in range(160) if i not in M]
 groups={k:np.zeros(160) for k in ['bond_repeats','bond_plus_zero_net_edge','disjoint_two_stars','adjacent_two_stars']}
 for V,S in cuts:
  d=len(S)
  if d==6 and len(V)==2 and all(v in low for v in V):continue
  ori=np.array([1 if E[i][0] in V else -1 for i in S]);A=L[:,S]*ori
  for n in comps(6,d):groups['bond_repeats'][S]+=one(K,pattern(A),n,d)
  if d<=4:
   for i in keep:
    if i in S or not np.any(np.any(A!=0,axis=1)&(L[:,i]!=0)):continue
    T=S+[i];B=np.column_stack([A,L[:,i]])
    for m in range(2,6-d+1):
     for n in comps(6-m,d):groups['bond_plus_zero_net_edge'][T]+=one(K,pattern(B),n+(m,),d)
 print('K',K,'bonds done',one.cache_info(),flush=True)
 ks=[k for k in range(-K,K+1) if k]
 for a,b in [*it.combinations(low,2),*((a,b) for a in low for b,j in adj[a])]:
  S=sorted(set(i for q,i in adj[a])|set(i for q,i in adj[b]));Va=np.array([int(E[i][0]==a)-int(E[i][1]==a) for i in S]);Vb=np.array([int(E[i][0]==b)-int(E[i][1]==b) for i in S])
  h,k=np.array(list(it.product(ks,repeat=2))).T;X=h[:,None]*Va+k[:,None]*Vb;X=X[np.all((X!=0)&(abs(X)<=K),axis=1)]
  mode='adjacent_two_stars' if b not in low else 'disjoint_two_stars';groups[mode][S]+=calc(pattern(L[:,S]),(1,)*6,X,X)
 total=sum(groups.values());return {'cutoff':K,'scale':SCALE,'edges':[{'edge':i,'sixth':float(total[i]*SCALE),'dimensionless':float(total[i]),**{k:float(v[i]*SCALE) for k,v in groups.items()}} for i in keep],'scope':'continuum limiting Fourier gaps and weights; all terms through order6 with elementary harmonic cutoff K, not rigorous numerical tail bound'}
if __name__=='__main__':
 K=int(sys.argv[1]);x=main(K);(P/f'toe_20261215_sixth_continuum_K{K}_results.json').write_text(json.dumps(x,separators=(',',':'))+'\n')
