#!/usr/bin/env python3
"""Ternary projective recurrence, retained clock, and braid controls."""
import itertools, json, numpy as np
from scipy.linalg import svdvals
from scipy.sparse import csr_matrix, bmat
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(2719)
d=3
I=np.eye(d,dtype=complex); I2=np.eye(d*d,dtype=complex)
w=np.exp(2j*np.pi/d)
X=np.roll(I,1,axis=0); Z=np.diag(w**np.arange(d))
S=np.zeros((d*d,d*d),complex)
for a,b in itertools.product(range(d),repeat=2):
    S[d*b+a,d*a+b]=1
P=(I2+S)/2; Q=(I2-S)/2
F=w**(np.arange(d)[:,None]*np.arange(d)[None,:])/np.sqrt(d)
Fph=np.diag(w**(np.arange(d)*(np.arange(d)-1)//2))
def norm(a):return float(np.linalg.norm(a))
def rr(a):
    z=rng.normal(size=(a,a))+1j*rng.normal(size=(a,a))
    q=z@z.conj().T
    return q/np.trace(q)
def unit(a):
    z=rng.normal(size=a)+1j*rng.normal(size=a)
    return z/np.linalg.norm(z)
def embed(O, sites, n):
    perm=list(sites)+[j for j in range(n) if j not in sites]
    # permutation matrix takes original ordered basis to selected order
    ids=np.arange(d**n).reshape([d]*n).transpose(perm).ravel()
    ans=np.empty((d**n,d**n),complex)
    ans[np.ix_(ids,ids)]=np.kron(O,np.eye(d**(n-len(sites))))
    return ans
def trace_keep(rho,n,keep):
    keep=list(keep);tr=[j for j in range(n) if j not in keep]
    a=np.asarray(rho).reshape([d]*(2*n))
    a=a.transpose(keep+tr+[n+j for j in keep]+[n+j for j in tr])
    a=a.reshape(d**len(keep),d**len(tr),d**len(keep),d**len(tr))
    return np.trace(a,axis1=1,axis2=3)

# Native single-qutrit Weyl action; sum of Pauli matching tensors.
W=[w**((a*b*2)%3)*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in itertools.product(range(d),repeat=2)]
assert norm(sum(np.kron(A,A.conj().T) for A in W)/d-S)<1e-12
# Explicit common Clifford generators; the commutant rank verifies the theorem on qutrit.
G=[np.kron(A,A) for A in [X,Z,F,Fph]]
C=np.vstack([np.kron(np.eye(9),A)-np.kron(A.T,np.eye(9)) for A in G])
sv=svdvals(C); rank=int(np.sum(sv>1e-9));assert rank==79
cov_res=max(norm(A@S-S@A) for A in G)
# Projective order 3 representative
U0=np.cos(np.pi/3)*I2+1j*np.sin(np.pi/3)*S
assert norm(U0@U0@U0+I2)<1e-12
pauli=U0@np.kron(X,I)@U0.conj().T
assert abs(abs(pauli[d,0])**2-.25)<1e-12 and abs(abs(pauli[1,0])**2-.75)<1e-12
# Explicit order interferometer
S1=np.kron(S,I); S2=np.kron(I,S)
A=np.kron(U0,I); B=np.kron(I,U0)
L=A@B@A; R=B@A@B; D=L-R
assert norm(D-(np.cos(np.pi/3)**2)*(1j*np.sin(np.pi/3))*(S1-S2))<1e-12
dark_avg=norm(D)**2/(4*d**3);dark_max=np.linalg.norm(D,2)**2/4
assert abs(dark_avg-1/48)<1e-12 and abs(dark_max-9/256)<1e-12
braid_res=0.
def u(s,x):return (np.eye(len(s))+1j*x*s)/np.sqrt(1+x*x)
for a,b in itertools.product([-2,-1,-.5,0,.25,1,2],repeat=2):
    br=u(S1,a)@u(S2,a+b)@u(S1,b)-u(S2,b)@u(S1,a+b)@u(S2,a)
    braid_res=max(braid_res,norm(br))
assert braid_res<1e-12
# Correct actual clock Fourier eigenstate convention: X f_k=omega^{-k}f_k
# V symmetric gets X, antisymmetric gets Xdag. k=1 thus U phase -2pi/3,
# projectively equivalent +pi/3; k=2 => -pi/3.
V=np.kron(P,X)+np.kron(Q,X.conj().T) # sites signal,memory,clock
assert norm(np.linalg.matrix_power(V,3)-np.eye(27))<1e-12
assert norm(V.conj().T@V-np.eye(27))<1e-12
branch_res=0.
for k in range(3):
    g=F[:,k]; M=np.kron(np.eye(9),g[:,None])
    expected=w**(-k)*P+w**k*Q
    branch_res=max(branch_res,norm(V@M-M@expected))
    assert norm(V@M-M@expected)<1e-12
# Bell reference tests via density matrices on R,S,M,C; keep R,M,C after discarding S.
V4=embed(V,[1,2,3],4)
omega=np.eye(d).reshape(-1)/np.sqrt(d)
Bell=np.outer(omega,omega.conj())
def bell_transfer(clock,m,reset=False):
    rho=np.kron(Bell,np.kron(I/d,clock))
    rho=V4@rho@V4.conj().T
    keep=trace_keep(rho,4,[0,2,3])
    for lag in range(m+1):
        if reset:
            keep=np.kron(trace_keep(keep,3,[0,1]),clock)
        # R,S,M,C insert I/d as fresh signal
        new=np.kron(keep,I/d).reshape([d]*8).transpose(0,3,1,2,4,7,5,6).reshape(81,81)
        new=V4@new@V4.conj().T
        if lag==m:return trace_keep(new,4,[0,1])
        keep=trace_keep(new,4,[0,2,3])
def phase_contrast(clock,m,reset=False):
    Y=np.array([[0,-1j,0],[1j,0,0],[0,0,0]])
    b=np.array([1,1,0],complex)/np.sqrt(2); B0=np.outer(b,b.conj())
    out=[]
    for x in [0,1]:
        a=I[:,x]; A0=np.outer(a,a.conj())
        state=V@np.kron(A0,np.kron(I/d,clock))@V.conj().T
        keep=trace_keep(state,3,[1,2])
        for j in range(m+1):
            if reset:keep=np.kron(trace_keep(keep,2,[0]),clock)
            new=V@np.kron(B0 if j==m else I/d,keep)@V.conj().T
            if j==m:out.append(float(np.trace(np.kron(Y,I2)@new).real))
            else:keep=trace_keep(new,3,[1,2])
    return (out[0]-out[1])/2
# Check actual retained clock states including coherent Fourier-superpositions.
clocks=[np.outer(F[:,k],F[:,k].conj()) for k in range(3)]
clocks.extend([I/d,np.outer(I[:,0],I[:,0].conj())])
clocks.extend([rr(3) for _ in range(8)])
tests=0; residual=0.; rows=[]
for i,c in enumerate(clocks):
    probs=np.real(np.diag(F.conj().T@c@F)); s=probs[1]+probs[2]; delta=probs[1]-probs[2]
    T=.75*s; chi=-3*np.sqrt(3)*delta/16.
    # Direct single-shot calibration
    a=rr(3)
    first=V@np.kron(a,np.kron(I/d,c))@V.conj().T
    direct=trace_keep(first,3,[0])
    residual=max(residual,norm(direct-((1-T)*a+T*I/d)))
    for m in range(5):
        for reset in [False,True]:
            lam=T*T*(1-T)**m if reset else (9*s/16)*(.25**m)
            # For reset: M after write gets T, phase read vertex -sqrt(3)*delta/4
            # = chi*s after m=0. Later rbar^m.
            phase=chi*s*(1-T)**m if reset else chi*.25**m
            got=bell_transfer(c,m,reset)
            expected=lam*Bell+(1-lam)*np.eye(9)/9
            err=max(norm(got-expected),abs(phase_contrast(c,m,reset)-phase))
            residual=max(residual,err);tests+=1
            if i in [1,3] and m in [0,1]:
                rows.append(dict(clock=i,lag=m,reset=reset,T=float(T),lambda_=float(lam),F=float((1+8*lam)/9),phase=float(phase)))
assert residual<1e-11,residual

# Autonomous Feynman head, all data retained. Three tape slots, one memory,
# one reusable orientation clock. Uniform time-independent hopping and no
# externally chosen slot within this chain. Reverse step undoes V.
nt=3;n=nt+2; N=d**n
ops=[embed(V,[j+2,0,1],n) for j in range(nt)]
blocks=[[None]*(nt+1) for _ in range(nt+1)]
for j,U in enumerate(ops):
    blocks[j+1][j]=csr_matrix(U)
    blocks[j][j+1]=csr_matrix(U.conj().T)
HH=bmat(blocks,format='csr')
T=np.diag(np.ones(nt),1)+np.diag(np.ones(nt),-1)
schedule_res=0.; head_trials=0
for j in range(3):
    z=unit(N) if j==0 else np.kron(unit(9),unit(d**nt))
    init=np.zeros((nt+1,N),complex);init[0]=z
    histories=[z]
    for U in ops:histories.append(U@histories[-1])
    for tm in [.3,.9,1.7,3.1,7.2]:
        got=expm_multiply(-1j*tm*HH,init.ravel()).reshape(nt+1,N)
        amp=expm_multiply(-1j*tm*csr_matrix(T),np.eye(nt+1)[:,0].astype(complex))
        expect=amp[:,None]*np.array(histories)
        err=norm(got-expect);schedule_res=max(schedule_res,err)
        assert err<1e-11
        head_trials+=1
result=dict(clifford_commutant_rank=rank,clifford_commutant_dimension=81-rank,swap_covariance_residual=cov_res,pauli_conjugation_two_column_probabilities=[float(abs(pauli[d,0])**2),float(abs(pauli[1,0])**2)],
        homogeneous_braid_frobenius=norm(D),homogeneous_braid_operator=float(np.linalg.norm(D,2)),dark_port_avg=dark_avg,dark_port_max=dark_max,additive_braid_tests=49,additive_braid_residual=braid_res,
        cyclic_clock_branch_residual=branch_res,clock_density_tests=tests,clock_model_residual=residual,clock_rows=rows,autonomous_head_space=HH.shape[0],head_trials=head_trials,head_residual=schedule_res)

# Exact Z[phi] coordinate 600-cell, numerators carry common denominator 2.
def ad(a,b):return (a[0]+b[0],a[1]+b[1])
def ng(a):return (-a[0],-a[1])
def su(a,b):return ad(a,ng(b))
def ml(a,b):
    A,B=a;C,D=b
    return (A*C+B*D,A*D+B*C+B*D)
zero=(0,0); one=(1,0)
const=[zero,one,(0,1),(-1,1)]
vertices=set()
for axis in range(4):
    for sg in [-1,1]:
        z=[zero]*4;z[axis]=(2*sg,0);vertices.add(tuple(z))
for sg in itertools.product([-1,1],repeat=4):
    vertices.add(tuple((x,0) for x in sg))
for p in itertools.permutations(range(4)):
    if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2:continue
    for sg in itertools.product([-1,1],repeat=3):
        sign=[1,*sg]
        vertices.add(tuple(tuple(sign[j]*x for x in const[j]) for j in p))
vertices=sorted(vertices); assert len(vertices)==120
lookup={v:i for i,v in enumerate(vertices)}
def dot(a,b):
    t=zero
    for x,y in zip(a,b):t=ad(t,ml(x,y))
    return t
def prod(q,r):
    a,b,c,d=q;e,f,g,h=r
    def plus(*z):
        v=zero
        for x in z:v=ad(v,x)
        return v
    n=(plus(ml(a,e),ng(ml(b,f)),ng(ml(c,g)),ng(ml(d,h))),
       plus(ml(a,f),ml(b,e),ml(c,h),ng(ml(d,g))),
       plus(ml(a,g),ng(ml(b,h)),ml(c,e),ml(d,f)),
       plus(ml(a,h),ml(b,g),ng(ml(c,f)),ml(d,e)))
    assert all(x%2==0 for z in n for x in z)
    return tuple(tuple(x//2 for x in z) for z in n)
ident=((2,0),zero,zero,zero)
orders={}
for v in vertices:
    assert prod(v,tuple([v[0]]+[ng(z) for z in v[1:]]))==ident
    n=1;vv=v
    while vv!=ident:
        vv=prod(vv,v);n+=1;assert n<=12
    orders[n]=orders.get(n,0)+1
for a,b in itertools.product(vertices,repeat=2):assert prod(a,b) in lookup
adj=np.zeros((120,120),dtype=int);longadj=adj.copy();tris=set()
for i,j in itertools.combinations(range(120),2):
    a,b=vertices[i],vertices[j]
    z=dot(a,b)
    if z==(0,2):adj[i,j]=adj[j,i]=1
    if z==(-2,0):
        longadj[i,j]=longadj[j,i]=1
        c=tuple(ng(ad(x,y)) for x,y in zip(a,b))
        k=lookup[c]
        assert dot(a,c)==dot(b,c)==(-2,0)
        tris.add(tuple(sorted([i,j,k])))
assert np.all(adj.sum(axis=1)==12) and np.all(longadj.sum(axis=1)==20)
assert len(tris)==400 and orders[3]==20
# Distances of all order-three relative links in nearest-edge graph.
Ds=np.full((120,120),121,dtype=int)
for i in range(120):
    Ds[i,i]=0;Ds[i,adj[i]>0]=1
for k in range(120):Ds=np.minimum(Ds,Ds[:,k,None]+Ds[None,k,:])
longdist=np.unique(Ds[longadj>0]);assert longdist.tolist()==[4]
result["geometric_2I"]={"order_counts":orders,"exact_products":14400,"nearest_edges":int(adj.sum()/2),
    "order_three_edges":int(longadj.sum()/2),"order_three_triangles":len(tris),"order_three_nearest_hop_distance":longdist.tolist(),
    "nearest_chord_rate":float((1-(1+np.sqrt(5))/4)/2),"order_three_chord_rate":.75}

print(json.dumps(result,indent=2))
