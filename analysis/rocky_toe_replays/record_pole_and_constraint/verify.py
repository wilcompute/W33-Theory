"""Run from anywhere with Python, NumPy, SymPy and SciPy."""
from pathlib import Path
import subprocess,sys,json,os
import numpy as np
here=Path(__file__).resolve().parent
def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif isinstance(a,str):assert a==b
    else:np.testing.assert_allclose(a,b,rtol=1.e-6,atol=5.e-8)
for name in ['pole','cone','causal_fit','beams','scalar_bound','shared','walk','world','inertia','phase','stationary']:
    r=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=here,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
    compare(json.loads((here/(name+'.json')).read_text()),json.loads(r))
    print(name,'OK',flush=True)
