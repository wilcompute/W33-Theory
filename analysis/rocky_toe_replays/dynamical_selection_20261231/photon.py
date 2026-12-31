"""Exact soft lift from independent link shifts; integer-motion differentiability obstruction."""
import numpy as np,json
TAU=2*np.pi
def wrap(a):return (a+np.pi)%TAU-np.pi
def curl(a):
    # shape (...,3,L,L,L)
    return np.stack([np.roll(a[...,k,:,:,:],-1,axis=-3+j)-a[...,k,:,:,:]-
                     np.roll(a[...,j,:,:,:],-1,axis=-3+k)+a[...,j,:,:,:]
                     for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]],axis=-4)
def adj(b):
    return np.stack([np.roll(b[...,j,:,:,:],1,axis=-3+k)-b[...,j,:,:,:]-
                     np.roll(b[...,k,:,:,:],1,axis=-3+j)+b[...,k,:,:,:]
                     for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]],axis=-4)
def div(b):return sum(np.roll(b[...,j,:,:,:],-1,axis=-3+j)-b[...,j,:,:,:] for j in range(3))
def grad(phi):return np.stack([np.roll(phi,-1,axis=-3+j)-phi for j in range(3)],axis=-4)
def potential(y):
    L=y.shape[-1]; q=np.exp(TAU*1j*np.fft.fftfreq(L))-1
    lam=np.abs(q[:,None,None])**2+np.abs(q[None,:,None])**2+np.abs(q[None,None,:])**2
    lam[0,0,0]=1
    return np.fft.ifftn(np.fft.fftn(adj(y),axes=(-3,-2,-1))/lam,axes=(-3,-2,-1)).real
def project(y):return curl(potential(y))
def lift(a,a_star,u):return a+TAU*np.floor((a_star-a)/TAU+u)
def frac(x): return x-np.floor(x)
def probe(L,n):
    f=np.zeros((3,L,L,L));f[1]=np.cos(TAU*n*np.arange(L)/L)[:,None,None];f/=np.linalg.norm(f);return f
def maxabs(x): return float(np.max(abs(x)))
rng=np.random.default_rng(736124)
cases=[]
for L,S in [(3,4000),(4,4000),(8,2500),(16,1500),(32,400)]:
    A=rng.normal(0,.8,(3,L,L,L));b=wrap(curl(A));a_star=potential(np.sin(b));m=curl(a_star)
    assert maxabs(div(m))<1e-12
    assert maxabs(m.sum(axis=(-3,-2,-1)))<1e-9
    fs=[probe(L,n) for n in (1,max(1,L//2))]
    gs=[adj(f) for f in fs]
    # exact deterministic conditional variance, and analytic centered mgf for 4 gauges
    variances=[];gaugeres=[];mgf_ratio=0
    for _ in range(4):
        phi=rng.uniform(-np.pi,np.pi,(L,L,L));a=wrap(A+grad(phi))
        z=(a_star-a)/TAU;p=frac(z)
        v=[float(TAU**2*np.sum(g*g*p*(1-p))) for g in gs]
        variances.append(v)
        assert all(vv <= np.pi**2*np.sum(g*g)+1e-12 for vv,g in zip(v,gs))
        for t in [.02,.1,.5,1.]:
            for g in gs:
                m0=t*TAU*g
                logmgf=np.sum(np.logaddexp(np.log1p(-p)-m0*p,np.log(p)+m0*(1-p)))
                up=.5*np.pi**2*t*t*np.sum(g*g)
                assert logmgf <= up+1e-11
                mgf_ratio=max(mgf_ratio,float(logmgf/up))
        phi0=rng.uniform(-np.pi,np.pi,(L,L,L));u=rng.random(a.shape)
        x=curl(lift(a,a_star,u))
        x0=curl(lift(wrap(A+grad(phi0)+grad(phi-phi0)),a_star,u))
        gaugeres.append(maxabs(x-x0))
    sums=np.zeros((len(fs),4));rmax=0.;dmax=0.;hmax=0.;mean_dev=0.
    for s0 in range(0,S,32):
        n=min(32,S-s0)
        ph=rng.uniform(-np.pi,np.pi,(n,L,L,L))
        a=wrap(A+grad(ph));u=rng.random(a.shape)
        B=curl(lift(a,a_star,u));eta=B-m
        rmax=max(rmax,maxabs(wrap(B-b)));dmax=max(dmax,maxabs(div(B)));hmax=max(hmax,maxabs(B.sum(axis=(-3,-2,-1))))
        for j,f in enumerate(fs):
            x=(eta*f).sum(axis=(-4,-3,-2,-1))
            sums[j]+=np.array([np.sum(x**q) for q in range(1,5)])
    assert rmax<1e-11 and dmax<1e-11 and hmax<1e-7 and max(gaugeres)<1e-10
    tests=[]
    for j,g in enumerate(gs):
        lam=float(np.sum(g*g));mom=sums[j]/S
        exact=(TAU**2/6)*lam
        fourthbound=16*(np.pi**2*lam)**2 # integrate two-sided subgaussian tail
        assert abs(mom[1]-exact)<.28*exact
        assert mom[3]<fourthbound
        tests.append(dict(lambda_=lam,expected_variance=exact,MC_variance=float(mom[1]),MC_mean=float(mom[0]),MC_fourth=float(mom[3]),fourth_bound=fourthbound))
    cases.append(dict(L=L,samples=S,modes=tests,max_wrap_error=rmax,max_div_error=dmax,max_harm_error=hmax,max_gauge_representative_error=max(gaugeres),max_logmgf_to_bound=mgf_ratio,conditional_variances=variances))
# Derivative obstruction: any coupling, any exact compact lift with mean m(A).
L=4;A=rng.normal(0,.8,(3,L,L,L));v=probe(L,1);g=curl(v);b=wrap(curl(A));base=potential(np.sin(b));r=project(np.cos(b)*g)-g
assert np.sum(g*r)<0
pmax=np.unravel_index(np.argmax(abs(r)),r.shape)
rows=[]
for t in [1e-1,1e-2,1e-3,1e-4,1e-5,1e-6]:
    other=potential(np.sin(curl(A+t*v)))
    dmean=curl(other-base);correction=(dmean-t*g)/TAU
    p=frac(correction);lower=TAU**2*p*(1-p)
    # link rounders coupled by using same uniforms; shifts in their means differ by other-base-tv
    mu=(other-base-t*v)/TAU
    pu=frac(mu);varlink=TAU**2*pu*(1-pu)
    # diagonals of C diag(varlink) C^T: 4 oriented link variances per face, independent
    achieved=np.stack([np.roll(varlink[k],-1,axis=j)+varlink[k]+np.roll(varlink[j],-1,axis=k)+varlink[j]
                         for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]])
    assert np.min(achieved-lower)>-1e-11
    rows.append(dict(t=t,universal_variance_lower=float(lower[pmax]),universal_derivative_noise=float(lower[pmax]/t**2),
        lower_over_t=float(lower[pmax]/t),predicted_coefficient=float(TAU*abs(r[pmax])),
        shared_rounding_variance=float(achieved[pmax]),total_variance_lower=float(lower.sum()),
        total_shared_variance=float(achieved.sum()),mean_derivative_residual=maxabs(dmean/t-g-r)))
assert abs(rows[-1]['lower_over_t']-rows[-1]['predicted_coefficient'])<1e-5
print(json.dumps(dict(cases=cases,derivative_obstruction=dict(gradient_inner=float(np.sum(g*r)),
    selected_plaquette=list(map(int,pmax)),r=float(r[pmax]),rows=rows)),indent=2))
