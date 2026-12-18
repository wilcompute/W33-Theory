"""Untwisted degree rule and exact conditional localized spurion examples."""
import sympy as s
import json
from pathlib import Path
from itertools import product
# L_i^2=-10, H^0(L_i)=H^0(L_i^*)=0 at invariant ample class.
h=[0,-2+10//2,0]
degrees=[(a,b) for a,b in product(range(3),range(2)) if a+b==1 and h[a]]
assert degrees==[(1,0)]
assert not any(tuple(map(sum,zip(*triple)))==(2,1) for triple in product(degrees,repeat=3))
# Three kinetic spaces have identical real Gram matrix, h in unnormalized coordinates.
def check(n,bulk):
    A=s.Matrix([[1,0,0,1],[0,1,0,1],[0,0,1,1]])[:,:n]
    G=A*A.T+bulk*s.eye(3)
    def H(h):
        Y=A*s.diag(*(A.T*s.Matrix(h)))*A.T
        return Y*G.inv()*Y.H*G.inv()
    u,d=H([1,2,4]),H([2,1+s.I,3-s.I])
    C=u*d-d*u
    assert s.re(C.det().expand())==0
    return dict(sites=n,bulk=bulk,det_u=str(u.det()),det_d=str(d.det()),CP=str(s.simplify(C.det())))
rows=[check(3,0),check(4,0),check(3,1),check(4,1)]
assert rows[0]["CP"]=="0" and rows[1]["CP"]=="434469*I/8"
print(rows)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(degrees=degrees,bulk_cubic=0,examples=rows),indent=2)+'\n')
