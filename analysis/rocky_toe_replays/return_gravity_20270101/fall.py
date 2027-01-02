import sys
import itertools as it,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parent/x) for x in ('record_sector_20270101','exchange_hierarchy_20270101')]
from vacuum import coins,gaps,n
from sectors import dims,step
from scipy.integrate import quad
from scipy.special import ive
# Infinite simple cubic graph. Dispersion 6-2 sum cos p.
def green(x):
    y,err=quad(lambda t:np.prod(ive(x,2*t)),0,np.inf,epsabs=1e-12,epsrel=1e-11,limit=250)
    assert err<1e-10
    return y
def masses(t):
    return np.array([g[-1] for g in gaps(*coins(t,0))])
def logcharges(t):
    f=lambda h: np.log(masses(t*np.exp(h)))
    return (f(-.0004)-8*f(-.0002)+8*f(.0002)-f(.0004))/.0024
if __name__=='__main__':
    g=green([0,0,0])
    assert abs(6*(g-green([1,0,0]))-1)<1e-10
    out={}
    for r in [1,2,4,8,16,32,64]:
        val=green([r,0,0])
        force=(green([r-1,0,0])-green([r+1,0,0]))/2
        V=lambda x,y:green([x,y,0])
        tide=[V(r+1,0)+V(r-1,0)-2*val,2*(V(r,1)-val)]
        assert abs(tide[0]+2*tide[1])<1e-10
        out[r]=[4*np.pi*r*val,4*np.pi*r*r*force,*tide]
    sensitivity={r:logcharges(r).tolist() for r in [.2,.35,.5,.75]}
    assert np.ptp(sensitivity[.5])>2
    # Energy E²=N²m²+N^(2q) p². Compare passive and active fractional response.
    controls={}
    for q in [1,2]:
        rows=[]
        for m in list(masses(.5))+[0]:
            P=.15
            E=lambda N:np.hypot(N*m,N**q*P)
            numeric=(E(1.00001)-E(.99999))/.00002
            exact=(m*m+q*P*P)/E(1)
            assert abs(exact-numeric)<1e-9
            rows.append([float(m),float(numeric)])
        controls[q]=rows
    print(out[64],sensitivity[.5])
    (p/'fall.json').write_text(json.dumps(dict(green0=g,relative=out,charges=sensitivity,source=controls),indent=1)+'\n')
