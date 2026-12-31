import json, math
import numpy as np
from itertools import product

def moments(X,logw):
    w=np.exp(logw-logw.max()); w/=w.sum()
    v=(X.T*w)@X
    return v,w

def exact(beta,G):
    G=np.array(G,dtype=float); r=len(G)
    D=np.linalg.inv(G)
    S=np.linalg.cholesky(G).T
    Si=np.linalg.inv(S)
    X=np.array(list(product(range(-40,41),repeat=r)),dtype=float)
    n=X@S.T
    q=X@Si
    K,w=moments(n,-np.sum(n*n,axis=1)/(2*beta))
    C,v=moments(q,-2*np.pi**2*beta*np.sum(q*q,axis=1))
    err=np.max(np.abs(K-beta*np.eye(r)+4*np.pi**2*beta**2*C))
    assert err<2e-12
    assert np.linalg.eigvalsh(K).min()>=-1e-12
    assert np.linalg.eigvalsh(K).max()<=beta+1e-12
    p=np.sum(v[np.abs(X[:,0])>=1]); assert p<=2*math.exp(-math.pi**2*beta/3)
    if r==2:
        both=np.sum(v[np.all(X!=0,axis=1)])
        assert both<=(2*math.exp(-math.pi**2*beta/8))**2
    else:both=None
    var=np.sum(v*X[:,0]**2)
    assert var<=eps(beta)
    return {'normalized_primal_K_eigenvalues':(np.linalg.eigvalsh(K)/beta).tolist(),
            'poisson_covariance_error':float(err),'defect_probability':float(p),
            'defect_second_moment':float(var),'two_defects_probability':None if both is None else float(both)}
def eps(beta):
    return 2*sum((2*r-1)*math.exp(-math.pi**2*beta*r*r/3) for r in range(1,100))
def bounds(beta,L,eta=.1):
    V=L**4;e=eps(beta)
    all_prob=min(1.,8*V*math.exp(-math.pi**2*beta/3))
    minimum=max(0.,1-4*math.sqrt(all_prob))
    # Low-mode count <= (2 floor(L sqrt(delta)/4)+1)^4-1; 3 per momentum.
    def bad(delta):
        low=min(V-1,(2*math.floor(L*math.sqrt(delta)/4)+1)**4-1)
        high=16*math.pi**2*beta*V*e/(eta*delta)
        return min(1.,(3*low+high)/(3*(V-1)))
    ds=np.geomspace(1e-14,16,2000)
    d=min(ds,key=bad)
    return {'whole_nonzero_momentum_normalized_lower':minimum,
        'joint_path_branching_factor':28*math.exp(-math.pi**2*beta/8),
        'expected_defect_norm_squared_bound_per_cube':e,
        'bad_mode_fraction_upper':bad(d),'optimized_cut':float(d)}
out={'exact_two_cube':{str(beta):exact(beta,[[6,-1],[-1,6]]) for beta in [.5,1,2,4,8,16]},
     'exact_one_cube':{str(beta):exact(beta,[[6]]) for beta in [.5,1,2,4,8,16]},
     'large_volume_analytic_bounds':{str(beta):{str(L):bounds(beta,L) for L in [16,64,256,1024,4096]} for beta in [2,4,8,16,24,32]}}
print(json.dumps(out,indent=2))
