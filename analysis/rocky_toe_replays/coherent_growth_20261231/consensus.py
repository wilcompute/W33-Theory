"""Voter dynamics with a real orientation witness from the global channel."""
import numpy as np
from global_channel import torus,expand,exclusive
from itertools import product

def test():
    m = 4
    _,_,stars = torus(m)
    words,w = expand(*torus(m))
    p = w/w.sum()
    flags = np.column_stack([np.isin(words[:,j],exclusive(len(st))) for j,st in enumerate(stars)])
    a = p@flags
    moment = (flags.T*p)@flags
    corr = moment-np.outer(a,a)
    np.fill_diagonal(corr,0)
    # One directed neighbor comparison per fresh draw. A true flag identifies source sign.
    S = np.array(list(product(range(2),repeat=m)))
    P = np.zeros((len(S),len(S)))
    for i,s in enumerate(S):
        for source,direction in product(range(m),(-1,1)):
            target = (source+direction)%m
            dest = s.copy()
            dest[target] = s[source]
            k = dest@2**np.arange(m-1,-1,-1)
            P[i,k] += a[source]/(2*m)
            P[i,i] += (1-a[source])/(2*m)
    assert np.allclose(P.sum(1),1)
    F = np.linalg.inv(np.eye(len(S)-2)-P[1:-1,1:-1])
    prob = F@P[1:-1,-1]
    assert np.allclose(prob,S[1:-1]@a/a.sum())
    # Detailed balance is not a premise. Copying is a dissipative extra rule.
    return dict(flags=a.tolist(),max_cov=float(abs(corr).max()),mean_steps=float(F.sum()/len(F)),
                single_seed=prob[[7,3,1,0]].tolist(),worst_steps=float(F.sum(1).max()),
                symmetric_prior=float(prob.mean()))

if __name__=='__main__':
    print(test())
