import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from scipy.linalg import eigh
# Gaussian two-band Chern-insulator comparator on periodic square lattice.
def run(L,m,R,eps):
    pts=[(x,y) for x in range(L) for y in range(L)]
    # Correlator C_{r,s} from negative-energy Bloch projectors.
    F=np.zeros((L*L, L*L),complex);blocks=[]
    sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1,-1])
    for j,(a,b) in enumerate(pts):
        kx,ky=2*np.pi*np.array([a,b])/L
        F[:,j]=np.exp(1j*np.array(pts)@np.array([kx,ky]))/L
        H=np.sin(kx)*sx+np.sin(ky)*sy+(m+np.cos(kx)+np.cos(ky))*sz
        e,U=eigh(H);blocks.append(U[:,0:1]@U[:,0:1].conj().T)
    # Only extract tripartition disk; assign angular wedges ABC counterclockwise.
    coords=np.array(pts)-L//2
    inds=np.where(np.sum(coords**2,axis=1)<=R*R)[0]
    ang=np.mod(np.arctan2(coords[inds,1],coords[inds,0])+.2,2*np.pi)
    label=np.floor(ang/(2*np.pi/3)).astype(int)
    FF=F[inds,:];C=np.einsum('rk,kab,sk->rasb',FF,np.array(blocks),FF.conj(),optimize=True).reshape(2*len(inds),-1)
    label=np.repeat(label,2)
    def indices(which):return np.flatnonzero(np.isin(label,which))
    def h(which):
        ix=indices(which);e,U=eigh(C[np.ix_(ix,ix)]);v=np.clip(e,eps,1-eps)
        M=np.zeros_like(C);M[np.ix_(ix,ix)]=(U*np.log((1-v)/v))@U.conj().T
        return M
    def ent(which):
        ix=indices(which);e=eigh(C[np.ix_(ix,ix)],eigvals_only=True);v=np.clip(e,1e-15,1-1e-15)
        return float(-sum(v*np.log(v)+(1-v)*np.log(1-v)))
    X=h([0,1]);Y=h([1,2]);J=float((1j*np.trace(C@(X@Y-Y@X))).real)
    cmi=ent([0,1])+ent([1,2])-ent([1])-ent([0,1,2])
    # arbitrary number-conserving basis change entirely inside B
    ix=indices([1]);rng=np.random.default_rng(20261202)
    U=np.eye(len(C),dtype=complex);Q,_=np.linalg.qr(rng.normal(size=(len(ix),len(ix)))+1j*rng.normal(size=(len(ix),len(ix))));U[np.ix_(ix,ix)]=Q
    C=U@C@U.conj().T;X=h([0,1]);Y=h([1,2]);JJ=float((1j*np.trace(C@(X@Y-Y@X))).real)
    return dict(L=L,m=m,R=R,clip=eps,J=J,J_after_B_unitary=JJ,cmi=cmi,stack8=8*J,sites=len(inds),phase_comparator='fermionic, not bosonic E8')
rows=[]
for L,R in [(12,3),(20,5),(28,7)]:
    for m in (-1.,1.,3.):
        row=run(L,m,R,1e-10);rows.append(row);print('MOD',json.dumps(row),flush=True)
print('RESULT '+json.dumps(dict(rows=rows,scope='Gaussian fermionic comparator. Finite disk angular partition, correlation matrix modular Hamiltonians, exact product additivity of J. Eight free fermion layers are not bosonic E8; no native chiral lattice realization.')),flush=True)
