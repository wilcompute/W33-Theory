import os,json,math
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.sparse.csgraph import connected_components,dijkstra
from scipy.sparse.linalg import cg
p=Path(os.environ.get('FIBRE_SOURCE',str(Path(__file__).parent.parent/'polar_fugacity_arithmetic_20261222'/'augmented_hodge.py')))
if not p.exists(): p=Path('/tmp/rocky_ab/augmented_hodge.py')
ns={'__file__':str(p.resolve())};exec(p.read_text().split('# Sparse numerical')[0],ns)
N=ns['nv']; B1=ns['B1']; L=(B1@B1.T).astype(float).tocsr()
A=(-L.copy()).tolil();A.setdiag(0);A=A.tocsr();A.eliminate_zeros()
d=np.asarray(A.sum(axis=1)).ravel();lo=np.flatnonzero(d==4)
ncomp,lab=connected_components(A[lo][:,lo],directed=False)
blocks=[lo[lab==i] for i in range(ncomp)]
assert ncomp==1575 and all(len(x)==15 for x in blocks)
chosen=[0];Ds=[]
for _ in range(2):
 ds=dijkstra(A,directed=False,indices=blocks[chosen[-1]],unweighted=True).min(axis=0)
 Ds.append(ds);bds=[min(min(x[block]) for x in Ds) for block in blocks]
 chosen.append(max((i for i in range(ncomp) if i not in chosen),key=lambda i:(bds[i],-i)))
assert chosen==[0,7,16]
sel=[blocks[i] for i in chosen];ret=np.ones(N,bool);ret[np.concatenate(sel)]=False
nres,_=connected_components(A[ret][:,ret],directed=False);assert nres==1
qs=[]
for block in sel:
 v=np.full(N,-1/N);v[block]+=1/len(block);qs.append(v)
qs=np.array(qs);xs=[];residual=[]
for q in qs:
 x,err=cg(L,q,rtol=1e-12,atol=1e-14,maxiter=3000);assert err==0
 x-=x.mean();residual.append(float(np.linalg.norm(L@x-q)));xs.append(x)
G=qs@np.array(xs).T
B=ns['B']; C=ns['C']; assert [C[i] for i in chosen]==[{0,1,2,3},{0,1,32,33},{0,1,102,103}]
assert all(B(i,j)==1 for i,j in [(2,32),(2,102),(32,102)])
assert len({a^b^c^d for a in [0,1] for b in [0,2] for c in [0,32] for d in [0,102]})==16
m=[15]*3+[27315];g=math.gcd(*m);R=N//g;assert R==1824 and N//math.gcd(N,m[-1])==608
K=292;E=ns['ne'];steps=K*(3*N-2*len(m))+8*(N*K-1)
print(json.dumps(dict(N=N,blocks=ncomp,chosen=chosen,block_vertex_ids=[v.tolist() for v in sel],reservoir_size=int(ret.sum()),reservoir_components=nres,green=G.tolist(),residual=residual,analytic_error_bound=float(max(np.linalg.norm(q) for q in qs)*max(residual)/.15),green_ratio_to_diagonal=(N*G).tolist(),p_over_m_one_pct=np.sqrt(.01/(N*np.diag(G))).tolist(),residual_group=m+[R],global_residual_local_order_upper=3,global_residual_lower=608,native_activation=dict(K=K,gradient_upper=E/K**2,defect_upper=5,steps_upper=steps)),indent=2))
