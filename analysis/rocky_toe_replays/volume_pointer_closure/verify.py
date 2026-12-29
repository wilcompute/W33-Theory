"""Run with Python 3, NumPy, SymPy. Uses the sibling overlap_shape_gravity octonion code."""
import json,subprocess,sys,os
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
def check(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:check(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):check(x,y)
    elif isinstance(a,str):assert a==b
    else:np.testing.assert_allclose(a,b,atol=5e-7,rtol=1e-6)
for name in ['records','threshold','triality','swap','fall','spectrum','bracket']:
    r=json.loads(subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=root,env=dict(os.environ,OPENBLAS_NUM_THREADS='1')))
    check(json.loads((root/(name+'.json')).read_text()),r)
    if name=='bracket':
        assert r[-1]['closure']<.0002 and r[-1]['unsigned']>1 and r[-1]['slow']>.04
    print(name,'OK',flush=True)
