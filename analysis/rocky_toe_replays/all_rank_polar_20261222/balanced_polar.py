"""All-rank normalized exchange gap via dual-polar edge incidence.
Enumerated binary ranks2..4 and ternary rank3; theoretical proof in report."""
from pathlib import Path
import itertools,math,json,collections
import numpy as np
from scipy.sparse import coo_matrix,eye
from scipy.sparse.linalg import eigsh
ns={'__file__':__file__};exec(Path(__file__).with_name('polar_recursion.py').read_text().split('rows=[]')[0],ns)
binary,gb,count=ns['binary'],ns['gb'],ns['count']
def sparse(rows,cols,n,m):
 return coo_matrix((np.ones(len(rows),dtype=np.int64),(rows,cols)),shape=(n,m)).tocsr()
def test(m,q,levels,B):
 cells,frames,maxi=[list(map(set,levels[k])) for k in [m-2,m-1,m]]
 r=gb(m-1,1,q);d=gb(m,1,q);F=len(frames);M=len(maxi);C=len(cells)
 frows=[];mcols=[];cr=[];cc=[]
 for i,f in enumerate(frames):
  ms=[j for j,X in enumerate(maxi) if f<=X];assert len(ms)==2
  frows.extend([i,i]);mcols.extend(ms)
  cs=[j for j,u in enumerate(cells) if u<=f];assert len(cs)==r
  cr.extend([i]*r);cc.extend(cs)
 H=sparse(frows,mcols,F,M);Binc=sparse(cr,cc,F,C);S=Binc@Binc.T
 I=eye(F,dtype=np.int64,format='csr');J=eye(M,dtype=np.int64,format='csr')
 D=H.T@H-d*J;L=H@H.T-2*I;A=S-r*I-L
 assert np.all(np.asarray(A.sum(axis=1)).ravel()==r*q*q)
 E=A@H-q*H@(D-J);E.eliminate_zeros();assert E.nnz==0
 # Explicitly check local opposite-edge rule and independent collinear count
 ck=0
 for j,u in enumerate(cells):
  ids=[i for i,f in enumerate(frames) if u<=f]
  for i,k in itertools.combinations(ids,2):
   x=next(z for z in frames[i] if z not in u);y=next(z for z in frames[k] if z not in u)
   assert A[i,k]==int(bool(B(x,y)));ck+=1
 # verify the complete standard set of possible dual polar eigenvalues exactly
 ev=[gb(m-j,1,q) if m-j else 0 for j in range(m+1)]
 ev=[v-(gb(j,1,q) if j else 0) for j,v in enumerate(ev)]
 P=J.copy()
 for z in ev:P=P@(D-z*J);P.eliminate_zeros()
 assert P.nnz==0
 gap=1-math.sqrt(2*(r-1)/(r*(q+1)))
 vals=eigsh(S.astype(float),k=min(5,F-1),which='LA',return_eigenvectors=False)
 vals=np.sort(vals);expected=2*(q+1)*(r-1)
 assert abs(vals[-1]-r*(q+1)**2)<1e-7 and abs(vals[-2]-expected)<1e-7
 return {'q':q,'rank':m,'frames':F,'cells':C,'maximals':M,'checks':ck,'dual_eigenvalues':ev,'top_two_BBt':vals[-2:].tolist(),'exact_two_projector_gap':gap,'uniform_balanced_lower':(1-1/q**2)*gap}
rows=[]
for m in (2,3,4):
 L,Q,B=binary(m);rows.append(test(m,2,[sorted(x) for x in L],B))
# prime q=3,m=3 singular lines and planes by extension; projective representatives.
m=3;q=3
def canon(x):
 a=next((a for a in x if a),None)
 return None if a is None else tuple(v*pow(a,-1,q)%q for v in x)
Q=lambda x:sum(x[i]*x[m+i] for i in range(m))%q
B=lambda x,y:sum(x[i]*y[m+i]+y[i]*x[m+i] for i in range(m))%q
P=[x for x in itertools.product(range(q),repeat=2*m) if any(x) and next(a for a in x if a)==1 and Q(x)==0]
L=set()
for i,u in enumerate(P):
 for v in P[i+1:]:
  if B(u,v)==0:L.add(tuple(sorted([v]+[canon(tuple((a+t*b)%q for a,b in zip(u,v))) for t in range(q)])))
M=set()
for line in L:
 u,v=line[:2]
 for w in P:
  if w in line or B(u,w) or B(v,w):continue
  s=set(line)
  for a,b in itertools.product(range(q),repeat=2):s.add(canon(tuple((a*x+b*y+z)%q for x,y,z in zip(u,v,w))))
  M.add(tuple(sorted(s)))
assert len(M)==count(m,m,q)
rows.append(test(m,q,[[()],[(p,) for p in P],sorted(L),sorted(M)],B))
print(json.dumps({'checks':rows,'rank_uniform_gap_lower_at_q2':(1-1/4)*(1-math.sqrt(2/3)),'rank_uniform_two_projector_gap_formula':'1-sqrt(2(r-1)/(r(q+1)))'},indent=2))
