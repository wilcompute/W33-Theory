"""Exact conditional copy-symmetry example. No physical superpotential assumed."""
from pathlib import Path
import sympy as sp,json
data=json.loads(Path(__file__).with_name('toe_20261218_multiplicities.json').read_text())
xs=sp.symbols('x:6')
W=sp.prod(xs[i]+xs[i+1] for i in range(0,6,2))
Y=sp.prod(xs[i]-xs[i+1] for i in range(0,6,2))
v=dict(zip(xs,[1,-1]*3))
out=[]
for m in data:
    weights=m['witness']
    assert len(weights)==3 and all(t['copies']>=2 for t in weights)
    q=sp.Matrix([t['w'] for t in weights])
    assert sp.ones(1,3)*q==sp.zeros(1,16)
    assert all(W.diff(x).subs(v)==0 for x in xs)
    assert Y.subs(v)==8
    out.append(dict(model=m['model'],count=m['multi'],gradient=0,cartan=0,illustrative_cubic=8))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
