"""Bounded-strength autonomous Heawood clock: deterministic controls and quenched replay."""
import json
from math import pi, comb, cos, sqrt
import numpy as np
from scipy.linalg import eigh_tridiagonal

D=181
SEED=20261205
DRAWS=128

def pst(N):
    b=np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))
    Tmax=pi*max(b)/2
    return b/max(b),Tmax

def probability(a,T,first=D):
    val,V=eigh_tridiagonal(np.zeros(len(a)+1),a)
    t=np.atleast_1d(T)
    out=V[first:]@(V[0,:,None]*np.exp(-1j*val[:,None]*t[None,:]))
    return np.sum(np.abs(out)**2,axis=0)

def iid_control(name,a,T,draws):
    stats={}
    for e in (.0,.01,.025,.05,.10,.20):
        b=a[None,:]*(1+e*draws[:,:len(a)])/(1+e)
        assert np.max(np.abs(b))<=1
        times=np.asarray([.93,1,1.07])*T*(1+e)
        arr=np.array([probability(x,times) for x in b])
        stats[str(e)]={
        'times':list(times),'mean':list(np.mean(arr,axis=0)),
        'p05':list(np.quantile(arr,.05,axis=0)),'minimum':list(np.min(arr,axis=0))}
    return {'name':name,'len_links':len(a),'clean_time_g_equals_one':T,'stats':stats}

def global_drift_failure(M,e):
    q=cos(pi*e/2)**2
    return sum(comb(M,l)*q**l*(1-q)**(M-l) for l in range(D))

def iid_falloff_coefficient(a,T):
    val,V=eigh_tridiagonal(np.zeros(len(a)+1),a)
    dv=val[:,None]-val[None,:]
    # Exact integral of exp(i dv t), numerically stable also at dv=0.
    F=T*np.exp(.5j*dv*T)*np.sinc(dv*T/(2*pi))
    M=V.T
    req=F@(M*V[0,:,None])
    derivE=a*(M[:,:-1]*req[:,1:]+M[:,1:]*req[:,:-1])
    deriv=(-1j)*(V@(np.exp(-1j*val*T)[:,None]*derivE))
    # |proximal loss|^2 for perfect transfer; with padding clean wrong amplitude is zero.
    coef=np.sum(abs(deriv[:D])**2)/3
    common=np.linalg.norm(np.sum(deriv[:D],axis=1))**2
    return coef,common

def main():
    rng=np.random.default_rng(SEED)
    draws=rng.uniform(-1,1,(DRAWS,241))
    out={'seed':SEED,'draws':DRAWS,'engineered_transfer_and_padding':[],
         'no_probability_claim_beyond_assumed_ensemble':True}
    for n in (181,191,211,241):
        a,T=pst(n)
        assert abs(T-pi*(n+1)/4)<1e-12
        assert abs(probability(a,T)[0]-1)<2e-14
        b=iid_control('PST',a,T,draws)
        iid,common=iid_falloff_coefficient(a,T)
        b.update({'iid_uniform_eps_squared_failure_coefficient':iid,
                  'shared_uniform_bias_squared_failure_coefficient':common,
                  'shared_drift_failures':{str(e):global_drift_failure(n,e) for e in (.01,.025,.05,.10)}})
        if n==D: assert abs(common-pi*pi*n/4)<1e-8
        else: assert common<1e-22
        out['engineered_transfer_and_padding'].append(b)
    # Simple boundary flattening: chosen once from clean playback, not retuned to disorder.
    N=D
    a=np.ones(N)
    a[[0,-1]]=.35
    a[[1,-2]]=.75
    T=.6845864661654135*pst(N)[1]
    out['boundary_flattened']=iid_control('two modified links at each boundary',a,T,draws)
    clean=out['boundary_flattened']['stats']['0.0']['mean'][1]
    assert .95<clean<.96
    out['small_adversarial_bound_example']={
        'relative_bond_error':.001,'success_lower_bound':cos(.001*pi*D/2)**2}
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
