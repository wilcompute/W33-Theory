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

# A unitary deck interpolation S_t = diag(1,z) U_t, U_0=X, U_1=diag(-1,1)
# with U_t a real Hermitian involution; endpoint diag(-1,z).
# Rotate X to -Z. H_t is primitive H with z_a replaced by S_t.
def deck_test(ax,k,om,t):
    z=np.exp(1j*k[ax]);a=np.pi*t/2
    U=np.array([[-np.sin(a),np.cos(a)],[np.cos(a),np.sin(a)]],complex)
    S=np.diag([1,z])@U
    vals,P=np.linalg.eig(S);assert np.linalg.norm(S.conj().T@S-np.eye(2))<1e-12
    # Assemble full folded seam block directly using matrix-valued voltage.
    N=160;H=np.kron(np.eye(2),(41-np.cos(om)-1.5)*np.eye(N)).astype(complex)
    for e,(v,w) in enumerate(ed):
        F=L.conj().T@block(e)@V;B=L.conj().T@block(e).conj().T@V
        zz=vol[e].copy();p=np.exp(1j*k@zz) if not zz[ax] else np.exp(1j*(k@zz-k[ax]))
        S0=p*(S if zz[ax] else np.eye(2))
        for i in range(2):
            for j in range(2):
                H[160*i+2*v:160*i+2*v+2,160*j+2*w:160*j+2*w+2]+=S0[i,j]*F
                H[160*i+2*w:160*i+2*w+2,160*j+2*v:160*j+2*v+2]+=S0.conj().T[i,j]*B
    # unitary eigendecomposition via Schur (degeneracies allowed)
    from scipy.linalg import schur,block_diag
    D,P=schur(S,output='complex');Q=np.kron(P,np.eye(160));h=[]
    for zz in np.diag(D):
        kk=k.copy();kk[ax]=np.angle(zz);h.append(seam(kk,om))
    err=np.max(abs(Q.conj().T@H@Q-block_diag(*h)))
    assert err<1e-10
    if t==0:assert np.max(abs(H-fine(k,ax,om)))<1e-10
    if t==1:
        kk=k.copy();kk[ax]=np.pi
        assert np.max(abs(H-block_diag(seam(kk,om),seam(k,om))))<1e-10
    return float(err)
rows=[]
for ax in range(3):
    for om in (0.,np.pi):
        for t in (0.,.37,1.):
            rows.append(deck_test(ax,np.array([.43,-.81,1.9]),om,t))
print('DECK',max(rows),flush=True)
# Spectator gap mass scan at k_ax=pi. Use direct batched SVD of 160x160 only at samples.
# Adaptive Neumann bound via small matrix at each reference mass, refine m and two momenta.
# Since k_a frozen, Hermitian part >= r L_pi(k)-m, mass <= negative is trivial.
# Start with sampled direct singular gaps and use anisotropic local derivative norm bound.
def sampler(ax):
    # exact chiral block at zero phases, precompute nonzero edge phase matrices
    d0=seam(np.zeros(3),0.,0.)
    Fs=[];Bs=[]
    for a,e in enumerate(vary):
        v,w=ed[e];F=np.zeros_like(d0);B=F.copy()
        F[2*v:2*v+2,2*w:2*w+2]=L.conj().T@block(e)@V
        B[2*w:2*w+2,2*v:2*v+2]=L.conj().T@block(e).conj().T@V
        Fs.append(F);Bs.append(B)
    ds=d0-2*(Fs[ax]+Bs[ax]);ids=[i for i in range(3) if i!=ax]
    # At fixed mass use exact determinant reduction on four endpoints; low rank inverse estimates.
    min_sample=1e9;arg=None;vals=[]
    for m in np.linspace(-.5,1.5,17):
        D=ds-m*np.eye(160);inv=np.linalg.inv(D)
        vv=sorted(set(int(v) for a in ids for v in ed[vary[a]]));ii=np.array([2*v+j for v in vv for j in range(2)])
        G=inv[np.ix_(ii,ii)];F=np.array([Fs[a][np.ix_(ii,ii)] for a in ids]);B=np.array([Bs[a][np.ix_(ii,ii)] for a in ids])
        k=np.array(list(itertools.product(np.linspace(-np.pi,np.pi,33),repeat=2)))
        z=np.exp(1j*k);X=np.einsum('ka,aij->kij',z-1,F)+np.einsum('ka,aij->kij',z.conj()-1,B)
        A=np.eye(len(ii))+X@G;s=np.linalg.svd(A,compute_uv=False)[:,-1]
        j=int(np.argmin(s))
        # compute true gap at worst reduced location
        kk=np.zeros(3);kk[ax]=np.pi;kk[ids]=k[j];gg=float(svdvals(seam(kk,0.,m))[-1])
        vals.append(dict(mass=float(m),reduced_min=float(s[j]),true_gap_at_min=gg,k=kk.tolist()))
        if gg<min_sample:min_sample=gg;arg=kk.tolist()+[float(m)]
    print('SPECTATOR',ax,min_sample,arg,flush=True)
    return dict(axis=ax,min_selected_gap=min_sample,rows=vals)
out=[sampler(a) for a in range(3)]
print('RESULT '+json.dumps(dict(deck_max_residual=max(rows),spectator=out,scope='Explicit unitary deck homotopy exact for translation invariant primitive with repeated links and full free gap. Frozen pi spectator mass scan only; not uniform certificate or arbitrary noncommuting gauge.')),flush=True)
