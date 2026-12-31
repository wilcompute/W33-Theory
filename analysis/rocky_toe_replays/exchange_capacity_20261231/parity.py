"""A three-party diagonal echo and the same echo on nine Shor memory sites."""
import numpy as np,json
from itertools import product

def run():
    bits=np.array(list(product(range(2),repeat=9)))
    def Z(i):return 1-2*bits[:,i]
    parity=Z(0)*Z(3)*Z(6)
    mask=np.all(bits.reshape(-1,3,3)==bits[:,::3,None],axis=(1,2))
    K=np.stack([mask,mask*parity],1)/np.sqrt(8)
    X=np.array([[0.,1.],[1.,0.]])
    # All diagonal terms of degree at most two have scalar compression.
    for i,j in product(range(9),repeat=2):
        for p in (Z(i),Z(i)*Z(j)):
            C=K.T@(p[:,None]*K)
            assert np.max(abs(C-C[0,0]*np.eye(2)))<1e-13
    def energy(bits):
        m=np.zeros(len(bits))
        for r,k in zip((2,4,8),(0,3,6)):
            e=.1*bits[:,k];m+=np.sqrt(1-2*m/r)*e-e*e/(2*r)
        return m
    E=energy(bits)
    # toggling frames implemented by flipping entire blocks
    E+=.07*Z(0)+.15*Z(3)*Z(6)
    phases=[]
    for w in [(0,0,0),(1,1,0),(1,0,1),(0,1,1)]:
        flip=np.repeat(w,3)
        idx=(bits^flip)@(2**np.arange(8,-1,-1))
        phases.append(E[idx])
    avg=np.mean(phases,axis=0)
    mean=avg.mean();beta=avg@parity/len(parity)
    assert max(abs(avg-mean-beta*parity))<1e-14
    assert np.allclose(parity[:,None]*K,K@X)
    t=np.pi/(4*abs(beta))
    actual=np.exp(-1j*(avg-mean)*t)[:,None]*K
    goal=K@(np.eye(2)-1j*np.sign(beta)*X)/np.sqrt(2)
    err=float(np.max(abs(actual-goal)))
    assert err<1e-8
    return dict(beta=beta,pulse_duration=t,gate_error=err)
if __name__=='__main__':print(json.dumps(run(),indent=2))
