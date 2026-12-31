import itertools,json,math
import numpy as np
from scipy.linalg import eigh,expm
from scipy.sparse import csr_matrix,eye
from scipy.integrate import solve_ivp,quad
def ck(x,tol=1e-9): assert np.max(np.abs(x))<tol, np.max(np.abs(x))
def tableaux(shape):
    def gen(rows,seq):
        if rows==shape:
            yield tuple(seq);return
        for i in range(len(shape)):
            if rows[i]<shape[i] and (i==0 or rows[i]<rows[i-1]):
                r=list(rows);r[i]+=1
                yield from gen(tuple(r),seq+[(i,rows[i])])
    return list(gen((0,)*len(shape),[]))
ts=tableaux((4,4,4));N=len(ts);assert N==462
idx={a:i for i,a in enumerate(ts)}
I=eye(N,format='csr');adj=[]
for i in range(11):
    rows=[];cols=[];vals=[]
    for j,T in enumerate(ts):
        a,b=T[i],T[i+1]
        q=(b[1]-b[0])-(a[1]-a[0])
        rows.append(j);cols.append(j);vals.append(1/q)
        if abs(q)>1:
            t=list(T);t[i],t[i+1]=t[i+1],t[i]
            rows.append(idx[tuple(t)]);cols.append(j);vals.append(math.sqrt(1-1/q**2))
    adj.append(csr_matrix((vals,(rows,cols)),shape=(N,N)))
for i,A in enumerate(adj):
    ck((A@A-I).toarray())
    if i<10: ck((A@adj[i+1]@A-adj[i+1]@A@adj[i+1]).toarray())
    for j in range(i+2,len(adj)): ck((A@adj[j]-adj[j]@A).toarray())
sw={}
for a,b in itertools.combinations(range(12),2):
    X=adj[b-1]
    for j in reversed(range(a,b-1)): X=adj[j]@X@adj[j]
    sw[a,b]=X
# pair anti selectors for both screened ternary clocks
H0=6*I+sum(sw[a,b] for k in [0,6] for a,b in itertools.combinations(range(k,k+6),2))+(2*I+sw[0,1]+sw[6,7])/2
L,Q=eigh((2*I+sw[0,1]+sw[6,7]).toarray())
Q=Q[:,abs(L)<1e-9]
H=Q.T@(H0@Q);L,W=eigh(H);R=Q@W;H=np.diag(L)
assert np.sum(abs(L)<1e-8)==9 and L[9]>=6-1e-8
P=R[:,:9];n=R.shape[1]
# four matching cross bonds on residual four data constituents
V0=sum(sw[i,i+6] for i in range(2,6))-4*I/3
V=R.T@(V0@R);ck(V[:9,:9]);ck(H@V[:,:9]-6*V[:,:9])
K=-(V[:9,9:]@V[9:,:9])/6
# diagonal S4 transformations; class sum and sym invariant
T=sum(sw[i,j]@sw[i+6,j+6] for i,j in itertools.combinations(range(2,6),2))
T9=P.T@(T@P)
# analytic constant: diagonal terms 4*(16/9)=64/9; offdiag 2*(1/4)(S−1/3)⊗(S−1/3).
# bracket=64/9 I + (1/2)T - (1/6)(sum S_A+sum S_B) +6/18 I = 73/9? 64/9+2/3+1/3=73/9.
# K=−1/12 bracket, so constant −73/108.
ck(K+(73/108)*np.eye(9)+T9/24)
k,U=eigh(K);assert abs(k[1]-k[0]-1/6)<1e-9
phi=U[:,0]
# exact simultaneous permutation invariance of ground code state
for i,j in itertools.combinations(range(2,6),2):
    G=R.T@(sw[i,j]@sw[i+6,j+6]@R)
    ck(G@V-V@G);ck(G@H-H@G);ck(G[:9,:9]@phi-phi)
# diagonal pair alignment selection (clock energy reversal)
Ja=sw[2,3]+2*sw[4,5];Jb=sw[8,9]+2*sw[10,11]
D=R.T@((Ja-Jb)@R)
G1=R.T@(sw[2,3]@sw[8,9]@R);G2=R.T@(sw[4,5]@sw[10,11]@R)
for G in [G1,G2]: ck(G@V-V@G);ck(G@H-H@G)
e,B=eigh(2*np.eye(n)-G1-G2);B=B[:,abs(e)<1e-8]
ck(D@B)
# matched branch basis n=0,1,2 on A and B, same J label with reverse energy sign for B.
J9=P.T@(Ja@P);JB9=P.T@(Jb@P)
matched=[]
for q in [-3,-1,1]:
    l,Z=eigh((J9-q*np.eye(9))@ (J9-q*np.eye(9))+(JB9-q*np.eye(9))@(JB9-q*np.eye(9)))
    assert abs(l[0])<1e-8 and l[1]>1e-6
    v=Z[:,0];v*=np.sign(v@phi);matched.append(v)
B9=np.column_stack(matched);ck(phi-B9@np.ones(3)/np.sqrt(3))
# exact projected relative readout: let R_k be native energy phase evolution on B.
omega=np.exp(2j*np.pi/3);F=np.array([[omega**(-i*j)/np.sqrt(3) for j in range(3)] for i in range(3)])
KM=B9.T@K@B9
# effective K on matched states has gap exactly? calculate
kM=eigh(KM,eigvals_only=True)
# phase-selective cross exchange by native pulse echo (not static bare pair term).
# Real matching energy detector distinguishes offset 0, but +/- identical for all time reversal even real observables.
outcome=[]
for j in range(3):
    u=F[:,j];outcome.append(float(np.vdot(u,KM@u).real))
ck(outcome[1]-outcome[2])
# combine three energy-shifted probe settings: K_k = U_k K U_k†. On matched sector K has three distinct levels,
# so each shift yields exact rank-one detector via known quadratic spectral relation.
base=((kM[1]*np.eye(3)-KM)@(kM[2]*np.eye(3)-KM))/((kM[1]-kM[0])*(kM[2]-kM[0]));ck(base-np.ones((3,3))/3)
detectors=[]
for j in range(3):
    u=np.diag([omega**(-i*j) for i in range(3)])
    Gj=u@base@u.conj().T;ck(Gj@Gj-Gj)
    detectors.append(Gj)
ck(sum(detectors)-np.eye(3))
# actual 12-qutrit static cooling Hamiltonian in exact symmetry reduced space; perturbative uniqueness certified via block Feshbach.
surveys=[]
for g in [.001,.003,.005,.01,.025,.05,.1,.15]:
    E,Y=eigh(H+g*V,subset_by_index=(0,9))
    y=Y[:,0];ov=float(np.linalg.norm(y[:9])**2)
    logical=y[:9]/np.sqrt(ov);fid=float(abs(np.vdot(phi,logical))**2)
    ck(logical-logical.dot(phi)*phi,1e-8)
    # exact physical normalized ground in alignment sector and resource generator D annihilation
    ck(D@y,1e-8)
    gap=float(E[1]-E[0])
    # Feshbach error for all nine low eigenvalues λ≤0, Q H0≥6;
    # use |λ|≤g²||VP||²/(6−g||V||).
    bnd=16/3;vnorm=np.linalg.norm(V[:9,9:],2)
    maxlam=g*g*vnorm*vnorm/(6-g*bnd)
    ferr=vnorm*vnorm*(g*bnd+maxlam)/(6*(6-g*bnd))
    certified=max(0,g*g*(1/6-2*ferr))
    surveys.append(dict(g=g,ground_energy=float(E[0]),nearest_gap=gap,rigorous_perturbative_gap_lower_bound=certified,all_other_irrep_band_gap_lower_bound=1-g*bnd,bare_code_probability=ov,conditional_history_fidelity=fid,relative_energy_residual=err(D@y) if 'err' in globals() else float(np.max(abs(D@y)))))
# Physical phase-shifted matching detectors: conjugate each cross swap by the native
# B disjoint partial swaps. This is explicitly a sum of pair swaps + 3-cycle differences.
# Verify microscopic identity on each 27D triple.
def pswap(n,a,b):
    DD=3**n;ix=np.arange(DD).reshape([3]*n).swapaxes(a,b).ravel()
    return csr_matrix((np.ones(DD),(ix,np.arange(DD))),shape=(DD,DD)).toarray()
S01=pswap(3,0,1);S02=pswap(3,0,2);S12=pswap(3,1,2)
conjerr=[]
for j in [0,1,2]:
 for theta in [j*np.pi/3,2*j*np.pi/3]:
    U=expm(1j*theta*S12)
    target=np.cos(theta)**2*S01+np.sin(theta)**2*S02+1j*np.sin(theta)*np.cos(theta)*(S12@S01-S01@S12)
    ck(U@S01@U.conj().T-target);conjerr.append(float(np.max(abs(U@S01@U.conj().T-target))))
# Actual rotated full native ground filters on the three bare histories, plus overlap of dressed filters.
g=.05
E,Y=eigh(H+g*V,subset_by_index=(0,1));y=Y[:,0]
JB=R.T@(Jb@R)
logicalstates=np.column_stack([B9@F[:,j] for j in range(3)])
phy=np.zeros((n,3),complex);phy[:9,:]=logicalstates
filters=[]
for j in range(3):
    U=expm(-1j*j*np.pi/3*JB)
    yy=U@y
    # phase conventions B energy reversed; use negative pulse on B to map F.
    filters.append(yy)
prob=abs(np.column_stack(filters).conj().T@phy)**2
ck(prob-np.linalg.norm(y[:9])**2*np.eye(3),1e-8)
# The unambiguous filter is a test for one offset, not a single simultaneous PVM on dressed states.
# Sequential filters may disturb rejected states; simultaneous exact measurement of bare projectors is separate.
# Actual Schur-Weyl class-sum spectral projector built from native permutations on bare code.
Pf= ((T9-2*np.eye(9))@T9@(T9+2*np.eye(9)))/192
ck(Pf-np.outer(phi,phi))
# Actual detector expectations in dressed state and other alignment states need exact energy invariance on alignment:
# D is zero on joint +,+ sector, so any interaction preserving G1,G2 exactly preserves D there.
print(json.dumps(dict(global_singlet_dimension=N,anti_pair_selected_dimension=n,logical_rank=9,alignment_dimension=B.shape[1],second_order_spectrum=k.tolist(),matched_second_order_spectrum=kM.tolist(),second_order_relative_offset_energies=outcome,rotated_microscopic_conjugation_checks=len(conjerr),max_conjugation_residual=max(conjerr),native_ground_test_g=.05,native_ground_filter_acceptance=prob.tolist(),surveys=surveys),indent=2))
