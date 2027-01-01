"""Oriented star code. Each new spoke is a possible environment shift."""
from itertools import product
import numpy as np


def test_star(l,transport=None):
    labels = np.array([(0,0),(1,0),(0,1),(1,1),(2,0),(0,2),(2,1),(1,2),(2,2)][:l])
    s = np.array(list(product(range(3),repeat=l-1)))
    neutral = np.c_[(-s.sum(axis=1))%3,s]
    code = neutral[np.all(neutral@labels%3==0,axis=1)]
    shifts = (code[:,None,:]+np.eye(l,dtype=int)[None,:,:])%3
    assert len(np.unique(shifts.reshape(-1,l),axis=0))==l*len(code)
    assert len(code)==3**(l-3)
    distance = int((code[1:]!=0).sum(axis=1).min())
    assert distance>=3
    # Full complex, off-diagonal environmental overlaps
    rng = np.random.default_rng(l)
    a = rng.normal(size=(l,l))+1j*rng.normal(size=(l,l))
    if transport is not None:
        a = transport
    K = a.conj().T@a
    u = np.exp(2j*np.pi*np.c_[np.zeros(len(s)),s]/3)
    env = u@a.T/np.sqrt(np.trace(K).real*len(s))
    chars = np.exp(2j*np.pi*(code[:,1:]@s.T%3)/3)
    # Check complementary channels by translation invariance in the code.
    complement = np.einsum('ax,xi,xj->aij',chars,env,env.conj(),optimize=True)
    assert abs(np.trace(complement[0])-1)<1e-12
    residual = float(np.max(abs(complement[1:])))
    assert residual<1e-12
    # A unitary Fourier-label permutation strips the environment syndrome.
    assert len(code)*l<=3**(l-1)<3*len(code)*l
    return dict(spokes=l,logical_trits=l-3,states=len(code),distance=distance,
                used_modes=len(code)*l,available=len(s),residual=residual)

def test():
    return [test_star(i) for i in (4,5,6,7,8)]
if __name__=='__main__':
    print(test())
