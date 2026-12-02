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


def cover(ax):
    d0=seam(np.zeros(3),0.,0.);Fs=[];Bs=[]
    for a,e in enumerate(vary):
        v,w=ed[e];F=np.zeros_like(d0);B=F.copy()
        F[2*v:2*v+2,2*w:2*w+2]=L.conj().T@block(e)@V
        B[2*w:2*w+2,2*v:2*v+2]=L.conj().T@block(e).conj().T@V
        Fs.append(F);Bs.append(B)
    ds=d0-2*(Fs[ax]+Bs[ax]);ids=[i for i in range(3) if i!=ax]
    vv=sorted(set(int(v) for a in ids for v in ed[vary[a]]));ii=np.array([2*v+j for v in vv for j in range(2)])
    F=np.array([Fs[a][np.ix_(ii,ii)] for a in ids]);B=np.array([Bs[a][np.ix_(ii,ii)] for a in ids])
    # Chord endpoints are mutually disjoint. Norm of phase perturbation is
    # max of norms of individual offdiagonal blocks, not sum.
    hop=max(np.linalg.norm(x,2) for x in list(F)+list(B))
    def eval_group(m,k):
        A=np.linalg.inv(ds-m*np.eye(160));G=A[np.ix_(ii,ii)];LL=A[:,ii];RR=A[ii,:]
        LL2=LL.conj().T@LL;RR2=RR@RR.conj().T;cross=RR@A.conj().T@LL
        z=np.exp(1j*k);X=np.einsum('ka,aij->kij',z-1,F)+np.einsum('ka,aij->kij',z.conj()-1,B)
        T=np.linalg.inv(np.eye(len(ii))+X@G);Y=T@X
        # Frobenius of full Woodbury inverse and its columns at voltage endpoints.
        full2=np.linalg.norm(A,'fro')**2-2*np.trace(cross@Y,axis1=-2,axis2=-1).real+np.trace(Y.conj().transpose(0,2,1)@LL2@Y@RR2,axis1=-2,axis2=-1).real
        cols2=np.trace(T.conj().transpose(0,2,1)@LL2@T,axis1=-2,axis2=-1).real
        assert min(full2)>0 and min(cols2)>0
        return np.sqrt(full2),np.sqrt(cols2)
    N=8;h=np.pi/N;hm=1/N
    coords=(np.arange(N)+.5)*2*np.pi/N-np.pi;ms=-.5+(np.arange(N)+.5)*2/N
    centers=np.array(list(itertools.product(ms,coords,coords)));levels=[];lb=1e9
    for depth in range(6):
        fm=np.zeros(len(centers));fc=fm.copy()
        for m in np.unique(centers[:,0]):
            inds=np.where(centers[:,0]==m)[0]
            for off in range(0,len(inds),4096):
                sel=inds[off:off+4096];fm[sel],fc[sel]=eval_group(m,centers[sel,1:])
        rho=hm*fm+2*np.sin(h/2)*hop*fc
        good=rho<.85
        if any(good):lb=min(lb,float(min((1-rho[good])/fm[good])))
        levels.append(dict(depth=depth,boxes=len(centers),accepted=int(sum(good)),maxrho=float(max(rho)),accepted_lower=lb))
        print('COVER',ax,levels[-1],flush=True)
        if all(good):break
        h/=2;hm/=2
        offsets=np.array(list(itertools.product([-hm,hm],[-h,h],[-h,h])))
        centers=(centers[~good,None,:]+offsets[None,:,:]).reshape(-1,3)
        if len(centers)>600000:break
    return dict(axis=ax,complete=bool(all(good)),lower=lb,levels=levels,hop_norm=float(hop))
out=[cover(a) for a in range(3)]
assert all(x['complete'] for x in out)
print('RESULT '+json.dumps(dict(rows=out,scope='Continuous mass and two-momentum spectator seam cover, analytic norm inequalities with numerical inverses and no outward rounding.')),flush=True)
