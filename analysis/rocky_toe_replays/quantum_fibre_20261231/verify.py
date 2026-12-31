"""Replay in the repository with Python 3.11+, numpy, scipy, sympy."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import json,math,subprocess,sys
def compare(a,b):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y)
    elif isinstance(a,float):
        assert math.isclose(a,b,rel_tol=2e-5,abs_tol=1e-14),(a,b)
    else:assert a==b,(a,b)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    for name in ['fixed','spacetime','scalar','bank','wall','memory','tomography']:
        f=Path(__file__).with_name(name+'.py')
        a=json.loads(subprocess.check_output([sys.executable,'-B',str(f)]))
        b=json.loads(f.with_suffix('.json').read_text())
        if name=='spacetime':
            # QR proposals depend on BLAS. The script certifies its choice exactly.
            a.pop('minor_rows');b.pop('minor_rows')
        compare(a,b)
        print(name,'passed',flush=True)
