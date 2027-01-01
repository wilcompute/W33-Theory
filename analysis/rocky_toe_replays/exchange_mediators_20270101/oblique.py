"""All four varying axes, including a lapse and oblique momenta."""
import numpy as np,json
from pathlib import Path
from numpy.polynomial.legendre import leggauss
def calc(n,t,q,b,a):
    p=(n/np.pi*np.sin(np.pi*np.arange(n)/n))**2
    z=np.exp(-t*p)
    mu=z@p/z.sum()
    var=z@(p-mu)**2/z.sum()
    S=b.sum()
    B=b@b
    loc=-t*mu*B+t*t*(var*B+(mu*S)**2)
    u,w=leggauss(20)
    ratio=np.ones(len(u))
    means=np.zeros(len(u))
    variances=means.copy()
    direct=0.
    for k,r in zip(q,b):
        y=np.roll(p,-k)
        weights=np.exp(-t*((1+u[:,None])*p+(1-u[:,None])*y)/2)
        den=weights.sum(1)
        V=-r*(p+y-p[k])-a*S*p[k]/2
        m=weights@V/den
        means+=m
        variances+=weights@(V**2)/den-m**2
        ratio*=den/z.sum()
        direct+=(1+np.cos(2*np.pi*k/n))*r*r*mu/2+a*a*S*S*p[k]/8
    dyn=-t*direct+t*t/8*(w@(ratio*(means**2+variances)))
    expected=(q*q)@((S-b)**2-(B-b*b)-1.5*(a-1)**2*S*S)
    return float(12*(dyn-loc)/t),float(expected)
rng=np.random.default_rng(83)
out=[]
for n in (256,1024,4096,16384):
    records=[]
    for k in range(12):
        q=np.array([1,2,1,0]) if k<6 else np.array([1,1,1,1])
        b=np.random.default_rng(k).normal(size=4)
        b/=np.linalg.norm(b)
        for a in (0.,1.,2.):
            records.append(calc(n,2/n,q,b,a))
    err=np.max(np.abs(np.diff(records,axis=1)))
    print(n,err)
    out.append([n,records])
assert err<.08
x=(4*np.array(out[-1][1])-np.array(out[-2][1]))/3
res=float(np.max(abs(x[:,0]-x[:,1])))
print('extrapolated',res)
assert res<.0001
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
