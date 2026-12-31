"""Rerun all models and compare with portable tolerances."""
import json,math,os,subprocess,sys
from pathlib import Path
def compare(a,b,tol):
    if isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:compare(a[k],b[k],tol)
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):compare(x,y,tol)
    elif isinstance(a,float):
        assert math.isclose(a,b,abs_tol=tol,rel_tol=1e-4),(a,b)
    else:assert a==b,(a,b)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    os.environ['OPENBLAS_NUM_THREADS']='1'
    for name,tol in dict(fall=1e-8,shells=1e-10,radial=1e-8,moves=0,dilation=1e-10,wallmass=1e-10,star=2e-7,family=2e-7,mass=2e-7,spectral=1e-7,path=1e-9).items():
        f=Path(__file__).with_name(name+'.py')
        data=json.loads(subprocess.check_output([sys.executable,'-B',str(f)]))
        compare(data,json.loads(f.with_suffix('.json').read_text()),tol)
        print(name,'passed',flush=True)
