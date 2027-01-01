"""Independent dense six-carrier check of the transfer identity."""
from itertools import product, permutations
from math import factorial, prod, sqrt, comb
import numpy as np
from records import code


def volume(d):
    grid = np.arange(d**4).reshape((d,)*4)
    ident = np.eye(d**4)
    def swap(i,j):
        return ident[grid.swapaxes(i,j).ravel()]
    v = np.zeros_like(ident,dtype=complex)
    for h in range(4):
        i,j,k = [a for a in range(4) if a!=h]
        cycle = swap(i,j)@swap(j,k)
        v += (-1)**h*2j*(cycle-cycle.T)
    return v


def catalan(m):
    return comb(2*m,m)//(m+1)


def test():
    R,F = volume(2),volume(3)
    for v in [R,F]:
        assert np.array_equal(v@v@v,192*v)
    assert np.trace(R@R)==384
    # Row axes are R (first four, last two), column axes F likewise.
    for state in code(1,1):
        psi = np.zeros((64,729))
        for o,a in state.items():
            amp = a*sqrt(prod(map(factorial,o))/720)
            for seq in set(permutations([i for i,x in enumerate(o) for _ in range(x)])):
                r = sum((x%2)*2**(5-j) for j,x in enumerate(seq))
                f = sum((x//2)*3**(5-j) for j,x in enumerate(seq))
                psi[r,f] = amp
        assert np.isclose(np.linalg.norm(psi),1)
        u = np.kron(R,np.eye(4))@psi
        w = (psi.reshape(64,81,9).transpose(0,2,1)@F.T).transpose(0,2,1).reshape(64,729)
        assert np.linalg.norm(u+w)<1e-12
        assert np.isclose(np.vdot(u,w),-192*2*catalan(1)/catalan(3))
    return {2*m:-384*catalan(m-2)/catalan(m) for m in [3,6,9,24,100]}

if __name__=='__main__':
    print(test())
