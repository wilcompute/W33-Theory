"""Correctable-subspace recovery force, reciprocal work, geometric inertia and leakage bounds."""
import json
import numpy as np
from scipy.integrate import solve_ivp
rng=np.random.default_rng(1317002)
I=np.eye(2);X=np.array([[0.,1.],[1.,0.]]);Y=np.array([[0.,-1j],[1j,0.]]);Z=np.diag([1.,-1.]);pa=[X,Y,Z]
kron=lambda a,b,c:np.kron(np.kron(a,b),c)
S1=kron(Z,Z,I);S2=kron(I,Z,Z);X1=kron(X,I,I);Q1=(np.eye(8)-S1)/2;Q2=(np.eye(8)-S2)/2
# tensor basis ordered logical index first, syndrome second
W=np.eye(8)[:,[0,4,7,3]]
assert np.array_equal(W.T@X1@W,np.kron(I,X))
assert np.array_equal(W.T@Q1@W,np.kron(I,(I-Z)/2))
assert np.max(abs(Q2@W))==0
logical=[]
for _ in range(100):
    Delta,g=rng.uniform(.3,3,2);t=rng.uniform(0,10)
    H=Delta*(Q1+Q2)+g*X1
    from scipy.linalg import expm
    U=expm(-1j*t*H);Us=expm(-1j*t*(Delta*(I-Z)/2+g*X))
    err=np.max(abs(U@W-W@np.kron(I,Us)))
    assert err<1e-12
    logical.append(float(err))
forces=[]
for Delta in (.5,2.,10.):
    for g in (.02,.2,1.,3.):
        gp=-.7;D=np.sqrt(Delta*Delta+4*g*g);H=Delta*(I-Z)/2+g*X
        ev,U=np.linalg.eigh(H);psi=U[:,0];p=abs(psi[1])**2
        F=-gp*(psi@X@psi);exact=2*g*gp/D
        e=(Delta-D)/2
        assert abs(F-exact)<1e-12 and abs(abs(F)-2*abs(gp)*np.sqrt(p*(1-p)))<1e-12
        assert abs(p-(1-Delta/D)/2)<1e-12
        forces.append(dict(Delta=Delta,g=g,ground_energy=float(e),syndrome=float(p),force=float(F),log_delta=-Delta/D,log_g=1+Delta/D))
# Actual two-body recoil with logical-independent syndrome. Reduced separation r and relative p.
runs=[]
for mu in (.2,2.,20.):
    for Delta in (.8,3.):
        for sign in (-1,1): # ground or excited branch
            g0=1.2;xi=1.
            def g(r):return g0*np.exp(-r*r/(2*xi*xi))
            def gp(r):return -r/xi**2*g(r)
            def rhs(t,z,dissip=False):
                r,p=z[:2];s=z[2:]
                b=np.array([g(r),0.,-Delta/2]);sd=2*np.cross(b,s)
                if dissip:sd+=-2*(b-np.dot(b,s)*s)
                return np.r_[p/mu,-gp(r)*s[0],sd]
            r0=1.4;s0=sign*np.array([g(r0),0.,-Delta/2]);s0/=np.linalg.norm(s0)
            z0=np.r_[r0,0.,s0]
            sol=solve_ivp(rhs,[0,8],z0,rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,8,161),method='DOP853')
            r,p,sx,sy,sz=sol.y
            E=p*p/(2*mu)+Delta*(1-sz)/2+g(r)*sx
            err=max(abs(E-E[0]));assert err<1e-8 and np.max(abs(sx*sx+sy*sy+sz*sz-1))<1e-8
            runs.append(dict(mu=mu,Delta=Delta,initial_branch=sign,energy_drift=float(err),initial_force=float(-gp(r0)*s0[0]),r_min=float(min(r)),r_max=float(max(r)),max_syndrome=float(max((1-sz)/2)),geometry_kinetic_max=float(max(p*p/(2*mu)))))
# Compare imaginary-time "recovery" gradient vs unitary conservative spin reaction with same initial state.
diss=[]
for r0 in (.5,1.5):
    Delta=2.;mu=1.;g0=1.2
    def f(r):return g0*np.exp(-r*r/2)
    def fun(t,z,damp):
        r,p=z[:2];s=z[2:5];b=np.array([f(r),0.,-Delta/2])
        ds=2*np.cross(b,s)
        rate=0.
        if damp:ds-=2*(b-(b@s)*s);rate=-2*(b@b-(b@s)**2)
        return np.r_[p/mu,r*f(r)*s[0],ds,rate]
    for damp in (0,1):
        sol=solve_ivp(lambda t,z:fun(t,z,damp),[0,5],np.r_[r0,0.,1.,0.,0.,0.],rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,5,101),method='DOP853')
        r,p,sx,sy,sz,work=sol.y;E=p*p/(2*mu)+Delta*(1-sz)/2+f(r)*sx
        err=max(abs(E-E[0]-work));assert err<1e-8
        diss.append(dict(r0=r0,gradient=damp,total_change=float(E[-1]-E[0]),heat_sink=float(work[-1]),first_law_residual=float(err)))
# Moving projector force bound for arbitrary states and exact zero-leakage state.
bounds=[]
for _ in range(200):
    x=rng.uniform(-3,3);k=rng.uniform(.1,4);Delta=rng.uniform(.2,3)
    n=np.array([0.,np.sin(k*x),np.cos(k*x)]);dn=k*np.array([0.,np.cos(k*x),-np.sin(k*x)])
    s=rng.normal(size=3);s/=np.linalg.norm(s)
    p=(1-n@s)/2;F=Delta*dn@s/2;bound=Delta*k*np.sqrt(max(0,p*(1-p)))
    assert abs(F)<=bound+1e-12 and abs(Delta*dn@n/2)<1e-12
    bounds.append(dict(p=float(p),F=float(F),bound=float(bound)))
# Exact moving-code quantum geometry dispersion after unitary gauge transform.
bands=[]
for M in (.5,1.,4.):
    for k in (.4,1.,2.,4.):
        Delta=1.;curv=1/M-k*k/(2*M*M*Delta)
        def H(p):return (p*I-k*X/2)@(p*I-k*X/2)/(2*M)+Delta*(I-Z)/2
        def elo(p):return np.linalg.eigvalsh(H(p))[0]
        pstar=np.sqrt(max(0,k*k/4-M*M*Delta*Delta/(k*k)))
        for p in (0.,.1,1.,pstar):
            pred=p*p/(2*M)+k*k/(8*M)+Delta/2-np.sqrt(Delta*Delta/4+(k*p/(2*M))**2)
            assert abs(elo(p)-pred)<1e-12
        h=1e-4;fd=(elo(h)+elo(-h)-2*elo(0))/(h*h)
        assert abs(fd-curv)<1e-4
        vec=np.linalg.eigh(H(pstar))[1][:,0];leak=abs(vec[1])**2
        bands.append(dict(M=M,k=k,curvature=curv,curvature_fd=fd,minimum_momentum=pstar,minimum_energy=float(elo(pstar)),p0_energy=float(elo(0)),minimum_syndrome=float(leak)))
# Local syndrome perturbations on repetition code: force blindness through distance−1.
blind=[]
for n in (3,5,7):
    D=2**n;Delta=1.;ids=np.arange(D);mask=D-1
    bits=((ids[:,None]>>np.arange(n))&1)
    E0=Delta*np.sum(bits[:,1:]!=bits[:,:-1],axis=1)
    V=np.zeros((D,D))
    for j in range(n):V[ids,ids^(1<<j)]=1
    half=np.arange(D//2)
    Bs=[]
    for parity in (-1,1):
        B=np.zeros((D,D//2));B[half,half]=1/np.sqrt(2);B[half^mask,half]=parity/np.sqrt(2)
        Bs.append((B.T@np.diag(E0)@B,B.T@V@B))
    for g in (.04,.08,.16):
        es=[];fs=[]
        for h,v in Bs:
            e,U=np.linalg.eigh(h+g*v)
            es.append(e[0]);fs.append(float(-U[:,0]@v@U[:,0]))
        split=abs(fs[0]-fs[1]);mean=np.mean(fs)
        blind.append(dict(n=n,g=g,energy_split=float(abs(es[0]-es[1])),common_force=float(mean),force_split=float(split),normalized_split=float(split/g**(n-1)),relative_split=float(split/mean)))
print(json.dumps(dict(logical_controls=len(logical),logical_max=max(logical),forces=forces,runs=runs,dissipation=diss,projector_bounds=bounds,geometric_bands=bands,force_blindness=blind),indent=2))
