"""Negative order denotes primitive characters. Full orbit as a normalized flavor trace in V0 only. No new threshold model."""
import probe
import numpy as np
from types import FunctionType
class Trace:
    def __init__(self,n):
        self.n=n
    def __getattr__(self,k):
        return getattr(np,k)
    def cos(self,x):
        # Isolate the partner coefficient. Other cosines have a weight axis.
        if x.ndim==1:
            assert np.allclose(x,2*np.pi*probe.own.F.KK/self.n)
            if self.n<0:
                ks=[k for k in range(-self.n) if np.gcd(k,self.n)==1]
                return np.cos(np.outer(x,ks)).mean(1)
            return (probe.own.F.KK%self.n==0).astype(float)
        return np.cos(x)
def run(job):
    n,f=job
    fn=probe.own.job
    z=FunctionType(fn.__code__,dict(fn.__globals__,np=Trace(n)))((1/n,f,.4))
    z.pop('rows')
    z['trace_order']=n
    del z['d']
    return z
if __name__=='__main__':
    with probe.ProcessPoolExecutor(3) as pool:
        data=list(pool.map(run,[(n,f) for n in (5,10,20,-20) for f in (.14,.18,.24)]))
    for z in data: print(z['trace_order'],z['f'],z['forces'],z['turn'],z['light'])
    (probe.here/'trace_clock.json').write_text(probe.json.dumps(data,indent=2)+'\n')
