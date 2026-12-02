"""Native seam winding via exact finite-rank stabilization, quadrature (not certified integers).
Run at repository root with baseline native dependencies."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
from pathlib import Path
import sys,subprocess,json,itertools
import numpy as np
from scipy.linalg import eigh,svdvals
ROOT=Path.cwd()
sys.path.insert(0,str(ROOT/'analysis'))
BASE='2c8a226249afc0228aacc9fe287b809311ec8fee'
from w33_pass11970_native_wilson_dirac import construction
from w33_pass11977_native_overlap import clifford
ed,vol,J,*_=construction();vol=np.asarray(vol,int);g,g5=clifford()
for mod in list(sys.modules.values()):
    f=getattr(mod,'__file__',None)
    if f and str(ROOT/'analysis').lower() in str(f).lower() and str(f).endswith('.py'):
        p=Path(f).relative_to(ROOT).as_posix()
        assert subprocess.check_output(['git','hash-object',p],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip(),p
p='data/w33_pass11956_local_electric_metric.json'
assert subprocess.check_output(['git','hash-object',p],text=True).strip()==subprocess.check_output(['git','rev-parse',BASE+':'+p],text=True).strip()



from scipy.linalg import eigh
from itertools import combinations
from collections import deque
rng=np.random.default_rng(22026)
weights=np.r_[-np.eye(5),[np.eye(5)[a]+np.eye(5)[b] for a,b in combinations(range(5),2)]]
C=np.array([[1,0,0,0,-1],[0,1,0,-1,0],[0,0,1,-1,0]])
charges=(weights@C.T).astype(int)
A=rng.normal(size=(len(ed)+80,3));A*=.3/np.max(abs(A))
S=np.array([g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))) for e in range(len(ed))])
T=g5@(-np.eye(4)+g[3])/2
adj=[[] for _ in range(80)]
for i,j in ed:adj[i].append(j);adj[j].append(i)
a,b=ed[0];dist=[100]*80;dist[a]=dist[b]=0;Q=deque([a,b])
while Q:
 i=Q.popleft()
 for j in adj[i]:
  if dist[j]>dist[i]+1:dist[j]=dist[i]+1;Q.append(j)
edges=[(i,j,S[e]) for e,(i,j) in enumerate(ed)]+[(i,i,T) for i in range(80)]
D=np.array([min(dist[i],dist[j]) for i,j,_ in edges]);F=np.zeros(len(edges));absF=np.zeros(len(edges));gaps=[]
# derivative in spectral basis, no dense dH needed
for c in charges:
 phase=np.exp(1j*(A@c));H=np.kron(np.eye(80),39.5*g5).astype(complex)
 for e,(i,j,M) in enumerate(edges):
  k=slice(4*i,4*i+4);l=slice(4*j,4*j+4);B=M*phase[e];H[k,l]+=B;H[l,k]+=B.conj().T
 ev,U=eigh(H,check_finite=False);p=ev>0;V=U[:,~p];W=U[:,p];gap=ev[p][None,:]-ev[~p][:,None];gaps.append(float(min(abs(ev))))
 def deriv(e):
  i,j,M=edges[e];k=slice(4*i,4*i+4);l=slice(4*j,4*j+4);B=1j*c[0]*M*phase[e]
  return (V[k].conj().T@B@W[l]+V[l].conj().T@B.conj().T@W[k])/gap
 X=deriv(0)
 for e in range(len(edges)):
  f=2*np.imag(np.vdot(X,deriv(e)));F[e]+=f;absF[e]+=abs(f)
rows=[]
for d in sorted(set(D)):
 v=F[D==d];a=absF[D==d];rows.append(dict(distance=int(d),count=len(v),rms=float(np.sqrt(np.mean(v*v))),max=float(max(abs(v))),individual_abs_max=float(max(a))))
# divergence of curvature on a gauge tangent: exact incidence of all spatial links
div=np.zeros(80)
for e,(i,j) in enumerate(ed):div[i]+=F[e];div[j]-=F[e]
print('RESULT '+json.dumps(dict(rows=rows,min_gap=min(gaps),edge_curvature=F.tolist(),divergence=div.tolist(),sum_divergence=float(sum(div)),scope='Actual native one-cell three-Cartan background, local edge-edge curvature for one generator, all 240 links. Short finite graph not asymptotic locality or nonabelian refinement.' )),flush=True)
