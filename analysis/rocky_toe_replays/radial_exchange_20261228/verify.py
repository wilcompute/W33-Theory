"""Default suite requires NumPy and SciPy. --full adds compiled time evolution."""
from pathlib import Path
import subprocess
import sys
import json
import numpy as np

def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a: compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b): compare(x,y)
    elif isinstance(a,(int,float)):
        assert np.isclose(a,b,rtol=2e-5,atol=2e-6),(a,b)
    else: assert a==b

here=Path(__file__).resolve().parent
for name in ('register','reciprocal','supertrace','memory','threshold','sanity','transfer',
             'colored','firstlaw','soliton','independent','collapse'):
    if name=='collapse' and '--full' not in sys.argv: continue
    raw=subprocess.check_output([sys.executable,'-B',str(here/(name+'.py'))],cwd=here)
    if name!='independent':
        ref=json.loads((here/(name+'.json')).read_text())
        compare(json.loads(raw),ref)
    print(name,'passed',flush=True)
