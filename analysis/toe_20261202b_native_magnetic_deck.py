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


# Noncommuting magnetic translation algebra on two marked deck generators.
# Offdiagonal seam block with color representation of quotient cocharacter (q integer).
# Work in reduced endpoint matrices; exact determinant lemma.
def magnetic(Lmag,q,axis=0,omega=0.,k3=.23):
    d0=seam(np.zeros(3),omega);A=np.linalg.inv(d0);G=A[np.ix_(ix,ix)]
    Fs=[];Bs=[]
    for e in vary:
        v,w=ed[e];F=np.zeros((dim,dim),complex);B=F.copy()
        i=slice(2*inds[v],2*inds[v]+2);j=slice(2*inds[w],2*inds[w]+2)
        F[i,j]=L.conj().T@block(e)@V;B[j,i]=L.conj().T@block(e).conj().T@V
        Fs.append(F);Bs.append(B)
    I=np.eye(Lmag);U=np.roll(I,1,axis=0).astype(complex);Vmag=np.diag(np.exp(2j*np.pi*q*np.arange(Lmag)/Lmag))
    # U V U^* V^* = exp(-2pi i q/L) I.
    assert np.linalg.norm(U@Vmag@U.conj().T@Vmag.conj().T-np.exp(-2j*np.pi*q/Lmag)*I)<1e-10
    I2=np.eye(2*Lmag);GG=np.kron(I2,G)
    def delta(t):
        a=np.pi*t/2
        S=np.block([[-np.sin(a)*I,np.cos(a)*I],[np.cos(a)*U,np.sin(a)*U]])
        assert np.linalg.norm(S@S.conj().T-I2)<1e-10
        volt=[S,np.kron(np.eye(2),Vmag),np.exp(1j*k3)*I2]
        return sum(np.kron(volt[i]-I2,Fs[i])+np.kron(volt[i].conj().T-I2,Bs[i]) for i in range(3))
    # Delta(t)=C+sin(a) S+cos(a) T; solve coefficient identities.
    D0=delta(0.);D1=delta(1.);Dm=delta(.5)
    C=(Dm-(D0+D1)/np.sqrt(2))/(1-np.sqrt(2));Ss=(D1-C)@GG;Cc=(D0-C)@GG;M0=np.eye(len(GG))+C@GG
    assert np.max(abs(M0+np.sin(.17*np.pi/2)*Ss+np.cos(.17*np.pi/2)*Cc-(np.eye(len(GG))+delta(.17)@GG)))<1e-9
    centers=(np.arange(8)+.5)/8;h=1/16;accepted=[];levels=[];sample=1e9
    for depth in range(8):
        a=np.pi*centers/2;M=M0+np.sin(a)[:,None,None]*Ss+np.cos(a)[:,None,None]*Cc
        # SVD in batches, bound relative variation via inverse Frobenius of coefficients.
        inv=np.linalg.inv(M);s=np.linalg.svd(M,compute_uv=False)[:,-1];sample=min(sample,float(min(s)))
        rho=2*np.sin(np.pi*h/4)*(np.linalg.norm(inv@Ss,axis=(1,2))+np.linalg.norm(inv@Cc,axis=(1,2)))
        ok=rho<.9
        for i in np.flatnonzero(ok):accepted.append(float((1-rho[i])*s[i]))
        levels.append(dict(depth=depth,boxes=len(centers),accepted=int(sum(ok)),maxrho=float(max(rho))))
        if all(ok):break
        h/=2;centers=(centers[~ok,None]+np.array([-h,h])).ravel()
        if len(centers)>8192:break
    lower=min(accepted) if all(ok) else None
    # Coarse endpoint spectator uses -I along a, repeated Vmag along b, hence direct sum of frozen pi primitive.
    # Simultaneous local gauge frame change on endpoint space; full D transforms covariantly.
    rng=np.random.default_rng(782);p=np.exp(1j*rng.uniform(-np.pi,np.pi,len(GG)));Q=np.diag(p)
    M=M0+np.sin(.43*np.pi/2)*Ss+np.cos(.43*np.pi/2)*Cc
    Gg=Q@GG@Q.conj().T;Dg=Q@delta(.43)@Q.conj().T
    cov=float(np.max(abs(np.eye(len(GG))+Dg@Gg-Q@M@Q.conj().T)))
    row=dict(L=Lmag,charge=q,omega=omega,commutator_phase=float(-2*np.pi*q/Lmag),reduced_dim=len(GG),sample_min=sample,complete=bool(all(ok)),reduced_gap_lower=lower,levels=levels,covariance_residual=cov)
    print('MAG',json.dumps(row),flush=True);return row
rows=[]
for Lmag,q in [(3,0),(3,1),(3,2),(5,1),(7,1),(7,2)]:
    for om in (0.,np.pi):rows.append(magnetic(Lmag,q,omega=om))
print('RESULT '+json.dumps(dict(rows=rows,scope='Native finite magnetic translation representation with noncommuting deck generators; not arbitrary spatially varying gauge fields or 4D index. Numerical inverse norm cover, no interval rounding.')),flush=True)
