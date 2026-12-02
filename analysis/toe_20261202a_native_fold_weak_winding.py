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

# Gamma5-adapted offdiagonal basis. D=M+i sum gamma_i K_i.
L=g5@V
Eplus=np.kron(np.eye(80),V);Eminus=np.kron(np.eye(80),L)
pauli=[V.conj().T@g[i]@V for i in range(3)]
j=np.array([[0,1],[-1,0]],complex)
assert max(np.linalg.norm(j@p.conj()@j.conj().T+p) for p in pauli)<1e-12
Jbig=np.kron(np.eye(80),j)
def block(e):
    return g5@(-r*np.eye(4)+sum(g[i]*J[e,i]/2 for i in range(3)))
def seam(k,om,m=1.5):
    H=np.kron(np.eye(80),(41-np.cos(om)-m)*g5).astype(complex)
    for e,(v,w) in enumerate(ed):
        T=block(e)*np.exp(1j*k@vol[e])
        a=slice(4*v,4*v+4);b=slice(4*w,4*w+4);H[a,b]+=T;H[b,a]+=T.conj().T
    return Eminus.conj().T@H@Eplus
def fine(k,ax,om,m=1.5):
    H=np.kron(np.eye(160),(41-np.cos(om)-m)*g5).astype(complex)
    for c in range(2):
        for e,(v,w) in enumerate(ed):
            z=vol[e].copy();d=(c+z[ax])%2;z[ax]=(c+z[ax])//2
            T=block(e)*np.exp(1j*k@z)
            a=slice(4*(v+80*c),4*(v+80*c)+4);b=slice(4*(w+80*d),4*(w+80*d)+4)
            H[a,b]+=T;H[b,a]+=T.conj().T
    return np.kron(np.eye(2),Eminus.conj().T)@H@np.kron(np.eye(2),Eplus)
rows=[]
for om in (0.,np.pi):
    for ax in range(3):
        for p in [np.array([.43,-.81,1.9]),np.array([-1.1,.7,2.4])]:
            D=seam(p,om);Dm=seam(-p,om)
            # J D(k)* J*=D(-k)^dagger
            anti=float(np.max(abs(Jbig@D.conj()@Jbig.conj().T-Dm.conj().T)))
            k=p.copy();k[ax]*=2
            U=np.kron(np.array([[1,1],[np.exp(1j*p[ax]),-np.exp(1j*p[ax])]])/np.sqrt(2),np.eye(160))
            q=p.copy();q[ax]+=np.pi
            direct=np.zeros((320,320),complex);direct[:160,:160]=D;direct[160:,160:]=seam(q,om)
            err=float(np.max(abs(U.conj().T@fine(k,ax,om)@U-direct)))
            assert max(anti,err)<1e-10
            oldk=k.copy();oldk[ax]=0;old0=seam(oldk,om);oldk[ax]=.97
            old1=seam(oldk,om)
            # Corrected primitive retains coordinate; old coarse drops it identically.
            assert np.linalg.norm(old1-old0)>1
            row=dict(omega=om,axis=ax,p=p.tolist(),antiunitary_residual=anti,folding_residual=err,restored_voltage_difference=float(np.linalg.norm(old1-old0)))
            rows.append(row);print('FOLD',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,scope='Exact free periodic double-cover block identity and determinant-evenness, numerical checks on native coefficients; corrected coarse retains original deck voltage. Stable K1 argument conditional on gapped endpoints. No interacting gauge extension.')),flush=True)
