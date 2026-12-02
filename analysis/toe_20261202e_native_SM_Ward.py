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


from scipy.linalg import expm
from itertools import combinations
rng=np.random.default_rng(201226)
# S(U3 x U2) noncommuting spatial+temporal links, all five fundamental directions.
def gen():
    A=np.zeros((5,5),complex)
    for a,b in [(0,3),(3,5)]:
        Q=rng.normal(size=(b-a,b-a))+1j*rng.normal(size=(b-a,b-a));A[a:b,a:b]=(Q+Q.conj().T)/2
    A-=np.trace(A)*np.eye(5)/5
    return A/np.linalg.norm(A,2)
n=len(ed)+80;links=np.array([expm(1j*.08*gen()) for _ in range(n)]);tangent=np.array([gen() for _ in range(n)])
G=gen();site=7
pairs=list(combinations(range(5),2))
# block subspaces of 5bar+10, independent small eigensolves.
blocks=[('bar5',[(i,) for i in range(3)]),('bar5',[(i,) for i in range(3,5)]),('10',[(i,j) for i,j in pairs if j<3]),('10',[(i,j) for i,j in pairs if i<3<=j]),('10',[(3,4)])]
def rep(U,typ,inds):
    if typ=='bar5':return U.conj()[np.ix_([i[0] for i in inds],[i[0] for i in inds])]
    return np.array([[np.linalg.det(U[np.ix_(a,b)]) for b in inds] for a in inds])
def dr(U,V,typ,inds):
    if typ=='bar5':return V.conj()[np.ix_([i[0] for i in inds],[i[0] for i in inds])]
    return np.array([[V[a[0],b[0]]*U[a[1],b[1]]+U[a[0],b[0]]*V[a[1],b[1]]-V[a[0],b[1]]*U[a[1],b[0]]-U[a[0],b[1]]*V[a[1],b[0]] for b in inds] for a in inds])
rows=[]
for typ,inds in blocks:
    d=len(inds);I=np.eye(d);gr=dr(np.eye(5),1j*G,typ,inds)/1j
    H=np.kron(np.eye(80),np.kron(39.5*g5,I)).astype(complex);X=np.zeros_like(H);Y=X.copy();K=X.copy()
    def sl(v):return slice(4*d*v,4*d*(v+1))
    K[sl(site),sl(site)]=np.kron(np.eye(4),gr)
    def add(e,a,b,S):
        U=links[e];V=1j*tangent[e]@U;W=1j*((G@U if a==site else 0*U)-(U@G if b==site else 0*U))
        for M,L in [(H,rep(U,typ,inds)),(X,dr(U,V,typ,inds)),(Y,dr(U,W,typ,inds))]:
            Q=np.kron(S,L);M[sl(a),sl(b)]+=Q;M[sl(b),sl(a)]+=Q.conj().T
    for e,(a,b) in enumerate(ed):add(e,a,b,g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))))
    for i in range(80):add(len(ed)+i,i,i,g5@(-np.eye(4)+g[3])/2)
    gauge_res=float(np.max(abs(Y-1j*(K@H-H@K))))
    ev,U=eigh(H,check_finite=False);p=ev>0;Up=U[:,p];Um=U[:,~p];gap=ev[p][None,:]-ev[~p][:,None]
    dx=(Um.conj().T@X@Up)/gap;dy=(Um.conj().T@Y@Up)/gap;kg=Um.conj().T@K@Up
    F=float(2*np.imag(np.vdot(dx,dy)));ward=float(2*np.real(np.vdot(kg,dx)))
    row=dict(rep=typ,dimension=d,gap=float(min(abs(ev))),curvature=F,moment_derivative=ward,residual=abs(F-ward),gauge_kernel_residual=gauge_res,projector_moment=float(np.trace(Up.conj().T@K@Up).real))
    rows.append(row);print('WARD',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,total_curvature=sum(r['curvature'] for r in rows),total_moment_derivative=sum(r['moment_derivative'] for r in rows),max_residual=max(r['residual'] for r in rows),noncommuting_link_norm=float(np.linalg.norm(links[0]@links[1]-links[1]@links[0])),scope='Actual native one-cell 5bar+10 noncommuting SM quotient gauge links, one local gauge tangent and one independent tangent, exact Ward curvature identity numerically checked. Not four-dimensional refinement or local current.')),flush=True)
