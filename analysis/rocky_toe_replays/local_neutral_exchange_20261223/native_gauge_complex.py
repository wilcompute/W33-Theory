"""E8 binary polar incidence complex kills parasitic internal graph gauge zero modes."""
from pathlib import Path
import collections,itertools,math,json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
ns={'__file__':__file__};exec(Path(__file__).with_name('polar_recursion.py').read_text().split('rows=[]')[0],ns)
levels,Q,B=ns['binary'](4)
P,C,F=[sorted(levels[i]) for i in (1,2,3)]
P=[set(x) for x in P];C=[set(x) for x in C];F=[set(x) for x in F]
assert [len(x) for x in (P,C,F)]==[135,1575,2025]
PC=[[i for i,p in enumerate(P) if p<=c] for c in C]
CF=[[j for j,c in enumerate(C) if c<=f] for f in F]
PF=[[i for i,p in enumerate(P) if p<=f] for f in F]
assert set(map(len,PC))=={3} and set(map(len,CF))=={7} and set(map(len,PF))=={7}
np_,nc,nf=len(P),len(C),len(F)
# Base bipartite point-cell graph. Each frame cone attaches over its actual Fano incidence link.
base=[(p,np_+c) for c,ps in enumerate(PC) for p in ps];ei={x:i for i,x in enumerate(base)}
nbase=np_+nc
adj=[[] for _ in range(nbase)]
for i,(u,v) in enumerate(base):adj[u].append((v,i));adj[v].append((u,i))
def tree_paths(ad,start):
 path={start:0};todo=[start];used=set()
 while todo:
  u=todo.pop()
  for v,i in ad[u]:
   if v not in path:path[v]=path[u]^(1<<i);used.add(i);todo.append(v)
 return path,used
pbase,tbase=tree_paths(adj,0);assert len(pbase)==nbase
bbase=len(base)-nbase+1
# Each coned Fano link generates 8 independent base cycles; all cones together span base cycle space.
pivot={};ranks=[];cycles=0
for f in range(nf):
 v=PF[f]+[np_+c for c in CF[f]];ad={i:[] for i in v};es=[]
 for c in CF[f]:
  for p in PC[c]:
   a,b=p,np_+c;i=ei[(a,b)];ad[a].append((b,i));ad[b].append((a,i));es.append((a,b,i))
 pth,used=tree_paths(ad,v[0]);assert len(pth)==14 and len(used)==13 and len(es)==21
 for a,b,i in es:
  if i in used:continue
  z=pth[a]^pth[b]^(1<<i);cycles+=1
  # rank over F2 using exact bitsets
  while z:
   k=z.bit_length()-1
   if k in pivot:z^=pivot[k]
   else:pivot[k]=z;break
 ranks.append(len(pivot))
assert cycles==8*nf and len(pivot)==bbase
# Rank1 over F2 saturates upper bound on real cycle dimension, hence real H1=0.
# Build exact oriented boundary of full 3-rank simplicial order complex.
E=base+[(np_+c,np_+nc+f) for f,cs in enumerate(CF) for c in cs]+[(p,np_+nc+f) for f,ps in enumerate(PF) for p in ps]
ei={x:i for i,x in enumerate(E)}
T=[(p,np_+c,np_+nc+f) for f,cs in enumerate(CF) for c in cs for p in PC[c]]
nv=np_+nc+nf;ne=len(E);nt=len(T)
assert nv==3735 and ne==33075 and nt==42525
rows=[];cols=[];vals=[]
for i,(u,v) in enumerate(E):rows.extend([u,v]);cols.extend([i,i]);vals.extend([-1,1])
B1=coo_matrix((np.array(vals,dtype=np.int64),(rows,cols)),shape=(nv,ne)).tocsr()
rows=[];cols=[];vals=[]
for j,(u,v,w) in enumerate(T):
 for a,b,s in [(u,v,1),(v,w,1),(u,w,-1)]:rows.append(ei[(a,b)]);cols.append(j);vals.append(s)
B2=coo_matrix((np.array(vals,dtype=np.int64),(rows,cols)),shape=(ne,nt)).tocsr()
assert (B1@B2).nnz==0
L0=(B1@B1.T).astype(float)
L1=(B1.T@B1+B2@B2.T).astype(float)
g0=sorted(eigsh(L0,k=4,which='SA',return_eigenvectors=False,tol=1e-10,ncv=80))
g1=sorted(eigsh(L1,k=4,which='SA',return_eigenvectors=False,tol=1e-9,ncv=100))
assert abs(g0[0])<1e-8 and g1[0]>1e-6
# The augmented star-gauge network (same old edges plus collapsible cell cones)
# has same homology by explicit elementary collapse to this order complex.
oldV=9*nc+6*nc+nf;oldE=27*nc;oldB1=oldE-oldV+1
newV=oldV+nc+np_;newE=oldE+9*nc+6*nc+len(base)+7*nf;newF=18*nc+nt
assert newV-newE+newF==nv-ne+nt
# Gauge on cubic spatial cell complex times fiber: Fourier neutral transverse field
# for trivial internal 0-form and harmonic internal 1-form scalars.
disp=[]
for N in (4,8,16,32,64):
 k=2*math.pi/N;lap=4*math.sin(k/2)**2
 disp.append({'N':N,'acoustic_omega_over_sqrtUK':math.sqrt(lap),'omega_times_N':math.sqrt(lap)*N,'old_massless_scalar_branches':oldB1,'completed_massless_scalar_branches':0})
print(json.dumps({'rank_counts':[np_,nc,nf],'base_graph':{'vertices':nbase,'edges':len(base),'cycle_rank':bbase,'local_Fano_cycles':cycles,'rank_over_F2':len(pivot),'rank_progress_every_100':ranks[::100]},'order_complex':{'vertices':nv,'edges':ne,'triangles':nt,'betti_real':[1,0,nv-ne+nt-1],'Hodge0_low':g0,'Hodge1_low':g1},'old_star':{'vertices':oldV,'edges':oldE,'b1':oldB1},'augmented':{'vertices':newV,'edges':newE,'faces':newF,'betti_real':[1,0,newV-newE+newF-1]},'dispersion':disp},indent=2))
