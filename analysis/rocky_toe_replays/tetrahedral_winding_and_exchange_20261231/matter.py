"""Exact affine three-fermion code interacting controls and loss-body hierarchy."""
import itertools,json
from pathlib import Path
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csr_matrix,kron
from scipy.sparse.linalg import expm_multiply
def err(x):return float(np.max(abs(x)))
def ck(x,t=2e-10):assert err(x)<t,err(x)
pts=list(itertools.product(range(3),repeat=2));ix={p:i for i,p in enumerate(pts)}
dirs=[p for p in pts if any(p) and next(z for z in p if z)!=2]
b={n:list(itertools.combinations(range(9),n)) for n in (2,3)}
ib={n:{x:i for i,x in enumerate(b[n])} for n in b}
C=np.zeros((84,4))
for j,d in enumerate(dirs):
    unseen=set(range(9))
    while unseen:
        p=pts[min(unseen)];a=[ix[tuple((p[i]+k*d[i])%3 for i in range(2))] for k in range(3)]
        s=(-1)**sum(a[i]>a[j] for i in range(3) for j in range(i+1,3))
        C[ib[3][tuple(sorted(a))],j]=s/np.sqrt(3);unseen.difference_update(a)
A=np.zeros((9,36,84))
for j,a in enumerate(b[3]):
    for k,x in enumerate(a):A[x,ib[2][a[:k]+a[k+1:]],j]=(-1)**k
D=np.concatenate([np.sqrt(3)*a@C for a in A],axis=1)
ck(D.T@D-np.eye(36));ck(D@D.T-np.eye(36))
P=C@C.T
def lift(H):return sum(a.T@H@a for a in A)
def pair(h):return D@np.kron(np.eye(9),h)@D.T
def make(h):return pair(h)/3,lift(pair(h))/3
# 16 independent Hermitian controls, plus arbitrary random pair terms for energy trace identity.
basis=[np.diag(np.eye(4)[i]) for i in range(4)]
for i,j in itertools.combinations(range(4),2):
    m=np.zeros((4,4));m[i,j]=1
    basis += [m+m.T,1j*(m-m.T)]
mx=0;pair_terms=[]
for h in basis:
    H2,H3=make(h);mx=max(mx,err(H3@C-C@h),err(D.T@H2@D-np.kron(np.eye(9),h)/3))
    pair_terms.append(int(np.count_nonzero(abs(H2)>1e-12)))
ck(mx)
rng=np.random.default_rng(813)
energy_res=0
for j in range(50):
    R=rng.normal(size=(36,36))+1j*rng.normal(size=(36,36));H=R+R.conj().T;J=lift(H)
    energy_res=max(energy_res,abs(np.trace(C.T@J@C)/4-np.trace(J)/84))
ck(energy_res)
# A sparse positive protecting parent explicitly built by affine phase and translations.
omega=np.exp(2j*np.pi/3)
def exterior(U,n):return np.array([[np.linalg.det(U[np.ix_(i,j)]) for j in b[n]] for i in b[n]])
parent=np.zeros((84,84),complex)
for i in range(2):
    p=[ix[tuple((x[j]+int(j==i))%3 for j in range(2))] for x in pts]
    for U in [np.eye(9)[:,p],np.diag([omega**x[i] for x in pts])]:
        V=exterior(U,3);parent+=2*np.eye(84)-V-V.conj().T
ck(parent@C)
w=np.linalg.eigvalsh(parent);assert sum(abs(w)<1e-8)==4
# exact transparent nontrivial controls with N-dependent compensation. 
X=basis[4];Z=np.diag([1,-1,0,0]);X2,X3=make(X);Z2,Z3=make(Z)
# fully independent pair controls exact 3->2 loss dynamics; syndrome-blind result for arbitrary time
times=[0,.12,.3,.55,.71,1.0];T=1.
err_et=0;err_pair=0
for tau in times:
    for a in A:
        trial=expm(-1j*(T-tau)*3*X2)@a@expm(-1j*tau*X3)@C
        target=a@C@expm(-1j*T*X)
        err_et=max(err_et,err(trial-target))
        bad=expm(-1j*(T-tau)*X2)@a@expm(-1j*tau*X3)@C
        err_pair=max(err_pair,err(bad-target))
ck(err_et)
# actual 2-cell interaction (84^2 and 36*84 sectors); rotate with local nontrivial controls,
# use orthogonal code and native pair matrices, no encoded-only assumption.
h=np.diag([1,-1,1,-1]);k=np.diag([1,1,-1,-1]);h2,h3=make(h);k2,k3=make(k)
K33=kron(csr_matrix(h3),csr_matrix(k3),format='csr')
K23=3*kron(csr_matrix(h2),csr_matrix(k3),format='csr')
K32=3*kron(csr_matrix(h3),csr_matrix(k2),format='csr')
states=np.kron(C,C)
Klog=np.kron(h,k)
ck(K33@states-states@Klog)
def evolve(K,t,v):return expm_multiply(-1j*t*K,v)
t=.7;final=states@expm(-1j*t*Klog)
err_inter=0;bad_inter=0
# test all site and time possibilities on full logical basis; use vectorized physical reshaping.
for frac in (0,.2,.5,.8,1):
    mid=evolve(K33,t*frac,states).reshape(84,84,16)
    for a in A:
        va=np.einsum('ai,ijr->ajr',a,mid).reshape(36*84,16)
        vb=np.einsum('bj,ijr->ibr',a,mid).reshape(84*36,16)
        ta=np.einsum('ai,ijr->ajr',a,final.reshape(84,84,16)).reshape(36*84,16)
        tb=np.einsum('bj,ijr->ibr',a,final.reshape(84,84,16)).reshape(84*36,16)
        err_inter=max(err_inter,err(evolve(K23,t*(1-frac),va)-ta),err(evolve(K32,t*(1-frac),vb)-tb))
        bad_inter=max(bad_inter,err(evolve(K23/3,t*(1-frac),va)-ta))
ck(err_inter)
# Bell entanglement from interaction on the logical subspace of signs +/-, no external feedforward.
a=np.array([1,1,0,0])/np.sqrt(2);b0=np.array([1,0,1,0])/np.sqrt(2)
f=evolve(K33,np.pi/4,states@np.kron(a,b0));L=(states.T@f).reshape(4,4)
sv=np.linalg.svd(L,compute_uv=False);ck(sv-np.array([1/np.sqrt(2),1/np.sqrt(2),0,0]))
# Frame transport with a genuinely nontrivial time dependent one-particle rotation:
# native hopping between orbitals 0 and 1, arbitrary loss moved through frame, and ET control.
G=np.zeros((9,9));G[0,1]=G[1,0]=1
f0=.41;Uf=expm(-1j*f0*G);F2=exterior(Uf,2);F3=exterior(Uf,3)
frame_err=0
for f in (0,.25,.5,.75,1):
    Ut=expm(-1j*f*f0*G);V3=exterior(Ut,3);V2=exterior(Ut,2)
    for a in A:
        lhs=F2@expm(-1j*(1-f)*3*X2)@V2.conj().T@a@V3@expm(-1j*f*X3)@C
        moved=V2.conj().T@a@V3
        rhs=F2@moved@C@expm(-1j*X)
        frame_err=max(frame_err,err(lhs-rhs))
ck(frame_err)
out=dict(code_dimension=4,syndrome_dimension=9,perfect_pair_space=36,controls_tested=len(basis),control_residual=mx,pair_matrix_nonzeros=pair_terms,energy_trace_tests=50,energy_trace_residual=float(energy_res),parent_spectrum={str(int(round(v))):int(sum(abs(w-v)<1e-7)) for v in np.unique(np.round(w,6))},single_loss_checks=len(times)*9,single_ET_residual=err_et,pair_unrepaired_residual=err_pair,interaction_sector_dims=[84**2,36*84,84*36],interaction_loss_checks=5*18,interaction_ET_residual=err_inter,interaction_unrepaired_residual=bad_inter,entangled_Schmidt=sv.tolist(),moving_frame_checks=5*9,moving_frame_residual=frame_err)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
