"""Python 3, NumPy, SciPy. Also uses the parallel Pass 13151 and Pass 13148 sources."""
from pathlib import Path
import numpy as np,sys,os,subprocess,json
root=Path(__file__).resolve().parent
def check(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:check(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):check(x,y)
    else:np.testing.assert_allclose(a,b,atol=2e-7,rtol=2e-5)
for name in ['pointer','dual','birth','events','flow','disturbed']:
    r=json.loads(subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=root,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')))
    check(json.loads((root/(name+'.json')).read_text()),r)
    print(name,'OK',flush=True)
