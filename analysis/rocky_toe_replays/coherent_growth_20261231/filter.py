"""Relational comparison on correlated syndrome flags with an explicit resource cost."""
from itertools import product
import numpy as np
from global_channel import torus,expand,exclusive

def test():
    m = 4
    _,_,stars = torus(m)
    words,w = expand(*torus(m))
    p = w/w.sum()
    flag = np.column_stack([np.isin(words[:,j],exclusive(len(st))) for j,st in enumerate(stars)])
    signs = np.array(list(product((-1,1),repeat=m)))
    # Compare an edge chosen uniformly. Swap antisymmetry sees a mismatch with probability 1/2.
    accept = []
    for s in signs:
        label = flag*s
        accept.append(1-.5*(p@np.mean(label!=np.roll(label,-1,axis=1),axis=1)))
    a = np.array(accept)
    joint = p@(flag & np.roll(flag,-1,axis=1))
    cuts = signs!=np.roll(signs,-1,axis=1)
    assert np.allclose(a,a[0]-cuts@joint/(2*m))
    assert np.array_equal(np.flatnonzero(np.isclose(a,a[0])),[0,15])
    rows = []
    for n in (0,10,100,300,1000):
        weights = a**n
        rows.append([n,float(weights.mean()),float((weights[0]+weights[-1])/weights.sum())])
    # No postselection: a pair-reset jump on a detected mismatch only if both active.
    # Corresponding diagonal generator has exactly two absorbing configurations.
    rate = cuts@joint/(2*m)
    assert np.count_nonzero(rate==0)==2
    # Skip comparisons with a missing witness. This preserves every aligned branch.
    gated = []
    for n in (10,100,300,1000):
        weights = (1-rate)**n
        gated.append([n,float(weights.mean()),float((weights[0]+weights[-1])/weights.sum())])
    # Use the diagonal mismatch cost, equivalently a compressed singlet penalty.
    # H = I - |ready><ready| plus the mean local mismatch cost.
    # Compress the spectral measure of the latter into its at most m+1 outcomes.
    gaps = []
    for s in signs:
        label = flag*s
        counts = ((label*np.roll(label,-1,axis=1))<0).sum(axis=1)
        hist = np.bincount(counts,weights=p,minlength=m+1)
        amp = np.sqrt(hist)
        H = np.diag(1+np.arange(m+1)/(2*m))-np.outer(amp,amp)
        gaps.append(float(np.linalg.eigvalsh(H)[0]))
    bound = float(rate[1:-1].min()/2)
    assert max(abs(gaps[0]),abs(gaps[-1]))<1e-10 and min(gaps[1:-1])>=bound
    return dict(finite_gap=min(gaps[1:-1]),lower_bound=bound,gated=gated,pair_flags=joint.tolist(),aligned_accept=float(a[0]),gap=float(rate[1:-1].min()),
                postselection=rows)

if __name__=='__main__':
    print(test())
