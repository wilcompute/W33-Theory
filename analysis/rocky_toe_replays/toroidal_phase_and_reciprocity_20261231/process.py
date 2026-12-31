import numpy as np,itertools,json,math
from scipy.linalg import expm,eigh
from collections import deque
def ck(x,t=1e-9): assert np.max(abs(x))<t,np.max(abs(x))
def err(x):return float(np.max(abs(x)))
def parity(a):return (-1)**sum(a[i]>a[j] for i in range(len(a)) for j in range(i+1,len(a)))
pts=list(itertools.product(range(3),repeat=2));ix={p:i for i,p in enumerate(pts)}
dirs=[p for p in pts if any(p) and next(z for z in p if z)!=2]
t3=list(itertools.combinations(range(9),3));t2=list(itertools.combinations(range(9),2));i3={p:i for i,p in enumerate(t3)};i2={p:i for i,p in enumerate(t2)}
C=np.zeros((84,4));decoder={}
for j,d in enumerate(dirs):
    unused=set(range(9))
    while unused:
        p=pts[min(unused)];a=[ix[tuple((p[i]+k*d[i])%3 for i in range(2))] for k in range(3)]
        tr=tuple(sorted(a));s=parity(a)
        C[i3[tr],j]=s/np.sqrt(3);unused.difference_update(a)
        for k,x in enumerate(tr):decoder[tr[:k]+tr[k+1:]]=(j,x,s*(-1)**k)
ck(C.T@C-np.eye(4))
def wedge(U,k):
    a=list(itertools.combinations(range(U.shape[0]),k))
    return np.array([[np.linalg.det(U[np.ix_(i,j)]) for j in a] for i in a])
# one-particle unitaries from two-qutrit Clifford
omega=np.exp(2j*np.pi/3);F=np.array([[omega**(i*j)/np.sqrt(3) for j in range(3)] for i in range(3)])
phase=np.diag([omega**(x*x%3) for x in range(3)])
def perm(M,b=(0,0)):
    a=[ix[tuple((M@np.array(p)+b)%3)] for p in pts];return np.eye(9)[:,a]
Gens={'F1':np.kron(F,np.eye(3)),'F2':np.kron(np.eye(3),F),'Q1':np.kron(phase,np.eye(3)),'Q2':np.kron(np.eye(3),phase),'SUM':perm(np.array([[1,0],[1,1]])),'SWAP':perm(np.array([[0,1],[1,0]]))}
Lg={};res=[]
for key,U in Gens.items():
    E=wedge(U,3);L=C.T@E@C;ck(E@C-C@L);ck(L.conj().T@L-np.eye(4));Lg[key]=L
    res.append(err(E@C-C@L))
# physical Pauli translations and phases act trivially on code
for i in range(2):
    b=np.zeros(2,int);b[i]=1;ck(wedge(perm(np.eye(2,dtype=int),b),3)@C-C)
    z=np.diag([omega**x[i] for x in pts]);ck(wedge(z,3)@C-C)
# Clifford generator conjugation gives exact integer symplectic label maps; phase-free content.
P={}
for v in itertools.product(range(3),repeat=4):
    a=v[:2];b=v[2:]
    P[v]=perm(np.eye(2,dtype=int),a)@np.diag([omega**(sum(b[i]*x[i] for i in range(2))%3) for x in pts])
Sg={}
for k,U in Gens.items():
    cols=[]
    for i in range(4):
        v=tuple(int(j==i) for j in range(4));T=U@P[v]@U.conj().T
        w=max(P,key=lambda w:abs(np.vdot(P[w],T)))
        ck(T-P[w]*np.vdot(P[w],T)/9)
        cols.append(w)
    Sg[k]=np.array(cols).T
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
for M in Sg.values():ck((M.T@J@M-J)%3)
# Enumerate exact symplectic labels and corresponding physical logical projective reps.
# Track matrices by finite field labels; canonicalize logical phase using first nonzero entry.
def key(M):return tuple(np.array(M,dtype=int).ravel())
def canon(M):
    a=M.ravel();x=next(x for x in a if abs(x)>1e-7);M=M*np.conjugate(x)/abs(x)
    M[np.abs(M)<1e-10]=0
    return M
def lk(M):
    M=canon(M.copy());return tuple(np.round(M.real,7).ravel())+tuple(np.round(M.imag,7).ravel())
I4=np.eye(4,dtype=int);Q=deque([I4]);D={key(I4):np.eye(4,dtype=complex)}
loops=0;replay_res=0
while Q:
    M=Q.popleft();L=D[key(M)]
    for g,G in Sg.items():
        N=(G@M)%3;K=key(N)
        A=Lg[g]@L
        if K not in D:D[K]=canon(A);Q.append(N)
        else:
            replay_res=max(replay_res,err(canon(A)-D[K]));loops+=1
assert len(D)==51840
# projective kernel +/-I, no further collapse according to generated logical matrices.
assert replay_res<1e-7,replay_res
kernel=[k for k,L in D.items() if lk(L)==lk(np.eye(4))]
assert len(kernel)==2 and set(kernel)=={key(I4),key(2*I4)}
lgorder=len(set(lk(L) for L in D.values()));assert lgorder==25920
# identify physical local S4 diamond frame subgroup and signed action, lift each p by GL(2,3)
gl=[]
for a in itertools.product(range(3),repeat=4):
    M=np.array(a).reshape(2,2)
    if round(np.linalg.det(M))%3==0:continue
    L=C.T@wedge(perm(M),3)@C
    p=tuple(np.argmax(abs(L),axis=0));sig=np.array([L[p[i],i].real for i in range(4)])
    gl.append((M,L,p,sig))
assert len(gl)==48 and len(set(x[2] for x in gl))==24
# compensated two-copy exterior directions reproduce ordinary edge S4 action physically.
edges=list(itertools.combinations(range(4),2));E6=np.zeros((16,6))
for j,(a,b) in enumerate(edges):
    det=round(np.linalg.det(np.array([dirs[a],dirs[b]])))%3
    sign=1 if det==1 else -1
    E6[4*a+b,j]=sign/np.sqrt(2);E6[4*b+a,j]=-sign/np.sqrt(2)
# 5 centered bond amplitudes
from scipy.linalg import null_space
W5=null_space(np.ones((1,6)))
A5={}
for M,L,p,s in gl:
    D6=E6.T@np.kron(L,L)@E6
    det=round(np.linalg.det(M))%3;D6*=1 if det==1 else -1
    P6=np.zeros((6,6))
    for j,(a,b) in enumerate(edges):P6[edges.index(tuple(sorted([p[a],p[b]]))),j]=1
    ck(D6-P6);A5[p]=W5.T@D6@W5
# exact intertwiner to six-spin screened internal factor from same A swaps.
# reconstruct five-spin highest-weight rational/orthonormal space, A j sectors automatically 3+2.
def sw(n,i,j):
    ix=np.arange(2**n).reshape([2]*n).swapaxes(i,j).ravel();return np.eye(2**n)[ix,:]
# Fock computational spin-up highest-weight basis: positions of two down spins.
# nullspace K from earlier incidence gives orthonormal columns.
K0=null_space(np.array([[int(i in v) for v in itertools.combinations(range(5),2)] for i in range(5)]))
# group action on pair-of-down-spins
def spinperm(p):
    pairs=list(itertools.combinations(range(5),2));P=np.zeros((10,10));pp=list(p)+[4]
    for i,(a,b) in enumerate(pairs):P[pairs.index(tuple(sorted([pp[a],pp[b]]))),i]=1
    return K0.T@P@K0
rng=np.random.default_rng(9);Z=rng.normal(size=(5,5))
T=sum(spinperm(p)@Z@A.T for p,A in A5.items())/24
u,s,v=eigh(T.T@T),None,None
# polar factor yields exact real orthogonal intertwiner
u,s,v=np.linalg.svd(T);assert min(s)>1e-9
R=u@v
for p,A in A5.items():ck(spinperm(p)@R-R@A)
# arbitrary one-body moving code loss covariance; transport across two sites (18 modes), exact full pair residues.
# compose a frame permutation and site-to-site beam splitter, with different loss times.
nt=18
def bitscomb(n,k):return list(itertools.combinations(range(n),k))
def wedge_col(U,k,rows,cols):
    return np.array([[np.linalg.det(U[np.ix_(i,j)]) for j in cols] for i in rows])
rows3=bitscomb(nt,3);rows2=bitscomb(nt,2);r3={p:i for i,p in enumerate(rows3)};r2={p:i for i,p in enumerate(rows2)}
# physical source 9 modes, target9; local beam splitters simultaneously connect corresponding orbital modes.
# use directional affine frame permutation g associated with nontrivial S4 cycle; perform endpoint local permutation via native hopping.
g=next(x for x in gl if x[2]==(1,2,0,3))
Uframe=perm(g[0]);Psite=np.block([[np.zeros((9,9)),np.eye(9)],[Uframe,np.zeros((9,9))]])
# direct frame-dressed physical hopping Hamiltonian: off-diagonal Uframe, exact transfer at π/2.
A=np.block([[np.zeros((9,9)),Uframe.T],[Uframe,np.zeros((9,9))]])
Tf=np.pi/2
# test arbitrary loss modes/times and coherent decoder without constructing giant wedge matrices.
# use wedge^3 restricted source 84 columns. At loss, future wedge² applied to occupied pairs via actual determinants.
# all times/modes comparison matrix in final target pair decoder; target pairs also handles vacuous source loss.
initial_cols=t3
finalE=wedge_col(expm(-1j*Tf*A),3,rows3,initial_cols)@C
targetC=np.zeros((len(rows3),4))
for j,t in enumerate(t3):targetC[r3[tuple(x+9 for x in t)],:]=C[j,:]
L=targetC.T@finalE;ck(finalE-targetC@L)
lossres=0;tests=0
for frac in [0,.17,.5,.83,1.]:
    Ut=expm(-1j*Tf*frac*A);Ua=expm(-1j*Tf*(1-frac)*A)
    cur=wedge_col(Ut,3,rows3,initial_cols)@C
    Wa=wedge_col(Ua,2,rows2,rows2)
    for a in range(nt):
        er=np.zeros((len(rows2),4),complex)
        for ti,t in enumerate(rows3):
            if a in t:
                k=t.index(a);er[r2[t[:k]+t[k+1:]],:]=(-1)**k*cur[ti,:]
        after=Wa@er
        dec=np.zeros((4,9,4),complex);outside=after.copy()
        for t,(q,x,sg) in decoder.items():
            at=r2[tuple(j+9 for j in t)];dec[q,x,:]=sg*after[at,:];outside[at,:]=0
        ck(outside)
        # each output syndrome must carry same intended logical L, up to syndrome-dependent scalar.
        for x in range(9):
            c=np.vdot(L,dec[:,x,:])/4
            lossres=max(lossres,err(dec[:,x,:]-c*L))
        tests+=1
assert lossres<1e-9
# Synchronized finite diamond frame operation on both physical realizations:
# internal maximally entangled relation invariant; unsynchronized action has character diagnostic.
Phi5=np.eye(5).ravel()/np.sqrt(5)
chars={}
for p,A in A5.items():
    B=R.T@spinperm(p)@R;ck(B-A)
    ck(np.kron(A,B)@Phi5-Phi5)
    # cycle type
    seen=set();typ=[]
    for i in range(4):
        if i in seen:continue
        j=i;n=0
        while j not in seen:seen.add(j);n+=1;j=p[j]
        typ.append(n)
    typ=str(sorted(typ))
    vals=(float(np.trace(A)),float(abs(np.vdot(Phi5,np.kron(A,np.eye(5))@Phi5))**2))
    if typ in chars:ck(np.array(chars[typ])-vals)
    chars[typ]=vals
# Closed six-link local frame loop, actual physical orbital permutation product, with a nontrivial holonomy.
# A supplied local gauge link word: use affine lifts of adjacent transpositions and noncommuting order.
p01=(1,0,2,3);p12=(0,2,1,3);p23=(0,1,3,2);identity=(0,1,2,3)
word=[p01,p12,p23,p01,p12,identity]
ML=np.eye(2,dtype=int);prod4=np.eye(4);prod5=np.eye(5)
for p in word:
    g=next(g for g in gl if g[2]==p)
    ML=(g[0]@ML)%3;prod4=g[1]@prod4;prod5=A5[p]@prod5
ck(C.T@wedge(perm(ML),3)@C-prod4)
assert err(prod5-np.eye(5))>.1
ck(np.kron(prod5,prod5)@Phi5-Phi5)
print(json.dumps(dict(synchronized_frame_relation=chars,diamond_hexagon_frame_word=word,diamond_hexagon_orbital_lift=ML.tolist(),diamond_hexagon_internal_holonomy=prod5.tolist(),diamond_hexagon_unsynchronized_fidelity=float(abs(np.trace(prod5)/5)**2),affine_cartan_dimensions=[84,4],native_clifford_generators=list(Gens),native_generator_residual=max(res),symplectic_order=len(D),projective_logical_order=lgorder,projective_kernel_size=len(kernel),group_replay_identity_checks=loops,group_replay_residual=replay_res,local_frame_gl_lifts=len(gl),distinct_frame_permutations=24,internal_intertwiner_residual=max(err(spinperm(p)@R-R@A) for p,A in A5.items()),native_moving_transport_loss_tests=tests,loss_residual=lossres,transport_logical_real=L.real.tolist(),transport_logical_imag=L.imag.tolist()),indent=2))
