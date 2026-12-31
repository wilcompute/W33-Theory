"""Exact history degeneracies and unitary evolution in the normalized history sector."""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply

from auto import moves
from collections import Counter
def test():
    z=tuple(range(4))
    layer=Counter({(z,0):1})
    for d in range(1,33):
        new=Counter()
        for (s,n),num in layer.items():
            for i,F,t in moves(s):new[t,n+1+len(F)]+=num
        layer=new
        assert sum(k*2.**(-(n+int(s.count(4)==2))/2) for (s,n),k in layer.items())==1
    # Trees of distinct marked histories, keeping all branch choices.
    L=384
    H=diags([np.ones(L-1)]*2,[-1,1],shape=(L,L),format='csr')
    psi=np.eye(1,L,0).ravel().astype(complex)
    # After first step, each pair from state 1 costs 8 or 6 ticks.
    depths=np.arange(L)
    ticks=6.5*(depths//2)+4*(depths%2)
    # even depth ends after half an excursion
    ticks[2::2]+=.75
    bits=.5*(ticks+.75*((depths%2==0)&(depths>0)))
    # state 2 at even depth indicates previous excursion ended there
    exact=sum(k*n*2.**(-(n+int(s.count(4)==2))/2) for (s,n),k in layer.items())
    assert exact==ticks[32]
    out={}
    for t in (1,4,16,64):
        a=expm_multiply(-1j*t*H,psi)
        p=abs(a)**2
        assert abs(p.sum()-1)<1e-11
        undo=expm_multiply(1j*t*H,a)
        assert np.linalg.norm(undo-psi)<1e-9
        out[t]=dict(depth=float(p@depths),ticks=float(p@ticks),path_bits=float(p@bits),
                    reset_error=float(np.linalg.norm(undo-psi)),far_tail=float(p[-20:].sum()))
    return dict(distinct_at_depth_32=sum(layer.values()),evolution=out)
