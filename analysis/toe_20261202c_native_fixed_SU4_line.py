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

from scipy.linalg import expm,eigvalsh
from scipy.sparse import lil_matrix,csr_matrix,kron
from itertools import combinations
rng=np.random.default_rng(93212)
S=g[0]@g[2];assert np.max(abs(S@S.conj()+np.eye(4)))<1e-12
assert max(np.max(abs(S@a.conj()@S.conj().T-a)) for a in g+[g5])<1e-12
pairs=list(combinations(range(4),2));J6=np.zeros((6,6))
for i,(a,b) in enumerate(pairs):
    c,d=sorted(set(range(4))-{a,b});p=[a,b,c,d];sg=(-1)**sum(p[x]>p[y] for x in range(4) for y in range(x+1,4))
    J6[pairs.index((c,d)),i]=sg
assert np.allclose(J6@J6,np.eye(6))
def w2(U):return np.array([[np.linalg.det(U[np.ix_(a,b)]) for b in pairs] for a in pairs])
def su4(scale):
    A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));A=(A+A.conj().T)/2;A-=np.trace(A)*np.eye(3)/3
    A*=scale/np.linalg.norm(A,2);p=rng.uniform(-scale,scale)
    U=np.zeros((4,4),complex);U[:3,:3]=expm(1j*A)*np.exp(1j*p);U[3,3]=np.exp(-3j*p);return U
links=np.array([su4(.001) for e in ed]);temporal=np.array([su4(.001) for v in range(80)])
assert np.linalg.norm(links[0]@links[1]-links[1]@links[0])>1e-8
def generator():
    A=su4(.05);return A
# small noncommuting SU3 generators acting on links 0 and 1.
A=np.zeros((4,4),complex);A[0,1]=A[1,0]=1
B=np.zeros((4,4),complex);B[0,0]=1;B[1,1]=-1
def group(a,b):
    V=links.copy();V[0]=expm(1j*a*A)@V[0];V[1]=expm(1j*b*B)@V[1];return V,temporal
def kernel(V,T,rep):
    dc=4 if rep in ('4','bar4') else 6
    f=(lambda u:u) if rep=='4' else (lambda u:u.conj()) if rep=='bar4' else w2
    H=np.kron(np.eye(80),np.kron(39.5*g5,np.eye(dc))).astype(complex)
    def sl(v):return slice(4*dc*v,4*dc*(v+1))
    for e,(a,b) in enumerate(ed):
        Q=np.kron(g5@(-10*np.eye(4)+sum(g[j]*J[e,j]/2 for j in range(3))),f(V[e]));H[sl(a),sl(b)]+=Q;H[sl(b),sl(a)]+=Q.conj().T
    for v in range(80):
        Q=np.kron(g5@(-np.eye(4)+g[3])/2,f(T[v]));H[sl(v),sl(v)]+=Q+Q.conj().T
    return H
# Check local representation reality on every link; full kernel conjugacy using
# tensor block transforms without expensive dense matrix-matrix products.
maxw=max(np.max(abs(J6@w2(u).conj()@J6.T-w2(u))) for u in np.concatenate([links,temporal]))
assert maxw<1e-12
def conjugate(H,K,dc):
    H=H.reshape(80,4*dc,80,4*dc)
    return np.einsum('ab,ibjc,dc->iajd',K,H.conj(),K.conj(),optimize=True).reshape(80*4*dc,-1)
frames=[];rows=[];maxconj=0.;maxreal=0.
# Test 4 loop frames, and 6's quaternionic kernel + gap at two corners.
for a,b in [(0,0),(.004,0),(.004,.004),(0,.004)]:
    V,T=group(a,b);H=kernel(V,T,'4');Hb=kernel(V,T,'bar4');K4=np.kron(S,np.eye(4))
    maxconj=max(maxconj,float(np.max(abs(conjugate(H,K4,4)-Hb))))
    ev,Q=eigh(H,check_finite=False);gap=float(min(abs(ev)));frame=Q[:,ev>0];frames.append(frame)
    row=dict(a=a,b=b,gap4=gap,rank4=frame.shape[1])
    if a==b:
        H6=kernel(V,T,'6');K6=np.kron(S,J6);assert np.max(abs(K6@K6.conj()+np.eye(24)))<1e-12
        maxreal=max(maxreal,float(np.max(abs(conjugate(H6,K6,6)-H6))))
        e=eigvalsh(H6,subset_by_index=[959,960],check_finite=False);assert e[0]<0<e[1];row['gap6']=float(min(abs(e)))
    rows.append(row);print('SU4',json.dumps(row),flush=True)
assert maxconj<1e-10 and maxreal<1e-10
hol=1+0j;holb=1+0j;over=1.
for i in range(4):
    M=frames[i].conj().T@frames[(i+1)%4];hol*=np.linalg.slogdet(M)[0];holb*=np.linalg.slogdet(M.conj())[0]
    over=min(over,float(svdvals(M)[-1]))
print('RESULT '+json.dumps(dict(rows=rows,wedge_real_residual=float(maxw),conjugate_kernel_residual=maxconj,quaternionic_kernel_residual=maxreal,phase4=float(np.angle(hol)),phase_bar4=float(np.angle(holb)),combined_phase=float(np.angle(hol*holb)),min_overlap=over,scope='Native one-cell SU4-fixed-direction subgroup S(U3xU1) with noncommuting color links. 4/bar4 charge-conjugation and real 6 quaternionic structure. Bar4 frames are exact conjugates, not independent eigenvectors; two gap samples for 6, four for 4. Not generic full SM determinant line.')),flush=True)
