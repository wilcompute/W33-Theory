"""Two-record singlet proper interval and additive-projector clock energy unwrapping."""
import json,pathlib,itertools
import numpy as np
from scipy.linalg import eigh,expm
I=np.eye(2)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
n=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
G=np.eye(4,dtype=int)-np.ones((4,4),int)
R=[]
for i in range(4):
    a=np.eye(4,dtype=int);a[:,i]=1;a[i,i]=-1;R.append(a)
# coherent purification grouped by ray labels, not all tick slots
sing=np.array([0,1,-1,0])/np.sqrt(2)
Q=np.kron(np.eye(16),np.outer(sing,sing))
perm=np.eye(64).reshape(4,2,4,2,64).transpose(0,2,1,3,4).reshape(64,64)
Q=perm.T@Q@perm
assert np.linalg.norm(Q@Q-Q)<1e-12
def record(F,m,full=False):
    h=np.sum(F,axis=0);d=F.T@n/h[:,None]
    assert min(h)>0
    T=int(h@m);x=F@m
    X=x@n
    tau2=-4/3*(m@G@m)
    rho=(I+np.einsum('i,ijk->jk',X/T,sig))/2
    p=float(np.trace(np.outer(sing,sing)@np.kron(rho,rho)).real)
    assert abs(4*T*T*p-tau2)<1e-9*max(1,tau2)
    assert abs(T*T-X@X-tau2)<1e-9*max(1,tau2)
    if not full:return T,p,tau2
    psi=np.array([np.sqrt(m[i]*h[i]/T)*eigh((I+np.einsum('j,jab->ab',d[i],sig))/2)[1][:,-1] for i in range(4)]).flatten()
    v=np.kron(psi,psi);P=np.outer(v,v.conj())
    assert abs(v.conj()@Q@v-p)<1e-12
    H=P+Q
    if p<1e-12:return T,p,tau2,float(np.linalg.norm(Q@v)),None
    good=Q@v/np.sqrt(p);bad=(v-Q@v)/np.sqrt(1-p)
    B=np.column_stack([good,bad]);M=B.conj().T@H@B
    assert np.linalg.norm(H@B-B@M)<1e-12
    ee,U=eigh(M);W=B@U
    assert np.max(abs(ee-[1-np.sqrt(p),1+np.sqrt(p)]))<1e-12
    # Grover phase exact but nonlinear in proper time
    A=(2*P-np.eye(64))@(np.eye(64)-2*Q)
    phi=2*np.arcsin(np.sqrt(p))
    ev=np.linalg.eigvals(B.conj().T@A@B)
    assert np.max(abs(np.sort(np.angle(ev))-[-phi,phi]))<1e-12
    return T,p,tau2,phi,(H,W)

# Whole flat radius-six reflection foam, exact invariant interval for six histories.
seen={tuple(np.eye(4,dtype=int).flatten())};front=[np.eye(4,dtype=int)];frames=[]
for radius in range(7):
    frames+=front
    if radius==6:break
    nxt=[]
    for a in front:
        for b in R:
            c=a@b;k=tuple(c.flatten())
            if k not in seen:seen.add(k);nxt.append(c)
    front=nxt
ms=[np.array(x) for x in [(1,1,1,1),(1,1,0,0),(2,2,0,0),(2,1,0,0),(3,2,1,0),(1,4,2,3),(5,0,0,0)]]
maxerr=0;cases=0;ts=[]
for m in ms:
    hrow=[]
    for a in frames:
        assert np.array_equal(a.T@G@a,G)
        t,p,tau2=record(a,m)
        maxerr=max(maxerr,abs(4*t*t*p-tau2));cases+=1
        hrow.append((t,p))
    ts.append(dict(counts=m.tolist(),tau_squared=float(-4/3*(m@G@m)),global_tick_max=max(v[0] for v in hrow),minimum_singlet_probability=min(v[1] for v in hrow)))
# Proper time reverse triangle: endpoint invariant does not equal accumulated path lengths.
rng=np.random.default_rng(13179)
min_gap=np.inf;max_collinear=0
for _ in range(100):
    a=rng.integers(1,6,4);b=rng.integers(1,6,4)
    tau=lambda m:np.sqrt(-4/3*(m@G@m))
    gap=tau(a+b)-tau(a)-tau(b);assert gap>=-1e-12
    min_gap=min(min_gap,gap);max_collinear=max(max_collinear,abs(tau(3*a)-tau(a)-tau(2*a)))
# actual comparator 64D dynamics, two clock phases and reciprocal test coupler
rows=[];maxram=0;energy=1.23
for F in [frames[0],frames[1],frames[18],frames[-1]]:
    for m in ms[:4]:
        T,p,tau2,gphi,data=record(F,m,True);H,W=data
        vec=(W[:,0]+W[:,1])/np.sqrt(2)
        # same supplied energy coupling E to both history/antisym terms
        for e in [energy,energy+2*np.pi,3.5]:
            # evolution on active clock subspace computed as full 64D exp
            u=expm(-1j*e*T*H)@vec
            a=W.conj().T@u
            coherence=2*a[0].conj()*a[1]
            err=abs(coherence-np.exp(-1j*e*np.sqrt(tau2)))
            maxram=max(maxram,err)
            assert abs(np.linalg.norm(u)-1)<1e-12
        rows.append(dict(time=T,singlet_probability=p,proper_time=np.sqrt(tau2),grover_phase=gphi,clock_gap=2*np.sqrt(p)))
assert maxram<1e-10
# branch discrimination for actual exposed proper intervals. First phase exact, noisy second.
tauA=4.;tauB=np.sqrt(32/3);alpha=tauA/tauB
phase_tables=[];amin=[]
for M in [10,100,1000,10000,100000]:
    m=np.arange(1,M+1,dtype=np.int64);a=np.rint(m/alpha).astype(np.int64)
    distance=2*np.pi*abs(m/alpha-a)
    integer=2*m*m-3*a*a;assert np.min(abs(integer))>=1
    bound=np.pi/(alpha*(2*m+alpha/2))
    assert np.all(distance>=bound*(1-1e-8))
    ix=np.argmin(distance);phase_tables.append(dict(max_alias_index=M,min_separation=float(distance[ix]),index=int(m[ix]),analytic_bound=float(np.pi/(alpha*(2*M+alpha/2)))))
# compare aliases over bounded search set +/-1000; second phase error below half min pair distance
M=1000;idx=np.arange(-M,M+1);m=np.arange(1,2*M+1)
margin=np.min(2*np.pi*abs(m/alpha-np.rint(m/alpha)))
for _ in range(120):
    E=rng.uniform(-.5,.5)*2*np.pi/tauA
    true=int(rng.integers(-M,M+1));Et=E+true*2*np.pi/tauA
    noise=rng.uniform(-1,1)*margin/4
    obs=np.exp(1j*(Et*tauB+noise))
    scores=abs(np.exp(1j*(E+idx*2*np.pi/tauA)*tauB)-obs)
    assert idx[np.argmin(scores)]==true
result=dict(status='PASS',frames=len(frames),invariant_cases=cases,max_proper_interval_residual=maxerr,record_cases=ts,full_clock_rows=rows,max_reciprocal_ramsey_residual=maxram,reciprocal_ramsey_cases=48,minimum_reverse_triangle_gap=min_gap,max_collinear_residual=max_collinear,alias_separation=phase_tables,branch_trials=120,guaranteed_noise_margin=float(margin/4))
print(json.dumps(result,indent=2));pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
