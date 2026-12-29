"""Recompute the packet with Python 3.10+, NumPy and SymPy, including the sampling controls."""
import json,subprocess,sys,os
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
def check(a,b,name):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:check(a[k],b[k],name)
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):check(x,y,name)
    elif isinstance(a,str):assert a==b
    else:np.testing.assert_allclose(a,b,atol=2.e-4 if name=='noise' else 2.e-6,rtol=2.e-6)
for name in ['phases','composition','cloud','coherent','walk','channels','dark_wave','record_bracket','inverse','bending','noise']:
    r=json.loads(subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=root,env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1')))
    check(json.loads((root/(name+'.json')).read_text()),r,name)
    if name=='inverse':assert r[-1]['expected_error']<1e-9 and r[-1]['no_volume']>.9
    if name=='cloud':assert max(x['spectrum_error'] for x in r[3::4])<.01
    if name=='bending':assert r[-1]['difference']<1e-6
    print(name,'OK',flush=True)
