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
r=10.;R=1j*g[3]@g5
ev,W=eigh(R);L=W[:,ev<0];V=W[:,ev>0]
vary=np.flatnonzero(np.any(vol,axis=1))
assert len(vary)==3 and np.array_equal(vol[vary],np.eye(3,dtype=int))
sites=sorted(set(int(v) for e in vary for v in ed[e]));inds={v:i for i,v in enumerate(sites)}
ix=np.array([2*v+j for v in sites for j in range(2)]);dim=len(ix)
# Offdiagonal block D=E_-^* H E_+, flattened q=polar(D).
H0=np.zeros((320,320),complex);blocks=[]
for e,(v,w) in enumerate(ed):
    T=g5@(-r*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3)))
    a=slice(4*v,4*v+4);b=slice(4*w,4*w+4)
    H0[a,b]+=T;H0[b,a]+=T.conj().T
    if e in vary:blocks.append((v,w,L.conj().T@T@V,L.conj().T@T.conj().T@V))


# Gauge-covariant finite-range rotation using an actual graph path to identify
# destination copies. Work in a Bloch cell, arbitrary independent color gauges.
from collections import deque
from scipy.linalg import eigvalsh
I=np.eye(2,dtype=complex);sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
rng=np.random.default_rng(882)
def SU2(scale):
    A=I.copy()
    for a,b in zip(rng.uniform(-scale,scale,3),sig):A=A@(np.cos(a)*I+1j*np.sin(a)*b)
    return A
def graphpath(w,v):
    adj=[[] for _ in range(80)]
    for e,(a,b) in enumerate(ed):
        if np.any(vol[e]):continue
        adj[a].append((int(b),e,1));adj[b].append((int(a),e,-1))
    todo=deque([w]);prev={w:None}
    while todo:
        a=todo.popleft()
        if a==v:break
        for b,e,d in adj[a]:
            if b not in prev:prev[b]=(a,e,d);todo.append(b)
    path=[];a=v
    while a!=w:
        b,e,d=prev[a];path.append((e,d));a=b
    return path[::-1]
def make(axis,k,omega,t,links,temporal):
    # links[c,e] row v,c -> column w,d. Refined positive chord crosses copies.
    H=np.zeros((1280,1280),complex)
    def sl(c,v):i=8*(80*c+v);return slice(i,i+8)
    for c in range(2):
        for v in range(80):
            B=np.kron((41-1.5)*g5,I)
            A=np.kron(g5@(-np.eye(4)+g[3])/2,temporal[c,v])*np.exp(1j*omega)
            H[sl(c,v),sl(c,v)]+=B+A+A.conj().T
    marked=vary[axis];v,w=map(int,ed[marked]);path=graphpath(w,v)
    T=I.copy()
    for e,d in path:T=T@(links[0,e] if d==1 else links[0,e].conj().T)
    T=T@links[0,marked]
    a=np.pi*t/2;R0=np.block([[np.cos(a)*I,np.sin(a)*T],[-np.sin(a)*T.conj().T,np.cos(a)*I]])
    assert np.linalg.norm(R0@R0.conj().T-np.eye(4))<1e-10
    V0=np.block([[np.zeros((2,2)),links[0,marked]],[np.exp(1j*k[axis])*links[1,marked],np.zeros((2,2))]])
    M=V0@R0
    for e,(v,w) in enumerate(ed):
        F=g5@(-r*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3)))
        if e==marked:
            for c in range(2):
                for d in range(2):
                    A=np.kron(F,M[2*c:2*c+2,2*d:2*d+2]);H[sl(c,v),sl(d,w)]+=A;H[sl(d,w),sl(c,v)]+=A.conj().T
        else:
            for c in range(2):
                A=np.kron(F,links[c,e])*np.exp(1j*k@vol[e]);H[sl(c,v),sl(c,w)]+=A;H[sl(c,w),sl(c,v)]+=A.conj().T
    return H,T,len(path)+1
rows=[]
for axis in range(3):
    k=np.array([.43,-.81,1.9]);om=.37;eps=1e-6
    links=np.array([[SU2(eps) for e in ed] for c in range(2)])
    times=np.array([[SU2(eps) for v in range(80)] for c in range(2)])
    G=np.array([[SU2(1.) for v in range(80)] for c in range(2)])
    Gl=np.empty_like(links)
    for c in range(2):
        for e,(v,w) in enumerate(ed):
            d=(c+int(vol[e,axis]))%2;Gl[c,e]=G[c,v]@links[c,e]@G[d,w].conj().T
    Gt=G@times@G.conj().transpose(0,1,3,2)
    GG=np.zeros((1280,1280),complex)
    for c in range(2):
        for v in range(80):
            i=8*(80*c+v);GG[i:i+8,i:i+8]=np.kron(np.eye(4),G[c,v])
    delta=max(max(np.linalg.norm(U-I,2) for U in links.reshape(-1,2,2)),max(np.linalg.norm(U-I,2) for U in times.reshape(-1,2,2)))
    reference=np.broadcast_to(I,links.shape);refT=np.broadcast_to(I,times.shape)
    for t in (0.,.43,1.):
        H,T,npath=make(axis,k,om,t,links,times);Hg,Tg,_=make(axis,k,om,t,Gl,Gt);H0,_,_=make(axis,k,om,t,reference,refT)
        v,w=map(int,ed[vary[axis]]);terr=float(np.linalg.norm(Tg-G[0,w]@T@G[1,w].conj().T))
        cov=float(np.max(abs(Hg-GG@H@GG.conj().T)))
        hop=max(np.linalg.norm(g5@(-r*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))),2) for e in range(len(ed)))
        # Bound using operator on doubled color copies at each original vertex.
        bound=(hop*(4+npath)+2)*delta
        diff=float(np.linalg.norm(H-H0,'fro')) # check spectral via Hermitian extreme eigenvalues
        ev=eigvalsh(H-H0,subset_by_index=[0,0],check_finite=False);ev2=eigvalsh(H-H0,subset_by_index=[1279,1279],check_finite=False)
        norm=float(max(abs(ev[0]),abs(ev2[0])))
        assert cov<1e-10 and terr<1e-10 and norm<=bound+1e-10
        ev=eigvalsh(H,subset_by_index=[639,640],check_finite=False);assert ev[0]<0<ev[1]
        row=dict(axis=axis,t=t,path_length=npath,link_radius=float(delta),bound=float(bound),actual_perturbation=norm,covariance_residual=cov,path_covariance_residual=terr,sample_gap=float(min(abs(ev))))
        rows.append(row);print('GAUGE',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,scope='Gauge-covariant path-dressed local deck rotation with arbitrary independent SU2 site gauge transformations; small independent SU2 links around free repeated reference. Conditional perturbation bound, not all admissible fields.')),flush=True)
