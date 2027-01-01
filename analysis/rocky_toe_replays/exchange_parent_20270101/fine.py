"""Resolve the coarse-grid miss at d=1/20. Change only the M grid."""
import probe
from types import FunctionType
import numpy as np
class Grid:
    def __getattr__(self,key):
        return getattr(np,key)
    def logspace(self,a,b,n):
        assert (a,b,n)==(16.3,17.7,29)
        return np.logspace(a,b,281)
def run(job):
    f=probe.own.job
    z=FunctionType(f.__code__,dict(f.__globals__,np=Grid()))(job)
    rows=[r for r in z.pop('rows') if .025<r['neutrino']<.1]
    z['best']=min(rows,key=lambda r:r['miss'],default=None)
    z['passes']=[r for r in rows if r['miss']<.5]
    return z
if __name__=='__main__':
    jobs=[(d,f,2/5) for d in (.04,.05,.06,.07) for f in (.14,.18,.24)]
    with probe.ProcessPoolExecutor(3) as pool:
        data=list(pool.map(run,jobs))
    for z in data:
        print(z['d'],z['f'],len(z['passes']),z['best'])
    (probe.here/'fine.json').write_text(probe.json.dumps(data,indent=2)+'\n')
