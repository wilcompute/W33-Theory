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


# Full Cartan chiral determinant curvature, via analytic spectral derivatives.
from itertools import combinations
rng=np.random.default_rng(48312)
weights=np.r_[-np.eye(5),[np.eye(5)[a]+np.eye(5)[b] for a,b in combinations(range(5),2)]]
# Three primitive cocharacters covering all five coordinates (partition3+2)
C=np.array([[1,0,0,0,-1],[0,1,0,-1,0],[0,0,1,-1,0]])
q=(weights@C.T).astype(int)
assert not all(any(np.array_equal(-w,v) for v in q) for w in q)
# Random compact link coordinates in each Cartan direction.
S=np.array([g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))) for e in range(len(ed))])
T=g5@(-np.eye(4)+g[3])/2
rng=np.random.default_rng(22026)
A=rng.normal(size=(len(ed)+80,3));A/=np.max(abs(A))
# Spatial- and temporal-link tangent directions with all five coordinates.
v=rng.normal(size=A.shape);w=rng.normal(size=A.shape)
v/=np.max(abs(v));w/=np.max(abs(w))
def kernel(a,b,c):
    phase=np.exp(1j*(a@c));dv=b@c;dw=(w@c)
    H=np.kron(np.eye(80),39.5*g5).astype(complex);X=np.zeros_like(H);Y=X.copy()
    for e,(i,j) in enumerate(ed):
        k=slice(4*i,4*i+4);l=slice(4*j,4*j+4);M=S[e]*phase[e]
        for R,F in [(H,M),(X,1j*dv[e]*M),(Y,1j*dw[e]*M)]:R[k,l]+=F;R[l,k]+=F.conj().T
    for i in range(80):
        e=len(ed)+i;k=slice(4*i,4*i+4);M=T*phase[e]
        for R,F in [(H,M),(X,1j*dv[e]*M),(Y,1j*dw[e]*M)]:R[k,k]+=F+F.conj().T
    return H,X,Y
def evalcur(a,c):
    H,X,Y=kernel(a,v,c);ev,U=eigh(H,check_finite=False);p=ev>0
    ep=ev[p];em=ev[~p];Up=U[:,p];Um=U[:,~p]
    dx=(Um.conj().T@X@Up)/(ep[None,:]-em[:,None]);dy=(Um.conj().T@Y@Up)/(ep[None,:]-em[:,None])
    # F=-i Tr P[dP,dP]=2 Im Tr dx^*dy
    return float(2*np.imag(np.vdot(dx,dy))),float(min(abs(ev))),int(sum(p))
rows=[]
for scale in (0.,.01,.03,.1,.3,.5):
    vals=[evalcur(scale*A,c) for c in q]
    row=dict(scale=scale,curvature=sum(x[0] for x in vals),abs_individual=sum(abs(x[0]) for x in vals),gap=min(x[1] for x in vals),ranks=[x[2] for x in vals],components=[x[0] for x in vals])
    rows.append(row);print('CURV',json.dumps(row),flush=True)
# fixed-direction two-coordinate comparator (third direction disabled in background AND tangent).
q0=q.copy();q0[:,2]=0
vals=[evalcur(.3*A,c) for c in q0]
print('RESULT '+json.dumps(dict(rows=rows,pair_control=sum(x[0] for x in vals),pair_abs_individual=sum(abs(x[0]) for x in vals),charges=q.tolist(),scope='Native one-cell full 5bar+10 Cartan blocks, analytic Berry curvature at random nonuniform compact links with three primitive cocharacters. No full SM nonabelian measure or local counterterm.')),flush=True)
