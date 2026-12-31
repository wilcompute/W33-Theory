"""Reciprocal local oscillator birth, redshift of field energy, self-lapse runaway."""
import json
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1316702)
def spring(n,i,j):
    b=np.zeros(n);b[i]=1;b[j]=-1;return np.outer(b,b)
def Kbase(n,m,J):
    K=m*m*np.eye(n)
    for j in range(n-2):K+=J*spring(n,j,j+1)
    return K
def vacuum(K):
    w,U=np.linalg.eigh(K);om=np.sqrt(w)
    return (U/(2*om))@U.T,(U*(om/2))@U.T,sum(om)/2
def run(n,m,J,I,factor):
    K0=Kbase(n,m,J);B=spring(n,n-2,n-1)
    Q0,R0,E0=vacuum(K0);Q1,R1,E1=vacuum(K0+B);threshold=E1-E0
    budget=factor*threshold
    z0=np.r_[0.,np.sqrt(2*I*budget),Q0.ravel(),R0.ravel(),np.zeros(n*n)]
    def split(z):
        x,p=z[:2];Q,R,C=z[2:].reshape(3,n,n)
        return x,p,Q,R,C
    def rhs(t,z):
        x,p,Q,R,C=split(z);K=K0+x*x*B
        force=-x*np.sum(B*Q)
        return np.r_[p/I,force,(C+C.T).ravel(),(-K@C-C.T@K).ravel(),(R-Q@K).ravel()]
    def event(t,z):return z[0]-1
    event.terminal=True;event.direction=1
    def turn(t,z):return z[1]
    turn.terminal=True;turn.direction=-1
    T=6*np.sqrt(I/(2*budget))
    sol=solve_ivp(rhs,[0,T],z0,events=[event,turn],method='DOP853',rtol=3e-10,atol=1e-12,dense_output=True)
    assert sol.success
    end=sol.y[:,-1];x,p,Q,R,C=split(end);K=K0+x*x*B
    E=.5*np.trace(R+K@Q);vQ,vR,vE=vacuum(K)
    exc=E-vE;ke=p*p/(2*I)
    assert exc>-1e-8
    energies=[];purity=[];localward=[]
    for t in np.linspace(0,sol.t[-1],21):
        xx,pp,QQ,RR,CC=split(sol.sol(t))
        energies.append(.5*np.trace(RR+(K0+xx*xx*B)@QQ)+pp*pp/(2*I))
        cov=np.block([[QQ,CC],[CC.T,RR]])
        Om=np.block([[np.zeros((n,n)),np.eye(n)],[-np.eye(n),np.zeros((n,n))]])
        purity.append(np.max(abs(cov@Om@cov-Om/4)))
        KK=K0+xx*xx*B;dQ=CC+CC.T;dR=-KK@CC-CC.T@KK
        rates=np.diag(dR+m*m*dQ).copy()/2
        currents=np.zeros(n-1);work=np.zeros(n)
        for j in range(n-1):
            strength=J if j<n-2 else xx*xx
            dotg=0 if j<n-2 else 2*xx*pp/I
            b=spring(n,j,j+1)
            term=(strength*np.sum(b*dQ)+dotg*np.sum(b*QQ))/4
            rates[j]+=term;rates[j+1]+=term
            currents[j]=-strength*(CC[j+1,j]+CC[j+1,j+1]-CC[j,j]-CC[j,j+1])/2
            work[j]+=dotg*np.sum(b*QQ)/4;work[j+1]+=dotg*np.sum(b*QQ)/4
        flux=np.r_[currents,0]-np.r_[0,currents]
        geodot=-xx*pp/I*np.sum(B*QQ)
        localward.append(max(np.max(abs(rates+flux-work)),abs(geodot+sum(work))))

    drift=max(abs(np.array(energies)-E0-budget))
    assert drift<2e-7 and max(purity)<1e-6 and max(localward)<1e-9
    assert abs(budget-(vE-E0)-exc-ke)<1e-7
    cross=bool(len(sol.t_events[0]))
    if factor<1:assert not cross
    return dict(n=n,m=m,I=I,budget_factor=factor,threshold=float(threshold),crossed=cross,time=float(sol.t[-1]),end_x=float(x),excitation=float(exc),recoil=float(ke),excitation_over_threshold=float(exc/threshold),matter_vacuum_rms=float(np.linalg.norm(Q-vQ)),total_energy_drift=float(drift),purity_residual=float(max(purity)),local_energy_ward=float(max(localward)),end_remote_variance=float(Q[0,0]-Q0[0,0]),target_remote_variance=float(vQ[0,0]-Q0[0,0]))
birth=[]
for m in (.3,.7):
    for I in (.05,.5,5.,50.,500.):
        birth.append(run(14,m,1.,I,2.5))
    birth.append(run(14,m,1.,5.,.8))
# Exact finite-range linear causal tail diagnostic: first response of covariance far from new spring.
# Site phase-space propagator constant post-quench; finite-support unitary bound via matrix exponential series.
from scipy.linalg import expm
causal=[]
for n in (16,32):
    K=Kbase(n,.5,1.)+spring(n,n-2,n-1)
    A=np.block([[np.zeros_like(K),np.eye(n)],[-K,np.zeros_like(K)]])
    # initial commutator transfer from new site q or p to old site.
    norm=np.linalg.norm(A,2)
    for t in (.2,1.,3.):
        E=expm(t*A)
        for d in (2,5,9):
            i=n-1-d;j=n-1
            actual=max(abs(E[i,j]),abs(E[n+i,j]),abs(E[i,n+j]),abs(E[n+i,n+j]))
            # At least d hopping steps required in site-block chain; conservative Taylor tail.
            bound=np.exp(norm*t)*(norm*t)**d/np.math.factorial(d) if hasattr(np,'math') else np.exp(norm*t)*(norm*t)**d/__import__('math').factorial(d)
            assert actual<=bound+1e-13
            causal.append(dict(n=n,t=t,d=d,commutator=float(actual),bound=float(bound)))

# External lapse response of matter+geometry energy at fixed equilibrium/phase-space state.
# Exact redshift of each positive quadratic energy term, with vacuum subtraction treated consistently.
def vacuum_lapse(n,m,J,x,phi):
    N=np.exp(phi);K=np.diag(N*m*m)
    for j in range(n-2):K+=J*np.sqrt(N[j]*N[j+1])*spring(n,j,j+1)
    K+=x*x*np.sqrt(N[-2]*N[-1])*spring(n,n-2,n-1)
    D=np.diag(np.sqrt(N));w=np.linalg.eigvalsh(D@K@D)
    return np.sum(np.sqrt(w))/2
red=[]
for n in (6,10,14):
    for m in (.3,.7):
        phi=rng.uniform(-.08,.08,n);delta=1e-5;geo=.07
        E0=vacuum_lapse(n,m,1.,0.,phi);E1=vacuum_lapse(n,m,1.,1.,phi)
        f=lambda v:vacuum_lapse(n,m,1.,1.,v)-vacuum_lapse(n,m,1.,0.,v)+geo*np.exp(v[-1])
        diff=f(phi);grad=[]
        for i in range(n):
            d=np.zeros(n);d[i]=delta;grad.append((f(phi+d)-f(phi-d))/(2*delta))
        fd=sum(grad)
        assert abs(fd-diff)<1e-8
        red.append(dict(n=n,m=m,birth_relative_energy=float(diff),source_sum=float(fd),matter_only_fraction=float((E1-E0)/diff),min_source=float(min(grad))))
# Previous self-redshifted geometry stiffness + positive hierarchical excitation: uniform collapse direction.
# Interior e^-R; boundary bonds sqrt(e^-R*1). M0 positive.
collapse=[]
for L in (8,32):
    for R in (0.,1.,2.,4.,8.,16.,32.,64.):
        m0=.03;G=1.;k=.3
        matter=m0*np.exp(-R)
        onsite=k*L*R*R*np.exp(-R)/(2*G)
        boundary=R*R*np.exp(-R/2)/G
        collapse.append(dict(L=L,R=R,matter=matter,onsite=onsite,boundary=boundary,total=matter+onsite+boundary))
print(json.dumps(dict(birth=birth,causal=causal,external_redshift=red,self_lapse_collapse=collapse),indent=2))
