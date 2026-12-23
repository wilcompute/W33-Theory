"""Retain all E8 flag/triangle/reference star edges while filling actual incidence loops."""
from pathlib import Path
import itertools,json,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
ns={'__file__':__file__};exec(Path(__file__).with_name('native_gauge_complex.py').read_text().split('# Base bipartite')[0],ns)
P,C,F,PC,CF,PF,B=[ns[k] for k in ('P','C','F','PC','CF','PF','B')]
nf,nc,np_=len(F),len(C),len(P)
# frame vertices, cell vertices, point vertices, flag subdivision vertices, triangle centers
frame=0;cell=nf;point=cell+nc;flag=point+np_;tri=flag+9*nc
flags={};edges=[];faces=[];Tcount=0
for c,U in enumerate(C):
 fs=[i for i,f in enumerate(F) if U<=f];assert len(fs)==9
 ids=[flag+9*c+i for i in range(9)]
 for f,i in zip(fs,ids):flags[f,c]=i;edges.extend([(frame+f,i),(cell+c,i)])
 q=[next(v for v in F[f] if v not in U) for f in fs]
 local=[v for v in itertools.combinations(range(9),3) if all(B(q[i],q[j]) for i,j in itertools.combinations(v,2))]
 assert len(local)==6
 for t in local:
  j=tri+Tcount;Tcount+=1;edges.append((cell+c,j))
  for i in t:edges.append((ids[i],j));faces.append((cell+c,ids[i],j))
for c,ps in enumerate(PC):
 for p in ps:edges.append((point+p,cell+c))
for f,ps in enumerate(PF):
 for p in ps:edges.append((point+p,frame+f))
 for c in CF[f]:
  x=flags[f,c]
  for p in PC[c]:faces.append((point+p,cell+c,x,frame+f))
nv=tri+Tcount;ne=len(edges);nf2=len(faces)
assert (nv,ne,nf2)==(27360,85050,70875)
idx={tuple(sorted(e)):i for i,e in enumerate(edges)};assert len(idx)==ne
rows=[];cols=[];vals=[]
for i,(u,v) in enumerate(edges):rows.extend([u,v]);cols.extend([i,i]);vals.extend([-1,1])
B1=coo_matrix((np.array(vals,dtype=np.int64),(rows,cols)),shape=(nv,ne)).tocsr()
rows=[];cols=[];vals=[]
for j,vs in enumerate(faces):
 for a,b in zip(vs,vs[1:]+vs[:1]):
  i=idx[tuple(sorted((a,b)))];rows.append(i);cols.append(j);vals.append(1 if edges[i]==(a,b) else -1)
B2=coo_matrix((np.array(vals,dtype=np.int64),(rows,cols)),shape=(ne,nf2)).tocsr()
assert (B1@B2).nnz==0
# Sparse numerical smallest modes; exact b1=0 from elementary collapse + base rank.
L0=(B1@B1.T).astype(float);L1=(B1.T@B1+B2@B2.T).astype(float)
e0=np.sort(eigsh(L0,k=3,which='SA',return_eigenvectors=False,tol=1e-9,ncv=100))
e1=np.sort(eigsh(L1,k=3,which='SA',return_eigenvectors=False,tol=1e-8,ncv=100))
assert abs(e0[0])<1e-8 and e1[0]>0
# Noncompact Maxwell static Green potential bound for a localized fiber source.
# 0-mode coupling scales by 1/sqrt(nv), the square-residue by 1/nv;
# massive mode resolvent entry magnitude <= lambda_min^-1*(6/(6+lambda_min))^ManhattanDistance.
lam=float(e0[1]);bounds=[]
for R in (10,20,40,80,160):
 bounds.append({'Manhattan_separation':R,'massive_Green_bound_at_numeric_gap':(1-1/nv)/lam*(6/(6+lam))**R})
print(json.dumps({'vertices':nv,'edges':ne,'faces':nf2,'chain_square_zero':True,'Hodge0_low':e0.tolist(),'Hodge1_low':e1.tolist(),'zero_mode_charge_factor':1/np.sqrt(nv),'zero_mode_pole_weight':1/nv,'massive_static_bounds':bounds},indent=2))
