"""Use Python 3, NumPy and SymPy. No external inputs."""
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
    else:np.testing.assert_allclose(a,b,atol=2e-8,rtol=1e-6)
for name in ['kinematics','exceptional','finite','access','overlap','matter']:
    r=json.loads(subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=root,env=dict(os.environ,OPENBLAS_NUM_THREADS='1')))
    check(json.loads((root/(name+'.json')).read_text()),r)
    if name=='overlap':
        assert r[-2]['ricci']<.0002 and r[-2]['no_feedback']>.3 and r[-1]['ricci']>.8
    if name=='matter':
        assert r[-1]['residual']<.0007 and r[-1]['lift']<.0007 and r[-1]['wrong_lift']>.3
    print(name,'OK')
