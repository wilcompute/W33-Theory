"""Replay four-diamond curvature, calibrated Poisson noise, and exact density ambiguity."""
from math import factorial, exp
import json
import numpy as np

# F=e^(κuv), |u|,|v|<=h. Alternating sign corresponds to off-diagonal boxes.
def volume(k,h):
    z=k*h*h
    return h*h/2*sum(z**j/(factorial(j)*(j+1)**2) for j in range(24))

def exact(k,h):
    p,m=volume(k,h),volume(-k,h)
    return 8*np.log(p/m)/(p+m)

def sampler(k,h,rho,seed):
    p,m=volume(k,h),volume(-k,h)
    means=rho*np.array([p,p,m,m])
    rng=np.random.default_rng(seed)
    count=rng.poisson(means,(32000,4)).astype(float)
    assert np.min(count)>0
    est=8*rho*(np.log(count[:,:2]).sum(axis=1)-np.log(count[:,2:]).sum(axis=1))/count.sum(axis=1)
    return dict(h=h,rho=rho,mean_min_count=min(means),mean=float(np.mean(est)),
                sd=float(np.std(est,ddof=1)),leading_sd=float(np.sqrt(128/(rho*h**6))),
                exact=float(exact(k,h)))

def main():
    k=.7
    hs=[.5,.25,.125,.0625]
    continuum=[dict(h=h,curvature=float(exact(k,h))) for h in hs]
    assert abs(continuum[-1]["curvature"]-4*k)<.000003
    good=[sampler(k,h,32*h**(-8),i+65405) for i,h in enumerate(hs)]
    bad=[sampler(k,h,32*h**(-4),i+65405) for i,h in enumerate(hs)]
    assert all(good[i+1]["sd"]<good[i]["sd"]*.6 for i in range(3))
    assert all(bad[i+1]["sd"]>bad[i]["sd"]*1.7 for i in range(3))
    # Explicit uniform shared process under flat F=1,ρ=ρ0 and curved
    # F=exp(κuv),ρ=ρ0 exp(−κuv); exact equality is analytic, this is a replay.
    xy=np.random.default_rng(991).uniform(-1,1,(500,2))
    causal=(xy[:,None]<xy[None,:]).all(axis=2)
    curved=np.exp(k*xy[:,0]*xy[:,1])
    assert np.max(np.abs(curved*np.exp(-k*xy[:,0]*xy[:,1])-1))<5e-16
    for h in [.9,.6,.3]:
        idx=np.nonzero((np.abs(xy)<h).all(axis=1))[0]
        assert (causal[np.ix_(idx,idx)] == (xy[idx,None]<xy[None,idx]).all(axis=2)).all()
    # Flat control with nonconstant but factorized F, where volume ratios
    # cancel exactly despite each side's very different counting intensity.
    Fprod=lambda a,b: np.array([exp(a+b),exp(a)*exp(-b),exp(-a)*exp(b),exp(-a-b)])
    assert all(abs(float(np.log(v[0]*v[3]/(v[1]*v[2]))))<1e-14
               for v in [Fprod(4,9),Fprod(.3,.7),Fprod(-7,12)])
    print(json.dumps(dict(kappa=k,true_center_curvature=4*k,continuum=continuum,
       shrinking_noise=good,growing_noise=bad,
       coupled_flat_curved_poset_points=500,coupled_order_pairs=int(np.sum(causal))),indent=2))

if __name__=='__main__': main()
