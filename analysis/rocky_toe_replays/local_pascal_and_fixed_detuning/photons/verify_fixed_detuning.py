"""Finite oscillator sanity check; proof in README applies to full lattice."""
import json
from math import sqrt
import numpy as np
from scipy.linalg import eigh

def probe(w, h, g, D, N):
    a=np.diag(np.sqrt(np.arange(1,N)),1)
    q=(a+a.T)/sqrt(2*w)
    qp,O=eigh(q)
    phase=(O*np.exp(2j*g*w*qp))@O.T
    flip = D/2*np.eye(N)+h*phase
    free=np.diag(w*(np.arange(N)+.5))
    H=np.block([[free,-flip],[-flip.conj().T,free]])
    e,V=eigh(H)
    p=np.abs(V[:,1:].conj().T @ np.kron(np.eye(2),q) @ V[:,0])**2
    z=e[1:]-e[0]
    x=z/w
    prob=2*z*p
    delta=4*h*g*g
    eta=.25
    a=sqrt(delta/eta)
    lo=(sqrt(4+a*a)-a)/2
    hi=1/lo
    band=(x>=lo)&(x<=hi)
    residue=2*w*np.sum(p[band])
    transfer=[(1+s*s)*np.sum(prob/(x*x+s*s)) for s in [0,.25,1,4]]
    mean2=prob@(x*x)
    spread=prob@((x-1/x)**2)
    tol=5e-8
    assert abs(sum(prob)-1)<tol
    assert max(transfer)<1+tol and mean2<1+delta+tol
    assert spread<delta+tol
    assert sum(prob[band])>=1-eta-tol
    assert residue>=(1-eta)/hi-tol
    assert 2*w*sum(p)<1+tol
    def val(v):return round(float(v),10)
    return dict(omega=w,h=h,g=g,Delta=D,N=N,delta=val(delta),
        window=[val(lo),val(hi)],band_energy_probability=val(sum(prob[band])),
        scaled_magnetic_residue=val(residue),euclidean_ratios=list(map(val,transfer)),
        scaled_energy_second_moment=val(mean2),inverse_balanced_spread=val(spread))

if __name__=='__main__':
    print(json.dumps([probe(w,h,.37,4,70) for w in [.08,.24,.7]
                      for h in [.06,.3,.8]],indent=2))
