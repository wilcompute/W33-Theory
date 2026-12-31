import numpy as np,itertools,json
from scipy.linalg import eigh,expm
from scipy.sparse import csr_matrix,eye
D=3**6;I=eye(D,format='csr')
def sw(a,b):
    ix=np.arange(D).reshape([3]*6).swapaxes(a,b).ravel()
    return csr_matrix((np.ones(D),(ix,np.arange(D))),shape=(D,D))
S={a:sw(*a) for a in itertools.combinations(range(6),2)}
def ck(x,t=1e-9):assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
C=3*I+sum(S.values());H0=C+(I+S[0,1])/2
E,W=eigh(H0.toarray(),subset_by_index=(0,3))
assert np.sum(E<1e-8)==3;assert abs(E[3]-1)<1e-8
W=W[:,:3];eps=.08
J=S[2,3]+2*S[4,5];vals,V=eigh(W.T@(J@W))
ck(vals-[-3,-1,1]);W=W@V
Hrun=(H0+eps*J+3*eps*I).toarray()
ck(Hrun@W-W@np.diag([0,2*eps,4*eps]))
full=eigh(Hrun,subset_by_index=(0,3),eigvals_only=True)
ck(full[:3]-[0,2*eps,4*eps])
# Generate a real pointer ground with positive pair swaps. Six swaps span real symmetric 3x3.
pairs=list(itertools.combinations(range(2,6),2))
M=[W.T@(S[x]@W) for x in pairs]
A=np.column_stack([m.ravel() for m in M]);assert np.linalg.matrix_rank(A)==6
target=-np.ones((3,3))/3
coef=np.linalg.lstsq(A,target.ravel(),rcond=None)[0]
# sum of six residual swaps = -2I on the sign-standard rep, so uniform shift only shifts energy
ck(sum(M)+2*np.eye(3))
# check actual sign-standard S4 rep sum: ordinary standard transpositions sum=2I, sign twist -2I.
shift=max(0,-min(coef))+.1
weights=coef+shift
Pgen=sum(w*S[x] for w,x in zip(weights,pairs))
k=.08/max(1,np.sum(weights));Hprep=(H0+k*Pgen).toarray()
e,u=eigh(Hprep,subset_by_index=(0,3))
assert abs((e[1]-e[0])-k)<1e-8
psi=u[:,0];pointer=W@np.ones(3)/np.sqrt(3)
assert abs(np.vdot(psi,pointer))**2>1-1e-10
# actual static ticks and exact protection; all local Weyl error checks
dt=2*np.pi/(3*2*eps)
omega=np.exp(2j*np.pi/3);F=np.array([[omega**(-i*j)/np.sqrt(3) for j in range(3)] for i in range(3)])
T=W@F
U=expm(-1j*Hrun*dt)
ck(U@T-T@np.roll(np.eye(3),1,axis=0))
probs=np.abs(T.conj().T@U@T)**2
from scipy.sparse import kron
X=np.roll(np.eye(3),1,axis=0);Z=np.diag([1,omega,omega**2]);maxerr=0
for site in range(6):
 for a,b in itertools.product(range(3),repeat=2):
  if a==b==0:continue
  L=csr_matrix([[1.]])
  for j in range(6): L=kron(L,csr_matrix(np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)) if j==site else eye(3),format='csr')
  R=W.T@(L@W);ck(R);maxerr=max(maxerr,err(R))
# Any two-site SU3-invariant readout has same expectation for the conjugate ticks.
for P in S.values():
    M=W.T@(P@W)
    ck(np.vdot(F[:,1],M@F[:,1])-np.vdot(F[:,2],M@F[:,2]))
# Three-body oriented cyclic operators span and perfectly distinguish the two nonzero ticks.
tri=list(itertools.combinations(range(2,6),3));ch=[]
for a,b,c in tri:
    G=1j*(S[a,b]@S[b,c]-S[b,c]@S[a,b]);ch.append(W.T@(G@W))
target=np.outer(F[:,1],F[:,1].conj())-np.outer(F[:,2],F[:,2].conj())
Ac=np.column_stack([m.imag.ravel() for m in ch]);assert np.linalg.matrix_rank(Ac)==3
chi=np.linalg.lstsq(Ac,target.imag.ravel(),rcond=None)[0]
Qchi=sum(a*b for a,b in zip(chi,ch));ck(Qchi-target)
orient=[float(np.vdot(F[:,i],Qchi@F[:,i]).real) for i in range(3)]
ck(np.array(orient)-[0,1,-1])
# Stationary two-clock history with exact conserved total physical clock energy.
ener=np.diag([0,2*eps,4*eps]);hist=np.zeros(9,complex)
for n in range(3):hist[3*n+2-n]=1/np.sqrt(3)
Hpair=np.kron(ener,np.eye(3))+np.kron(np.eye(3),ener)
ck(Hpair@hist-4*eps*hist)
p=np.abs(np.kron(F.conj().T,F.conj().T)@hist)**2
ck(p.reshape(3,3)-np.eye(3)/3)
# State averaged over unknown time origin: individual initial clock becomes diagonal.
# Pair energy-correlated relative reference survives global time averaging exactly.
rho=np.outer(hist,hist.conj())
for t in [.1,1,dt,3*dt]:
    Jp=expm(-1j*t*Hpair);ck(Jp@rho@Jp.conj().T-rho)
# Data-independent energy preserving phase comparison via pair offset k.
rel=[]
for k0 in range(3):
    h=np.kron(np.eye(3),F@np.linalg.matrix_power(np.roll(np.eye(3),1,axis=0),k0)@F.conj().T)@hist
    rr=np.abs(np.kron(F.conj().T,F.conj().T)@h)**2
    ck(rr.reshape(3,3)-np.roll(np.eye(3),k0,axis=1)/3)
    ck(Hpair@h-4*eps*h)
    rel.append(rr.reshape(3,3).tolist())
# Relative-phase detectors on total energy E=4eps are exact stationary projectors.
R=np.zeros((9,3),complex)
for i in range(3):R[3*i+2-i,i]=1
Erel=[]
for delta in range(3):
    Pdelta=np.zeros((9,9),complex)
    for a in range(3):
        v=np.kron(F[:,a],F[:,(a+delta)%3]);Pdelta+=np.outer(v,v.conj())
    Pdelta=R@(R.conj().T@Pdelta@R)@R.conj().T
    ck(Pdelta@Pdelta-Pdelta);ck(Hpair@Pdelta-Pdelta@Hpair)
    Erel.append(Pdelta)
ck(sum(Erel)-R@R.conj().T)
print(json.dumps(dict(code_rank=3,parent_gap=float(E[3]),run_energies=full[:3].tolist(),run_band_gap=float(full[3]-full[2]),run_gap_lower_bound=1-4*eps,run_tick_dt=dt,tick_transition=probs.tolist(),tick_unitary_residual=err(U@T-T@np.roll(np.eye(3),1,axis=0)),preparation_pair_weights=weights.tolist(),preparation_strength=k,preparation_gap=float(e[1]-e[0]),preparation_ground_fidelity=float(abs(np.vdot(psi,pointer))**2),single_site_errors=48,max_error_compression=maxerr,two_site_tick_direction_blind=True,orientation_triangle_coefficients=chi.tolist(),orientation_expectations=orient,relative_energy_projector_count=3,stationary_pair_total_energy=4*eps,stationary_pair_joint_pointer_probabilities=p.reshape(3,3).tolist(),relative_phase_offsets=rel),indent=2))
