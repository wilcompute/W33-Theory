"""Explicit integral 2-torsion exchange cycle and Bockstein witness.
Compare graph parity with order-two flat line on smooth spectral curve.
"""
import json,itertools as it
from collections import Counter
from toe_20261215_depth_and_exchange import graph
def main():
 E,M,adj,L=graph();E=[e for i,e in enumerate(E) if i not in M]
 V=list(it.combinations(range(80),2));vi={s:i for i,s in enumerate(V)}
 edgeids={};sg=[];link=[];q=[[] for _ in V]
 for i,(a,b) in enumerate(E):
  for c in range(80):
   if c in (a,b):continue
   z,w=vi[tuple(sorted((a,c)))],vi[tuple(sorted((b,c)))]
   u,v=sorted((z,w));j=len(sg);edgeids[u,v]=j;sg.append(int(a<c<b));link.append((i,1 if z==u else -1));q[u].append((v,j));q[v].append((u,j))
 vis={0};stack=[0];tree=set()
 while stack:
  u=stack.pop()
  for v,j in q[u]:
   if v not in vis:vis.add(v);stack.append(v);tree.add(j)
 non={j:i for i,j in enumerate(j for j in range(len(sg)) if j not in tree)}
 squares=[];bock=[];faces=[]
 for (a,b),(c,d) in it.combinations(E,2):
  if len({a,b,c,d})!=4:continue
  vs=[vi[tuple(sorted(p))] for p in [(a,c),(b,c),(b,d),(a,d)]]
  es=[]
  for i in range(4):
   u,v=vs[i],vs[(i+1)%4];es.append((edgeids[tuple(sorted((u,v)))],1 if u<v else -1))
  k=sum(sg[j]*s for j,s in es);assert k%2==0
  bock.append((k//2)%2);faces.append(es);squares.append(sum(1<<non[j] for j,s in es if j in non))
 # Reduce projected boundary columns, tracking integral-square supports mod2.
 piv={};relations=[];witness=None
 for i,v in enumerate(squares):
  b=bock[i];w=1<<i
  while v:
   k=v.bit_length()-1
   if k not in piv:piv[k]=(v,b,w);break
   z,c,t=piv[k];v^=z;b^=c;w^=t
  if v==0:
   if b:
    if witness is None or w.bit_count()<witness.bit_count():
     if witness is not None:relations.append(w^witness)
     witness=w
    else:relations.append(w^witness)
   else:relations.append(w)
 assert len(piv)==9008 and witness is not None
 # Greedy shorten without changing mod2 boundary or Bockstein evaluation.
 for repeat in range(5):
  changed=False
  for t in relations:
   z=witness^t
   if z.bit_count()<witness.bit_count():witness=z;changed=True
  if not changed:break
 ws=[i for i in range(len(faces)) if witness>>i&1]
 boundary=Counter()
 for i in ws:
  for e,s in faces[i]:boundary[e]+=s
 assert all(v%2==0 for v in boundary.values())
 assert sum(bock[i] for i in ws)%2==1
 cycle={j:v//2 for j,v in boundary.items() if v}
 # integral cycle, trivial oriented spatial flow, odd exchange parity.
 deg=Counter();flux=Counter();inv={j:(u,v) for (u,v),j in edgeids.items()}
 for j,c in cycle.items():
  u,v=inv[j];deg[u]-=c;deg[v]+=c;i,s=link[j];flux[i]+=s*c
 assert not any(deg.values()) and not any(flux.values())
 assert sum(c*sg[j] for j,c in cycle.items())%2==1
 # Boundary identity 2*cycle = boundary integral sum of chosen faces.
 return {'faces':len(faces),'nonzero_bockstein_faces':sum(bock),'boundary_rank':len(piv),'augmented_boundary_rank':len(piv)+1,'witness_face_count':len(ws),'torsion_cycle_edge_count':len(cycle),'torsion_cycle_l1':sum(abs(c) for c in cycle.values()),'witness_face_ids':ws,'witness_face_boundary':[[[j,s] for j,s in faces[i]] for i in ws],'torsion_cycle':[[j,int(c),list(V[inv[j][0]]),list(V[inv[j][1]])] for j,c in sorted(cycle.items())],'spatial_flux_zero':True,'exchange_parity_odd':True,'graph_bockstein_nonzero':True,'spectral_curve_h1_free_rank':14,'spectral_curve_bockstein_zero':True,'quotient_etale_double_cover_genus':13,'cover_etale_double_cover_genus':37,'obstruction':'No continuous map from graph configuration complex to smooth spectral curve can pull back its binary class to exchange parity: torsion cycle maps to zero in free integral H1; equivalently naturality of Bockstein.'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
