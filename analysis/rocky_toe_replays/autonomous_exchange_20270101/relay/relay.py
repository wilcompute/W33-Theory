"""Conditional Lorentz-equivariant recursive exchange schedules. Python+NumPy."""
import numpy as np, json, math
from pathlib import Path
rng=np.random.default_rng(20270101)
N=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
eta=np.diag([1.,1.,1.,-1.])
r=2/np.sqrt(6)
alpha=(1+1/np.sqrt(3))/2
def sq(x): return -np.einsum('...i,ij,...j->...',x,eta,x)
def basis(v,tau):
    u=v/tau
    # Columns: boost sends rest spatial basis to perpendicular frame.
    B=np.zeros((len(v),4,4))
    B[:,:3,:3]=np.eye(3)+np.einsum('ni,nj->nij',u[:,:3],u[:,:3])/(1+u[:,3,None,None])
    B[:,:3,3]=u[:,:3];B[:,3,:3]=u[:,:3];B[:,3,3]=u[:,3]
    return B
def unit(size):
    z=rng.normal(size=(size,3));return z/np.linalg.norm(z,axis=1)[:,None]
def split(v,tau,e=None):
    if e is None:e=unit(len(v))
    B=basis(v,tau)
    z=np.einsum('nij,nj->ni',B[:,:,:3],e)
    delta=tau/(2*np.sqrt(3))*z
    return np.column_stack([v/2+delta,v/2-delta]).reshape(-1,4)
def run():
    # Exact algebra tested numerically with full four-leg markers at random boosts.
    tests=[]
    for sign in [1,-1]:
        for trial in range(128):
            t=rng.uniform(.5,3); spatial=rng.normal(size=3)
            v=np.array([*spatial,np.sqrt(t*t+spatial@spatial)])[None,:]
            B=basis(v,t)[0]
            R=np.linalg.qr(rng.normal(size=(3,3)))[0];R[:,0]*=sign*np.linalg.det(R)
            n=N@R.T
            k=(t/4)*(np.column_stack([n,np.ones(4)])@B.T)
            C=np.column_stack([k[0]+k[1]-v[0]/2,k[0]+k[2]-v[0]/2,k[0]+k[3]-v[0]/2])
            G=C.T@eta@C
            vol=np.linalg.det(k)
            child=np.array([k[0]+k[1],k[2]+k[3]])
            tests.append([np.max(abs(sq(k))),np.max(abs(k.sum(0)-v)),
             abs(vol-sign*t**4/(48*np.sqrt(3))),np.max(abs(G-np.eye(3)*t*t/12)),
             np.max(abs(sq(child)-t*t/6)),
             np.linalg.det(np.column_stack([C,v[0]]))/vol])
    a=np.array(tests)
    assert np.max(a[:,:5])<1e-10 and np.max(abs(a[:,5]-2.))<1e-10
    # 256 independent trees, depth 11. Track exact theoretical second moment.
    K=256;D=11
    v=np.tile([0.,0,0,1],(K,1))
    table=[]
    max_interval_rel_error=0.;max_fraction=0.
    for d in range(1,D+1):
        tau=6**(-(d-1)/2)
        prev=v;v=split(v,tau)
        w=v.reshape(K,2**d,4)
        frac=(v[:,3]/np.repeat(prev[:,3],2))
        max_fraction=max(max_fraction,float(np.max(frac)))
        target=6**(-d)
        rel=np.max(abs(sq(v)/target-1))
        max_interval_rel_error=max(max_interval_rel_error,float(rel))
        m2=np.sum(w[:,:,3]**2,axis=1)
        exact=.75*(5/9)**d+.25*(1/3)**d
        mean=float(m2.mean());sem=float(m2.std(ddof=1)/np.sqrt(K))
        table.append(dict(depth=d,leaves=2**d,relative_proper_length=r**d,
          max_time_fraction=float(w[:,:,3].max()),mesh_upper=alpha**d,
          mean_collision=mean,sem_collision=sem,exact_collision=exact,
          zscore=(mean-exact)/sem if sem else 0.))
        assert np.max(abs(w.sum(1)-np.array([0,0,0,1])))<1e-12
        assert w[:,:,3].max()<=alpha**d+1e-12 and max_fraction<=alpha+1e-12
        assert abs(mean-exact)<5*sem+1e-12
    # Fair sign cannot be learned from pair-only path: explicitly couple positive/negative orientations by reflecting y (leaves chosen x split unchanged).
    # Full ordered frame instead records sign. Heralding statistics exact from prior volume code.
    # Exact coupling of opposite tetrahedral handedness with identical first split.
    refl=np.diag([1.,-1,1])
    refl_test=[]
    for j in range(128):
        R=np.linalg.qr(rng.normal(size=(3,3)))[0];R[:,0]*=np.linalg.det(R)
        plus=N@R.T;minus=N@refl@R.T
        dplus=np.linalg.det(np.column_stack([plus,np.ones(4)]))
        dminus=np.linalg.det(np.column_stack([minus,np.ones(4)]))
        refl_test.append([np.max(abs(plus[:2].sum(0)-minus[:2].sum(0))),abs(dplus+dminus)])
    assert np.max(refl_test)<1e-13
    # Stable log-domain uniform count-address path sampling, avoiding huge boosts.
    a0=1/np.sqrt(3)
    ell=((1+a0)*np.log(1+a0)-(1-a0)*np.log(1-a0)-2*a0)/(2*a0)
    exact_rapidity=np.log(np.sqrt(3/2))+ell
    logu=np.zeros(16384)
    logdensity=np.zeros_like(logu)
    clock=[]
    for d in range(1,1025):
        beta=np.sqrt(-np.expm1(-2*logu))
        X=rng.uniform(-1,1,len(logu))
        val=np.log1p(a0*beta*X)
        logdensity+=val;logu+=np.log(np.sqrt(3/2))+val
        assert np.min(logu)>=-1e-12
        if d in [16,64,256,1024]:
            clock.append(dict(depth=d,mean_log_density_rate=float(np.mean(logdensity)/d),
              sem_log_density_rate=float(np.std(logdensity,ddof=1)/np.sqrt(len(logu))/d),
              mean_log_u0_rate=float(np.mean(logu)/d),
              density_rate_quantiles=list(np.quantile(logdensity/d,[.05,.5,.95])),
              fraction_negative_density_rate=float(np.mean(logdensity<0))))
    assert abs(clock[-1]['mean_log_density_rate']-ell)<.002
    # Time-weighted paths: selecting the child proportional to its coordinate duration
    # tilts X density by (1+beta*X/sqrt(3))/2.
    ep=lambda x:x*x/2*np.log(x)-x*x/4
    timeell=(ep(1+a0)-ep(1-a0))/(2*a0)
    logu=np.zeros(16384);logdensity=np.zeros_like(logu);timeclock=[]
    for d in range(1,1025):
        beta=np.sqrt(-np.expm1(-2*logu))
        b=beta*a0
        u=rng.uniform(0,1,len(logu))
        # inverse CDF for tilted variable, stable form; b=0 works.
        X=(4*u-2+b)/(1+np.sqrt((1-b)**2+4*b*u))
        val=np.log1p(b*X)
        logdensity+=val;logu+=np.log(np.sqrt(3/2))+val
        if d in [16,64,256,1024]:
            timeclock.append(dict(depth=d,mean_log_density_rate=float(np.mean(logdensity)/d),
              sem_log_density_rate=float(np.std(logdensity,ddof=1)/np.sqrt(len(logu))/d),
              mean_log_u0_rate=float(np.mean(logu)/d),
              fraction_positive_density_rate=float(np.mean(logdensity>0))))
    assert abs(timeclock[-1]['mean_log_density_rate']-timeell)<.002
    p=.2222222222222222
    herald=[dict(relays=m,success=1-(1-p)**m) for m in [1,3,7,15,31,63]]
    return dict(marker_tests=len(tests),marker_max_residuals=list(np.max(a[:,:5],0)),
      triad_volume_ratio_max_error=float(np.max(abs(a[:,5]-2))),
      trees=K,depth=D,leaf_count=K*2**D,max_interval_relative_error=max_interval_rel_error,
      max_child_coordinate_time_fraction=max_fraction,coordinate_fraction_upper=alpha,
      table=table,heralding=herald,handedness_alias_tests=len(refl_test),
      max_handedness_alias_residual=float(np.max(refl_test)),
      count_clock_paths=len(logu),count_clock_depth=1024,
      asymptotic_log_density_rate=float(ell),asymptotic_log_u0_rate=float(exact_rapidity),
      count_clock=clock,time_weighted_clock=timeclock,time_weighted_log_density_rate=float(timeell),
      time_weighted_dyadic_dimension=float(1-timeell/np.log(2)))
if __name__=='__main__':
    result=run();print(json.dumps(result,indent=2));Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
