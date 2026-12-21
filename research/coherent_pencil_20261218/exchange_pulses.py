"""Numerical positive-time control and exact C3 compensation on the four-defect module."""
import numpy as np
from scipy.optimize import least_squares
from itertools import product
import json
from exchange_control import moves

def model():
    u=np.array(list(product(range(3),repeat=2)))
    I=np.eye(9)
    w=np.exp(2j*np.pi/3)
    E=np.stack([w**u[:,0]*(u[:,1]==y)/np.sqrt(3) for y in range(3)],axis=1)
    R=[I[:,((u@g[:2,:2].T+g[:2,2])%3)@[3,1]] for g in moves(2)]
    H=np.array([2*I-(1+1j)*g-(1-1j)*g.T for g in R])
    return H,E

def fit(target,seq):
    H,E=model()
    hs=H[seq]
    d,v=np.linalg.eigh(hs)
    def stack(z):return np.r_[z.real.ravel(),z.imag.ravel()]
    def evalp(t,jac=False):
        U=(v*np.exp(-1j*t[:,None]*d)[:,None,:])@v.conj().transpose(0,2,1)
        after=[]
        x=E
        for a in U:
            x=a@x
            after.append(x)
        if not jac:return stack(x-E@target)
        L=np.eye(9)
        J=[]
        for i in reversed(range(len(U))):
            J.append(stack(L@(-1j*hs[i])@after[i]))
            L=L@U[i]
        return np.stack(J[::-1],axis=1)
    t=np.random.default_rng(523).uniform(.1,5,len(seq))
    result=least_squares(evalp,t,jac=lambda t:evalp(t,True),bounds=(0,12),
                         max_nfev=350,gtol=1e-12,ftol=1e-13,xtol=1e-13)
    assert np.linalg.norm(evalp(result.x))<1e-7
    return dict(times=result.x.tolist(),error=float(np.linalg.norm(evalp(result.x))),
        total=float(result.x.sum()),time_offset_error=float(np.linalg.norm(evalp(result.x+.0001))))

def main():
    # A regular spectator is necessary and sufficient for equivalent total C3 actions.
    j=np.arange(3)
    q=np.array([1,0,0])
    shift=(j-q)%3
    perm=[3*i+(a+shift[i])%3 for i in j for a in j]
    assert all((i+a)%3==(q[i]+perm[3*i+a]%3)%3 for i in j for a in j)
    assert all(perm[3*i+a]//3==i for i in j for a in j)
    # Same clock spectrum (i=0,1,2) in the two chosen bases.
    seq=np.array([0,1,2,1]*11)
    targets=dict(shift=np.roll(np.eye(3),1,axis=0),
                 quadratic=np.diag(np.exp(2j*np.pi*q/3)),
                 reflection=np.eye(3)[:,[0,2,1]])
    print(json.dumps(dict(sequence=seq.tolist(),spectator=list(map(int,perm)),
        **{k:fit(g,seq) for k,g in targets.items()})))
if __name__=='__main__':main()
