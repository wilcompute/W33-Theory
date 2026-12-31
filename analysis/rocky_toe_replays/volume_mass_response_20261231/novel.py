"""Cyclic quantum clock/data capacity, exact excitation cost, fixed-energy relative clocks."""
import itertools as it, math, json
import numpy as np
rng=np.random.default_rng(1316003)
def counts(M,q=3):
    g=[1]
    for _ in range(M):
        h=[0]*(len(g)+q-1)
        for i,x in enumerate(g):
            for j in range(q):h[i+j]+=x
        g=h
    assert sum(g)==q**M
    return g
def low_sum(g,r,N,D):
    s=0;need=D
    for x in range(r,len(g),N):
        use=min(need,g[x]);s+=x*use;need-=use
        if not need:return s
    raise ValueError
def capacity(M,N,q=3):
    g=counts(M,q);return [sum(g[r::N]) for r in range(N)]
def clock_stats(M,N,q=3):
    g=counts(M,q);R=capacity(M,N,q);D=min(R)
    if not D:return dict(M=M,N=N,q=q,capacity=0,residue_dims=R)
    DS=sorted(set([1,min(2,D),min(3,D),min(9,D),D]))
    rows=[dict(D=x,energy_sum=sum(low_sum(g,r,N,x) for r in range(N)),mean_energy=sum(low_sum(g,r,N,x) for r in range(N))/(N*x)) for x in DS]
    if q==N:assert R==[q**(M-1)]*N and abs(rows[-1]['mean_energy']-M*(q-1)/2)<1e-15
    return dict(M=M,N=N,q=q,residue_dims=R,capacity=D,energies=rows)
tables=[clock_stats(M,N,q) for q in (2,3,4,5) for M in (1,2,3,4,6,8,12,20) for N in sorted(set((2,3,4,5,q,7)))]
def physical_energies(M,q=3):
    return np.array([sum(x) for x in it.product(range(q),repeat=M)])
def test_clock(M,N,D,q=3):
    E=physical_energies(M,q);n=len(E);Vr=[]
    for r in range(N):
        j=np.argsort(np.where(E%N==r,E,1000000))[:D];assert np.all(E[j]%N==r)
        W=np.eye(n,dtype=complex)[:,j];Vr.append(W)
    V=sum(Vr)/np.sqrt(N);U=np.exp(-2j*np.pi*E/N)
    Q=[V*U[:,None]**j for j in range(N)]
    err=0.
    for j,k in it.product(range(N),repeat=2):err=max(err,float(np.max(abs(Q[j].conj().T@Q[k]-(np.eye(D) if j==k else 0)))))
    assert err<1e-12 and np.max(abs(V*U[:,None]**N-V))<1e-12
    mean=float(np.trace(V.conj().T@(E[:,None]*V)).real/D)
    expect=sum(low_sum(counts(M,q),r,N,D) for r in range(N))/(N*D)
    assert abs(mean-expect)<1e-12
    # random code isometries of same data capacity: energy lower bound must hold.
    mins=[]
    for _ in range(10):
        X=[]
        for r in range(N):
            j=np.flatnonzero(E%N==r);Z=rng.normal(size=(len(j),D))+1j*rng.normal(size=(len(j),D));A,_=np.linalg.qr(Z)
            W=np.zeros((n,D),complex);W[j]=A;X.append(W)
        VV=sum(X)/np.sqrt(N)
        value=float(np.trace(VV.conj().T@(E[:,None]*VV)).real/D);assert value>=mean-1e-12
        mins.append(value)
        assert np.max(abs(VV.conj().T@(U[:,None]*VV)))<1e-12
    return dict(M=M,N=N,D=D,q=q,max_orthogonality_error=err,sharp_mean_energy=mean,min_random_mean_energy=min(mins),full_capacity=min(capacity(M,N,q)))
clock_checks=[]
for M,N,q in [(2,2,3),(3,3,3),(4,4,3),(4,5,3),(4,7,3),(3,4,4),(3,3,2)]:
    cap=min(capacity(M,N,q))
    for D in sorted(set([1,min(3,cap),cap])):clock_checks.append(test_clock(M,N,D,q))

# Static memory in a fixed number shell has identical mean energy for every density matrix.
static=[]
for M in (3,6,12,20,40):
    g=counts(M);static.append(dict(qutrits=M,energy=M,static_memory_dimension=g[M],entropy_capacity_bits=math.log2(g[M]),autonomous_ticks_on_shell=1))
# Identical U at integer ticks with unbounded distinct excitation energies (positive grounded aliases).
alias=[]
for N in (2,3,5,8):
    E0=np.arange(N);V=np.ones(N)/np.sqrt(N)
    U=np.exp(-2j*np.pi*E0/N);frac=.123
    for K in (0,1,7,50):
        E=E0+N*K*(E0>0);U2=np.exp(-2j*np.pi*E/N)
        diff=float(max(abs(U-U2)));assert diff<1e-11 and min(E)==0
        hz=float(np.dot(abs(V)**2,E));assert abs(hz-((N-1)/2+K*(N-1)))<1e-11
        ph=np.dot(abs(V)**2,np.exp(-2j*np.pi*E*frac/N));var=float(np.dot(abs(V)**2,E*E)-hz*hz)
        # small fractional-time response curvature, finite difference phase overlap
        dt=1e-5/(1+K);f=abs(np.dot(abs(V)**2,np.exp(-2j*np.pi*E*dt/N)))**2
        theory=(2*np.pi/N)**2*var
        measured=(1-f)/dt**2;assert abs(measured-theory)<.003*max(1,theory)
        alias.append(dict(N=N,K=K,tick_unitary_residual=diff,mean_excitation=hz,energy_variance=var,off_tick_echo_prob=float(abs(ph)**2),small_fractional_echo_curvature=theory))

# Relational fixed-total-energy code, relative U_A evolves while BOTH local density operators stationary.
def relcap(MA,MB,N,K):
    a,b=counts(MA),counts(MB);d=[0]*N
    for n in range(len(a)):
        if 0<=K-n<len(b):d[n%N]+=a[n]*b[K-n]
    return d
def reltest(MA,MB,N,K,D):
    A=physical_energies(MA);B=physical_energies(MB)
    states=[(i,j) for i in range(len(A)) for j in range(len(B)) if A[i]+B[j]==K]
    groups=[[s for s in states if A[s[0]]%N==r] for r in range(N)]
    assert [len(x) for x in groups]==relcap(MA,MB,N,K)
    assert min(map(len,groups))>=D
    V=np.zeros((len(A)*len(B),D),complex)
    for g in groups:
        for d,(i,j) in enumerate(g[:D]):V[i*len(B)+j,d]=1/np.sqrt(N)
    Aall=np.repeat(A,len(B));Ball=np.tile(B,len(A))
    P=np.exp(-2j*np.pi*Aall/N)
    assert np.max(abs((Aall+Ball-K)[:,None]*V))==0
    x=rng.normal(size=D)+1j*rng.normal(size=D);x/=np.linalg.norm(x)
    y=V@x;rhoA=None;rhoB=None;err=0.;orth=0.
    for j in range(N):
        M=(y*P**j).reshape(len(A),len(B));RA=M@M.conj().T;RB=M.conj().T@M
        if j==0:rhoA=RA;rhoB=RB
        else:err=max(err,float(np.max(abs(RA-rhoA))),float(np.max(abs(RB-rhoB))))
        for k in range(N):
            orth=max(orth,float(np.max(abs(V.conj().T@(P[:,None]**(j-k)*V)-(np.eye(D) if j==k else 0)))))
    assert err<1e-12 and orth<1e-12
    return dict(MA=MA,MB=MB,N=N,K=K,data=D,residue_dims=list(map(len,groups)),stationary_local_error=err,relative_tick_error=orth)
relcases=[]
for MA,MB,N,K in [(2,2,3,2),(3,3,3,2),(3,3,3,3),(3,3,4,3),(3,2,5,4),(4,3,3,5)]:
    D=min(relcap(MA,MB,N,K));relcases.append(reltest(MA,MB,N,K,D))
# Explicit local clock readout preserving arbitrary data/reference: MA=3 qutrits, MB=1 qutrit, A energies1,2,3, B energies2,1,0.
N=3;D=3;EA=physical_energies(3);EB=physical_energies(1);K=3
V=[];R=[]
for r in range(N):
    j=np.flatnonzero(EA==r+1)[:D];assert len(j)==D
    V.append(np.eye(len(EA),dtype=complex)[:,j]);R.append(np.eye(len(EB),dtype=complex)[:,2-r])
W=sum(np.kron(v,b[:,None]) for v,b in zip(V,R))/np.sqrt(N)
assert np.max(abs((np.repeat(EA,len(EB))+np.tile(EB,len(EA))-K)[:,None]*W))==0
# Condition on Fourier result j of B: Kraus is data isometry times 1/sqrt(N), independently of input.
worst=0.
for j in range(N):
    ref=sum(np.exp(-2j*np.pi*j*r/N)*R[r] for r in range(N))/np.sqrt(N)
    L=np.kron(np.eye(len(EA)),ref.conj()[None,:])@W
    target=sum(np.exp(2j*np.pi*j*r/N)*V[r] for r in range(N))/N
    worst=max(worst,float(np.max(abs(L-target))),float(np.max(abs(L.conj().T@L-np.eye(D)/N))))
assert worst<1e-12
print(json.dumps(dict(clock_capacity_table_cases=len(tables),clock_tables=tables,explicit_capacity_energy_checks=clock_checks,static_shell_controls=static,energy_alias_controls=alias,relative_clock_data_checks=relcases,conditional_local_data_clock=dict(total_excitation=K,data=D,clock=N,each_outcome_probability=1/N,conditional_KL_error=worst)),indent=2))
