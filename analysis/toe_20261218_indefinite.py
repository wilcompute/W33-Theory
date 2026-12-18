"""Finite nonunitary global conformal algebra and a constraint test."""
import numpy as np,json
from pathlib import Path
def test(n):
    # Highest weight n in half-integer convention.
    H=np.diag(2*np.arange(n+1)-n)
    A=np.diag(n-np.arange(n),-1)
    B=-np.diag(np.arange(1,n+1),1)
    from math import comb,lcm
    singlet=np.diag([(-1)**i*comb(n,i) for i in range(n+1)])
    scale=lcm(*map(int,singlet.diagonal()))
    g=np.diag(scale//singlet.diagonal())
    assert np.array_equal(A.T@g,g@B)
    assert np.array_equal(H@A-A@H,2*A)
    assert np.array_equal(A@B-B@A,-H)
    assert np.array_equal(H@B-B@H,-2*B)
    # Any generator-invariant physical subspace containing a weight line
    # contains the entire irreducible ladder.
    assert all(np.diag(A,-1)) and all(np.diag(B,1))
    # In a doubled representation, keep the diagonal singlet.
    I=np.eye(n+1,dtype=np.int64)
    v=np.fliplr(singlet).ravel()
    for X in (A,B,H):
        assert not ((np.kron(I,X)+np.kron(X,I))@v).any()
    return dict(n=n,negative=int((g.diagonal()<0).sum()),singlet_norm=int(v@np.kron(g,g)@v))
rows=[test(n) for n in range(1,11)]
print(rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
