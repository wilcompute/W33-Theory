"""Compare fresh numerical outputs against the archived run."""
import pathlib,os,sys,subprocess,json
import numpy as np
home=pathlib.Path(__file__).resolve().parent
def compare(a,b):
    if isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,(float,int)):np.testing.assert_allclose(a,b,atol=2e-7,rtol=2e-6)
    else:assert a==b
for stem in ['two_laws','geometry','records','tomography','brackets']+(['sweep'] if '--full' in sys.argv else []):
    output=subprocess.check_output([sys.executable,stem+'.py'],cwd=home,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
    compare(json.loads(output),json.loads((home/(stem+'.json')).read_text()))
    print(stem,'OK',flush=True)
