#!/usr/bin/env python3
"""Exact joint Heawood orientation / compact gauge tunnelling geometry."""
import itertools as it, json, math
from collections import Counter,deque
from functools import lru_cache
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh, solve
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
adj=[[] for _ in range(14)]
for u,v in edges:adj[u].append(v);adj[v].append(u)
seen={0};queue=[0];tree=set()
for u in queue:
 for v in adj[u]:
  if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
chords=[e for e in edges if e not in tree]; idx={e:i for i,e in enumerate(chords)}
darts=[(u,v) for u in range(14) for v in adj[u]];dindex={e:i for i,e in enumerate(darts)}
nexts=np.empty((2,42),int)
for i,(u,v) in enumerate(darts):
 j=adj[v].index(u)
 for bit in (0,1):nexts[bit,i]=dindex[(v,adj[v][(j+(1 if bit==0 else -1))%3])]
@lru_cache(None)
def faces(r):
 P=[nexts[(r>>v)&1,i] for i,(u,v) in enumerate(darts)]
 seen=set();out=[]
 for i in range(42):
  if i in seen:continue
  c=i; n=0; v=np.zeros(8,int)
  while c not in seen:
   seen.add(c);u,w=darts[c];n+=1;e=(min(u,w),max(u,w))
   if e in idx:v[idx[e]]+=1 if u<7 else -1
   c=P[c]
  out.append((n,tuple(v%3)))
 return tuple(out)
allf=np.array(list(it.product(range(3),repeat=8)));powers=3**np.arange(7,-1,-1)
def enc(v):return int(np.dot(np.asarray(v)%3,powers))
# physical electric link shifts in tree-gauge coordinates; Wilson cycle integral along chord + tree return
def treepath(u,v):
 q=[(u,[])];vis={u}
 for x,p in q:
  if x==v:return p
  for y in adj[x]:
   if y not in vis and tuple(sorted((x,y))) in tree:
    vis.add(y);q.append((y,p+[(x,y)]))
 raise ValueError
cycle_mat=np.zeros((8,21),int)
for i,(u,v) in enumerate(chords):
 for a,b in [(u,v)]+treepath(v,u):
  cycle_mat[i,edges.index((min(a,b),max(a,b)))]+=1 if a<7 else -1
dirs=np.r_[cycle_mat.T,-cycle_mat.T]%3
assert len(set(map(tuple,dirs)))==42
neigh=np.array([((allf+d)%3)@powers for d in dirs]).T
# shortest signed-link electric shifts in full gauge quotient
dist=np.full(6561,-1,np.int8);dist[0]=0;q=[0]
for f in q:
 for g in neigh[f]:
  if dist[g]<0:dist[g]=dist[f]+1;q.append(int(g))
assert len(q)==6561
flatR=[r for r in range(1<<14) if len(faces(r))==7 and all(n==6 for n,v in faces(r))]
ground=[]
for r in flatR:
 mat=np.array([v for n,v in faces(r)])
 for f in np.flatnonzero(np.all((allf@mat.T)%3==0,axis=1)):ground.append((r,int(f)))
assert len(ground)==144
G=set(ground);gidx={x:i for i,x in enumerate(ground)}
def deltaf(f,g):return enc(allf[g]-allf[f])
@lru_cache(None)
def targetdist(f):return dist[((allf-allf[f])%3)@powers]
def distance(a,b):return (a[0]^b[0]).bit_count(),int(targetdist(b[1])[a[1]])
def faceE(n,q,h=.5,D=1.):
 k=np.arange(n//2);return -float(np.sqrt(D*D+2*h*h+2*h*h*np.cos((2*np.pi*k+2*np.pi*q/3)/(n//2))).sum())
E0=7*faceE(6,0);etable={(n,q):faceE(n,q) for n in range(6,43,2) for q in range(3)}
@lru_cache(None)
def energy(r,f):
 val=sum(etable[n,int(np.dot(v,allf[f])%3)] for n,v in faces(r))-E0
 if abs(val)<1e-12:val=0.
 assert val>=0
 return val

def move(x):
 r,f=x
 for i in range(14):yield ((r^(1<<i),f),'r')
 for g in neigh[f]:yield ((r,int(g)),'f')

def components(pairs):
 Q=[set() for _ in ground]
 for i,j in pairs:Q[i].add(j);Q[j].add(i)
 seen=set();out=[]
 for i in range(len(Q)):
  if i in seen:continue
  q=[i];seen.add(i)
  for j in q:
   for k in Q[j]:
    if k not in seen:seen.add(k);q.append(k)
  out.append(q)
 return out

def main():
 hist=Counter();types=Counter();data={}
 for i,a in enumerate(ground):
  for j,b in enumerate(ground[:i]):
   dr,df=distance(a,b);hist[(dr,df)]+=1
   if dr:types[(dr,df,'both_zero' if a[1]==b[1]==0 else 'one_zero' if 0 in (a[1],b[1]) else 'nonzero')]+=1
 print('hist',hist,flush=True);print('types',types,flush=True)
 data['distance_histogram']={str(k):v for k,v in sorted(hist.items())}
 data['geometry_distance_flux_type']={str(k):v for k,v in sorted(types.items())}
 data['electric_distance_histogram']=dict(Counter(map(int,dist)))
 # characterize exact connectivity at allowed combined order thresholds
 data['components_by_order']={str(K):dict(Counter(map(len,components([(i,j) for i,a in enumerate(ground) for j,b in enumerate(ground[:i]) if sum(distance(a,b))<=K])))) for K in range(1,9)}
 print(data['components_by_order'],flush=True)
 # second-order energy shift; equal all ground states
 denomr=[];denomf=[]
 for a in ground:
  r=[energy(*b) for b,t in move(a) if t=='r'];f=[energy(*b) for b,t in move(a) if t=='f']
  assert min(r+f)>0;denomr.append(sum(1/x for x in r));denomf.append(sum(1/x for x in f))
 data['second_order']={'r_range':[min(denomr),max(denomr)],'f_range':[min(denomf),max(denomf)]}
 triv3=[]
 for a in ground:
  aa={x for x,t in move(a) if t=='f'}
  triv3.append(sum(int(any(y==a for y,tv in move(z) if tv=='f')) for x in aa for z,tu in move(x) if tu=='f' and z in aa))
 assert len(set(triv3))==1
 data['third_diagonal_closed_electric_histories']=triv3[0]
 # Irreducible fourth-order diagonal self energy; separate monomials.
 fourth=[]
 for a in ground:
  amps={}
  for x,t in move(a):
   for y,u in move(x):
    if y in G:continue
    k=(t=='r')+(u=='r')
    z=amps.setdefault(y,np.zeros(3));z[k]+=1/energy(*x)
  poly=np.zeros(5)
  for y,z in amps.items():poly+=np.convolve(z,z)/energy(*y)
  fourth.append(poly)
 fourth=np.array(fourth);nz=[i for i,a in enumerate(ground) if a[1]]; zz=[i for i,a in enumerate(ground) if not a[1]]
 data['fourth_irreducible_diagonal']={'zero_winding_ranges':[[float(x),float(y)] for x,y in zip(fourth[zz].min(0),fourth[zz].max(0))], 'nonzero_winding_ranges':[[float(x),float(y)] for x,y in zip(fourth[nz].min(0),fourth[nz].max(0))]}
 print('fourth',data['fourth_irreducible_diagonal'],flush=True)
 # shortest irreducible histories connecting any ground pair at total order<=K.
 # Recursive DP only visits paths reducing distance to fixed target and excludes intermediate ground.
 coeffs={};counts={}; matrices={}
 for K in range(1,9):
  # only calculate through first mixed transitions or small orders; later distance census complete
  if K>8:break
  for i,a in enumerate(ground):
   for j,b in enumerate(ground[:i]):
    dr,df=distance(a,b)
    if dr+df!=K:continue
    @lru_cache(None)
    def go(x):
     if x==b:return (1.,1)
     d=sum(distance(x,b));weight=0.;count=0
     r,f=x; rr=r^b[0]
     ys=[(r^(1<<i),f) for i in range(14) if rr>>i&1]
     if f!=b[1]:
      dd=targetdist(b[1]); ys += [(r,int(g)) for g in neigh[f] if dd[g]==dd[f]-1]
     for y in ys:
      if y==b: w,c=1.,1
      elif y in G:continue
      else:
       w,c=go(y);w/=energy(*y)
      weight+=w;count+=c
     return (weight,count)
    w,c=go(a)
    if c:
     coeffs.setdefault((dr,df),[]).append(w);counts.setdefault((dr,df),[]).append(c)
     M=matrices.setdefault((dr,df),np.zeros((len(ground),len(ground))));M[i,j]=M[j,i]=w
  print('order',K,'nonzero',[(k,len(v)) for k,v in counts.items()],flush=True)
 data['irreducible_shortest_coefficients']={str(k):dict(pairs=len(v),history_range=[min(counts[k]),max(counts[k])],coefficient_range=[min(v),max(v)]) for k,v in sorted(coeffs.items())}
 # Distinct leading processes may have different local orders; effective matrix diagnostic.
 for k,M in matrices.items():
  scale=float(np.max(M));ev=eigvalsh(M/scale);data.setdefault('leading_matrix_spectra',{})[str(k)]={'rank':int(np.count_nonzero(abs(ev)>1e-8)),'largest_eigenvalue':float(ev[-1]*scale),'components':dict(Counter(map(len,components(list(zip(*np.where(np.tril(M)!=0)))))))}
 # Symmetry action on all rotations: relabel points by every Fano incidence automorphism.
 autom=[]
 aset={frozenset(a):i for i,a in enumerate(A)}
 for p in it.permutations(range(7)):
  if all(frozenset(p[i] for i in a) in aset for a in A):
   autom.append(tuple(p)+tuple(7+aset[frozenset(p[i] for i in a)] for a in A))
 assert len(autom)==168
 def act(r,p):
  out=0
  for v in range(14):
   nv=p[v]; u=adj[v][0]; w=adj[v][1 if not (r>>v&1) else 2]
   seq=adj[nv]; d=(seq.index(p[w])-seq.index(p[u]))%3
   assert d in (1,2)
   if d==2:out|=1<<nv
  return out
 orb={act(flatR[0],p) for p in autom}; orb|={r^((1<<14)-1) for r in list(orb)}
 assert orb==set(flatR)
 data['geometric_symmetry']={'Fano_point_block_automorphisms':len(autom),'flat_orbit_with_global_orientation_reversal':len(orb)}
 # Each order3 winding block has degree6; verify its exact graph spectrum.
 M=matrices[(0,3)];adj3=(M!=0).astype(int);assert np.all(adj3.sum(1)==6)
 for c in components(list(zip(*np.where(np.tril(M)!=0)))):
  vv=eigvalsh(adj3[np.ix_(c,c)])
  assert np.max(abs(vv-np.array([-3,-3,0,0,0,0,0,0,6])))<1e-8
 data['order3_winding_block_spectrum']={'-3':2,'0':6,'6':1}
 data['static_ground_states']=len(ground)
 data['flat_rotation_systems']=flatR
 data['local_generators']={'vertex_flips':14,'electric_shifts':42}
 data['energy_reference']=E0
 data['joint_dimension']=2**14*3**8
 gap=energy(*next(move(ground[0]))[0]);data['one_step_gap']=gap
 data['dimensionless_shortest_coefficients']={str(k):[min(v)*gap**(sum(k)-1),max(v)*gap**(sum(k)-1)] for k,v in sorted(coeffs.items())}
 # Independent finite reciprocal two-endpoint corridor retaining all shortest mixed paths.
 i,j=next((i,j) for i,a in enumerate(ground) for j,b in enumerate(ground[:i]) if distance(a,b)==(6,2))
 a,b=ground[i],ground[j]; bits=[k for k in range(14) if (a[0]^b[0])>>k&1]
 ff=sorted(set([a[1],b[1]]+[int(x) for x in neigh[a[1]] if targetdist(b[1])[x]==1])); assert len(ff)==4
 rs=[a[0]^sum((1<<k) for k,t in zip(bits,v) if t) for v in it.product(range(2),repeat=6)]
 states=[a,b]+[x for x in it.product(rs,ff) if x not in (a,b)]
 assert len(states)==256 and sum(x in G for x in states)==2
 mp={x:k for k,x in enumerate(states)}
 M=np.zeros((256,256)); d=np.array([energy(*x) for x in states])
 for k,x in enumerate(states):
  for y,tt in move(x):
   if y in mp:M[k,mp[y]]+=1
 assert np.array_equal(M,M.T)
 pred=matrices[(6,2)][i,j]*gap**7
 rr=[]
 for eta in (.02,.01,.005):
  H=np.diag(d/gap)-eta*M; Q=H[2:,2:]; F=-H[:2,2:]@solve(Q,H[2:,:2],assume_a='pos')
  got=float(-F[0,1]/eta**8)
  rr.append(dict(eta=eta,normalized_coupling=got,relative_error=abs(got/pred-1)))
 assert rr[-1]['relative_error']<.05
 data['projected_mixed_corridor']={'states':len(states),'endpoints':[a,b],'leading_coefficient':pred,'feshbach_checks':rr}
 Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
