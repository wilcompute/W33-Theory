"""All internal Landau levels in the squared Cartan response on the flat comparator."""
from pathlib import Path
import json
from math import factorial,exp
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

def conv(S,P):
    roots=np.sort(np.roots([1,-S,S*S/4,-P]).real)
    assert roots[0]>0 and min(np.diff(roots))>1e-6
    weights=[1/((x-y)*(x-z)) for x,y,z in [np.roll(roots,-i) for i in range(3)]]
    h=[1.]
    for i in range(1,16):
        h.append(S*h[-1]-(S*S/4*h[-2] if i>=2 else 0)+(P*h[-3] if i>=3 else 0))
    def value(t):
        if t<.15:return t*t*sum((-t)**i*v/factorial(i+2) for i,v in enumerate(h))
        return sum(w*exp(-t*x) for x,w in zip(roots,weights))
    assert abs(quad(value,0,np.inf,epsrel=1e-9)[0]*P-1)<1e-6 if P>.005 else True
    return roots,value

def run():
    M=np.array(json.loads(Path(__file__).with_name('toe_20261216_flux_minimum.json').read_text())['sample'])
    b,c=[np.sort(abs(np.linalg.eigvalsh(A))) for A in (M[0],M[0]-M[1])]
    assert np.allclose([b.prod(),c.prod()],[1,9])
    def grad(y,r,cut):
        p=.5-27*y
        _,f=conv(1,y)
        _,g=conv(3,p)
        def integrand(t):
            return 27*((1/np.tanh(t*b/r).prod()-1)*f(t)-9*(1/np.tanh(t*c/r).prod()-1)*g(t))
        # analytic zero level plus exponentially decaying remainder
        return 27/y-243/p+quad(integrand,cut,60*r,epsabs=2e-7,points=[.15] if .15<60*r else None)[0]
    out={}
    for r in [.1,1.,3.,10.]:
        vals=[]
        for cut in [1e-5,1e-7]:
            vals.append(brentq(lambda y:grad(y,r,cut),.001,1/54-1e-6,xtol=1e-13))
        assert abs(vals[1]-vals[0])<1e-6
        out[str(r)]=dict(y=vals,squares=conv(1,vals[1])[0].tolist(),old_gradient=grad(1/72,r,1e-7))
    return out
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
