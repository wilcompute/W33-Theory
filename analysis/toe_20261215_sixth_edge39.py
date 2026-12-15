"""Targeted high-resolution and continuum tail convergence for anomalous
degree-four edge39. All complete sixth-order contributing supports."""
import itertools as it,json,numpy as np,sys
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
from toe_20261215_size6_connected_flux import census
from toe_20261215_complete_sixth import comps,pattern,one as finite,calc as fcalc
from toe_20261215_sixth_continuum import one as inf,calc as icalc,SCALE
P=Path(__file__).parent
def main(mode,K,target=39):
 E,M,adj,L=graph();cuts,_=census(E,M,adj);low=[v for v,a in enumerate(adj) if len(a)==3];keep=[i for i in range(160) if i not in M];isinf=mode=='K'
 groups={k:0. for k in ['bond_repeats','bond_plus_zero_net_edge','disjoint_two_stars','adjacent_two_stars']}
 one=inf if isinf else finite
 for V,S in cuts:
  if target not in S:continue
  d=len(S)
  if d==6 and len(V)==2 and all(v in low for v in V):continue
  j=S.index(target);A=L[:,S]*np.array([1 if E[i][0] in V else -1 for i in S])
  for n in comps(6,d):groups['bond_repeats']+=one(K,pattern(A),n,d)[j]
  if d<=4:
   for i in keep:
    if i in S or not np.any(np.any(A!=0,axis=1)&(L[:,i]!=0)):continue
    B=np.column_stack([A,L[:,i]])
    for m in range(2,6-d+1):
     for n in comps(6-m,d):groups['bond_plus_zero_net_edge']+=one(K,pattern(B),n+(m,),d)[j]
 ks=[k for k in range(-K,K+1) if k] if isinf else list(range(1,K))
 for a,b in [*it.combinations(low,2),*((a,b) for a in low for b,j in adj[a])]:
  S=sorted(set(i for q,i in adj[a])|set(i for q,i in adj[b]))
  if target not in S:continue
  Va=np.array([int(E[i][0]==a)-int(E[i][1]==a) for i in S]);Vb=np.array([int(E[i][0]==b)-int(E[i][1]==b) for i in S]);h,k=np.array(list(it.product(ks,repeat=2))).T;X=h[:,None]*Va+k[:,None]*Vb
  if isinf:X=X[np.all((X!=0)&(abs(X)<=K),axis=1)];val=icalc(pattern(L[:,S]),(1,)*6,X,X)
  else:X=X%K;X=X[np.all(X!=0,axis=1)];val=fcalc(K,pattern(L[:,S]),(1,)*6,X,X)
  groups['adjacent_two_stars' if b not in low else 'disjoint_two_stars']+=val[S.index(target)]
 if isinf:groups={k:v*SCALE for k,v in groups.items()}
 return {'mode':mode,'resolution':K,'edge':target,'endpoints':E[target],'endpoint_degrees':[len(adj[v]) for v in E[target]],'sixth':sum(groups.values()),**groups}
if __name__=='__main__':
 mode=sys.argv[1];K=int(sys.argv[2]);v=main(mode,K);(P/f'toe_20261215_sixth_edge39_{mode}{K}_results.json').write_text(json.dumps(v,indent=2)+'\n');print(v,flush=True)
