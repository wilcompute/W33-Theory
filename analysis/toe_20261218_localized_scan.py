"""Exact scan of a fourth real localized direction, fixed complex Higgs pair."""
import sympy as s
import json,itertools,math
from pathlib import Path
def test(p):
    A=s.eye(3).row_join(s.Matrix(p))
    g=(A*A.T).inv()
    def H(h):
        y=A*s.diag(*(A.T*s.Matrix(h)))*A.T
        return y*g*y.H*g
    u,d=H([1,2,4]),H([2,1+s.I,3-s.I])
    return str(s.simplify((u*d-d*u).det()))
out={}
for p in itertools.product(range(-2,3),repeat=3):
    if math.gcd(*p)!=1 or next(x for x in p if x)<0:continue
    out[str(p)]=test(p)
print(len(out),sum(x!='0' for x in out.values()),flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')

