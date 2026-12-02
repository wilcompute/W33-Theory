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
# Prove nonzero gap throughout each box with relative inverse bound.
def cover(m,om):
    H=H0+np.kron(np.eye(80),(41-np.cos(om)-m)*g5)
    D=np.kron(np.eye(80),L.conj().T)@H@np.kron(np.eye(80),V)
    G=np.linalg.inv(D)[np.ix_(ix,ix)]
    Fs=[];Bs=[]
    for v,w,F,B in blocks:
        i=slice(2*inds[v],2*inds[v]+2);j=slice(2*inds[w],2*inds[w]+2)
        f=np.zeros((dim,dim),complex);b=f.copy();f[i,j]=F;b[j,i]=B
        Fs.append(f@G);Bs.append(b@G)
    Fs=np.array(Fs);Bs=np.array(Bs)
    def batch(k,h):
        z=np.exp(1j*k)
        A=np.eye(dim)+np.einsum('ka,aij->kij',z-1,Fs)+np.einsum('ka,aij->kij',z.conj()-1,Bs)
        T=np.linalg.inv(A)
        # Uniform inverse-relative bound from spectral norm <= Frobenius.
        # ||A(center)^-1(A(k)-A(center))|| <= 2 sin(h/2) sum_a ||T F_a|| + ||T B_a||.
        rho=2*np.sin(h/2)*sum(np.linalg.norm(T@B,axis=(1,2)) for B in list(Fs)+list(Bs))
        return np.c_[rho,np.linalg.norm(T,axis=(1,2))]
    n=8;h=np.pi/n;coords=(np.arange(n)+.5)*2*np.pi/n-np.pi;centers=np.array(list(itertools.product(coords,repeat=3)))
    levels=[];maxrho=0.;invmax=0.
    for j in range(6):
        arr=np.concatenate([batch(centers[i:i+2048],h) for i in range(0,len(centers),2048)]);rho=arr[:,0]
        good=rho<.95
        if np.any(good):
            maxrho=max(maxrho,float(max(rho[good])));invmax=max(invmax,float(max(arr[good,1]/(1-rho[good]))))
        row=dict(depth=j,boxes=len(centers),accepted=int(sum(good)),max_accepted=float(max(rho[good])) if np.any(good) else None,largest_rho=float(max(rho)))
        levels.append(row);print('BOX',json.dumps(row),flush=True)
        if all(good):break
        h/=2
        offsets=np.array(list(itertools.product([-h,h],repeat=3)))
        centers=(centers[~good,None,:]+offsets[None,:,:]).reshape(-1,3)
        if len(centers)>500000:break
    Dinv=np.linalg.inv(D);Xbound=2*sum(np.linalg.norm(F,2)+np.linalg.norm(B,2) for _,_,F,B in blocks)
    fullinv=np.linalg.norm(Dinv,2)+np.linalg.norm(Dinv[:,ix],2)*np.linalg.norm(Dinv[ix,:],2)*invmax*Xbound
    return dict(mass=m,omega=om,complete=bool(all(good)),max_relative_bound=maxrho,reduced_inverse_upper=invmax,full_gap_lower=1/fullinv,levels=levels)
out=[cover(1.5,0.)]
assert all(x['complete'] for x in out)
print('RESULT '+json.dumps(dict(rows=out,pi_seam=dict(analytic_gap_lower=.5,reason='Positive Hermitian part in gamma5-adapted offdiagonal basis r L(k)+0.5 I; anti-Hermitian kinetic. Linear homotopy to identity via accretivity.'),scope='Conditional analytic Neumann boxes with numerical inverse/norm evaluation; no outward rounding, no certified winding integral.')),flush=True)
