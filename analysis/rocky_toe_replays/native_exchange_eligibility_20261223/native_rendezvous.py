"""Exhaustive mutual-pointer schedules of the actual Csaszar vertex links.
Forward exchanges increment both local cyclic pointers."""
import numpy as np, json
from pathlib import Path
from collections import Counter,deque
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
n=7;d=6;N=d**n
powers=d**np.arange(n);states=np.arange(N,dtype=np.int64)
ptr=((states[:,None]//powers)%d).astype(np.int8)
ed=[(i,j) for i in range(n) for j in range(i+1,n)]
def analyse(orders,full=True):
 inv=[{v:k for k,v in enumerate(a)} for a in orders]
 src=[];dst=[];lab=[];out=np.zeros(N,np.int8)
 for t,(i,j) in enumerate(ed):
  a=inv[i][j];b=inv[j][i]
  idx=np.flatnonzero((ptr[:,i]==a)&(ptr[:,j]==b))
  y=idx+powers[i]*(1 if a<5 else -5)+powers[j]*(1 if b<5 else -5)
  out[idx]+=1;src.extend(idx.tolist());dst.extend(y.tolist());lab.extend([t]*len(idx))
 src=np.array(src);dst=np.array(dst)
 G=csr_matrix((np.ones(len(src),dtype=np.int8),(src,dst)),shape=(N,N))
 R=G.T.tocsr()
 # Deadlock basin via reverse graph BFS, with exact distance and unique terminal verified.
 roots=np.flatnonzero(out==0);dist=np.full(N,-1,np.int32);dist[roots]=0
 terminal=np.full(N,-1,np.int32);terminal[roots]=roots
 q=deque(roots.tolist())
 while q:
  i=q.popleft()
  for j in R.indices[R.indptr[i]:R.indptr[i+1]]:
   if dist[j]<0:dist[j]=dist[i]+1;terminal[j]=terminal[i];q.append(int(j))
   else:assert dist[j]==dist[i]+1 and terminal[j]==terminal[i]
 assert np.all((dist[src]<0)==(dist[dst]<0))
 cnt=int(np.sum(dist<0));res={'deadlocks':len(roots),'nonterminating_states':cnt,'outdegree':dict(Counter(out.tolist())),'max_steps_to_deadlock':int(max(dist)),'distance_histogram':dict(Counter(dist[dist>=0].tolist()))}
 if cnt:
  inds=np.flatnonzero(dist<0);g=G[inds][:,inds]
  comps,labels=connected_components(g,directed=True,connection='strong')
  res['live_SCC_sizes']=dict(Counter(Counter(labels.tolist()).values()))
  # Minimum orbit via lexicographically first enabled event.
  u=int(inds[0]);seen={};path=[];step=[]
  while u not in seen:
   seen[u]=len(path);path.append(u)
   v=int(G.indices[G.indptr[u]])
   moved=np.flatnonzero(ptr[v]!=ptr[u]);assert len(moved)==2
   step.append(moved.tolist());u=v
  k=seen[u];res['witness_initial_pointers']=ptr[path[k]].tolist();res['witness_period']=len(path)-k;res['witness_events']=step[k:]
  counts=Counter(tuple(p) for p in step[k:]);assert len(counts)==21 and len(set(counts.values()))==1
 return res
native=[[(i+a)%7 for a in (1,3,2,6,4,5)] for i in range(7)]
# Common midpoint color ordering is an independent comparator (each vertex omits its own color).
mid=[sorted([j for j in range(7) if j!=i],key=lambda j: (4*(j+i))%7) for i in range(7)]
def flip(mask):
 return [row if not(mask>>i&1) else [row[0]]+row[:0:-1] for i,row in enumerate(native)]
out={'native_link':analyse(native),'common_matchings':analyse(mid),'face_reversal':analyse(flip(11)),'missing_triangle_reversal':analyse(flip(7))}
ori=json.loads(Path('orientation_rendezvous.json').read_text())
faces={frozenset((i,(i+a)%7,(i+3)%7)) for i in range(7) for a in (1,2)}
for r in ori:
 s=frozenset(i for i in range(7) if r['mask']>>i&1)
 if len(s)>3:s=frozenset(range(7))-s
 assert r['live']==(420 if s in faces else 196 if len(s)==3 else 0)
D={(i,j) for i in range(7) for j in range(7) if i!=j}
base=(1,3,2,6,4,5)
for r in ori:
 mask=r['mask'];todo=set(D);lengths=[]
 while todo:
  a,b=min(todo);l=0
  while (a,b) in todo:
   todo.remove((a,b));l+=1
   k=base.index((a-b)%7);c=(b+base[(k+(-1 if mask>>b&1 else 1))%6])%7
   a,b=b,c
  lengths.append(l)
 r['face_lengths']=sorted(lengths);r['genus']=(16-len(lengths))//2
 assert len(lengths)%2==0
Path('orientation_rendezvous_genus.json').write_text(json.dumps(ori,indent=2)+'\n')
out['all_orientation_cases']=len(ori)
out['total_live_orientation_pointer_pairs']=sum(x['live'] for x in ori)
print(json.dumps(out,indent=2))
