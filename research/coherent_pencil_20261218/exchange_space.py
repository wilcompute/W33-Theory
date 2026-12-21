"""Falsifiers for two three-dimensional continuations, no continuum extrapolation."""
from itertools import product
from collections import Counter
import numpy as np
from eta_flags import build
import json

def cube():
    # open cube, each nearest-neighbor bond once
    edges=[(a,a+b) for a in range(8) for b in [1,2,4] if not a&b]
    rest=set(product(range(3),repeat=8))
    sizes=[]
    while rest:
        seed=min(rest)
        rest.remove(seed)
        todo=[seed]
        for x in todo:
            for i,j in edges:
                y=list(x)
                y[i],y[j]=(2*x[i]-x[j])%3,x[i]
                y=tuple(y)
                if y in rest:
                    todo.append(y)
                    rest.remove(y)
        sizes.append(len(todo))
    return Counter(sizes)

def main():
    # Basis L=(a,0), R=(0,-a), D=(-a,a) on one oriented bond.
    U=np.eye(3)[:,[2,0,1]]
    H=2*np.eye(3)-(1+1j)*U-(1-1j)*U.T
    assert np.allclose(np.linalg.eigvalsh(H),[0,3-np.sqrt(3),3+np.sqrt(3)])
    phi=np.array([1,-1j,0])
    assert np.allclose(H@phi,phi*np.array([1+1j,1-1j,0]))
    # In the scalar sign channels sigma=+1,-1. No destructive
    # interference between distinct outgoing adjacent pairs for L>=4.
    dark=[]
    phases=[1,1j,-1,-1j]
    for sign in [1,-1]:
        for p in product(phases,repeat=3):
            leak=sum(abs(H[2,0]+sign*t*H[2,1])**2 for t in p)
            energy=sum(4+2*(sign*t*H[0,1]).real for t in p)
            if leak<1e-10:dark.append((sign,[phases.index(t) for t in p],energy))
    assert len(dark)==2 and all(abs(e-6)<1e-9 for _,_,e in dark)
    # Independent flag registers, ordinary SWAP between neighboring cells.
    L=4*np.eye(192)-sum(np.eye(192)[list(g)] for g in build()[-1])
    w=np.linalg.eigvalsh(L)
    assert np.count_nonzero(abs(w)<1e-8)==1
    # Two-level hard-core mobile excitation on one bond.
    swap=np.eye(4)[:,[0,2,1,3]]
    h=2*(np.eye(4)-swap)
    assert np.array_equal(np.diag(h),[0,2,2,0])
    print(json.dumps(dict(cube_orbit_hist=cube(),leak_free_momenta=dark,
        projected_lower=12-6*np.sqrt(2),internal_gap=w[1],
        lowest_energies=[4*(1-np.cos(2*np.pi/n)) for n in [16,32,64,128]],
        contact_diagonal=h[3,3]-h[1,1]-h[2,2])))
if __name__=='__main__':main()
