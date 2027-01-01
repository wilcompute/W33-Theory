"""Feedback that exports a disagreement bit, never the sign. Exact four-site channel."""
import numpy as np
from itertools import product
from global_channel import torus,expand,exclusive

def test():
    n = 4
    _,_,stars = torus(n)
    words,w = expand(*torus(n))
    flags = np.column_stack([np.isin(words[:,j],exclusive(len(st))) for j,st in enumerate(stars)])
    rates = (w/w.sum())@(flags & np.roll(flags,-1,axis=1))
    configs = np.array(list(product([0,1],repeat=n)))
    I = np.eye(2**n)
    flip = I[::-1]
    # Poisson attempt per bond, control and target interchanged equiprobably
    generator = np.zeros((4**n,4**n))
    classical = generator.copy()
    for j,a in enumerate(rates):
        k = (j+1)%n
        diff = np.diag((configs[:,j]!=configs[:,k]).astype(float))
        same = I-diff
        for t in (j,k):
            jump = I[np.arange(len(I))^(1<<(n-1-t))]@diff
            assert np.allclose(same@same+jump.T@jump,I)
            assert np.allclose(jump@flip,flip@jump)
            step = np.kron(same,same)+np.kron(jump,jump)
            generator += (a/2)*(step-np.eye(len(step)))
            # Discard the sign of a resolving measurement, which destroys coherence.
            resolved = np.zeros_like(step)
            for b in [0,1]:
                R = np.diag((configs[:,j]==b).astype(float))
                resolved += step@np.kron(R,R)
            classical += (a/2)*(resolved-np.eye(len(step)))
    target = (I[0]+I[-1])/np.sqrt(2)
    rho = np.ones_like(I)/len(I)
    assert np.allclose(generator@np.outer(target,target).ravel(),0)
    assert np.allclose(generator.T@flip.ravel(),0)
    vals = np.linalg.eigvals(generator)
    assert (abs(vals)<1.e-9).sum()==4
    def trajectory(G):
        # Uniformization, h = inverse total attempt rate.
        C = np.eye(len(G))+G/rates.sum()
        out = {}
        for steps in [10,50,200,500]:
            state = (np.linalg.matrix_power(C,steps)@rho.ravel()).reshape(I.shape)
            assert np.isclose(state.trace(),1) and np.linalg.eigvalsh(state).min()>-1e-10
            out[steps] = [float(state[0,0]+state[-1,-1]),float(target@state@target)]
        return out
    a,b = trajectory(generator),trajectory(classical)
    assert a[500][1]>.999999 and abs(b[500][1]-.5)<1.e-7
    return dict(quantum=a,sign_readout=b,gap=float(-max(v.real for v in vals if abs(v)>1e-9)))
if __name__=='__main__':
    print(test())
