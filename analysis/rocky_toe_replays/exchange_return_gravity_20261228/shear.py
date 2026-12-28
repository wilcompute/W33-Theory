"""Exact (to quadrature) second-order lattice return response per unit site."""
import json
import numpy as np
from scipy.special import ive
from scipy.integrate import quad


def moments(t):
    a,b,c=ive(np.arange(3),2*t)
    return 2*(1-b/a),2+2*c/a-4*(b/a)**2


def response(t,q):
    m,v=moments(t)
    def difference(y):
        r=np.sqrt(1-4*y*(1-y)*np.sin(q/2)**2)
        return np.expm1(2*t*(r-1)+np.log(ive(0,2*t*r)/ive(0,2*t)))
    delta=quad(difference,0,1,epsabs=1e-15)[0]
    relative=2*t*t*v*delta
    raw=t*t*(2*v+4*m*m)*delta
    Q=4*np.sin(q/2)**2
    corrected=raw+t*t*(2*m*Q+Q*Q/4)*(1+delta)-t*Q/2
    local=2*t*t*v-2*t*m
    return dict(t=t,q=q,homogeneous=local,subtracted=relative,
                shear=-relative/(t*q*q),volume_raw=raw/(t*q*q),
                volume_reversible=corrected/(t*q*q))


def bare():
    # Small-q expansion of W=1/2 Tr log L. Integrate over all proper times.
    def density(t):
        m,v=moments(t)
        z=ive(0,2*t)**4
        return z*(t*t*v)*(1-m/2)/6
    def potential(t):
        m,v=moments(t)
        return ive(0,2*t)**4*(m-t*v)
    # Use a finite endpoint and the leading t^-2 tail for density.
    def trace(t):
        m,v=moments(t)
        return ive(0,2*t)**4*((t*t*(2*v+4*m*m))*(1-m/2)/12-t*m+.25)
    rows=[]
    for a in [50,200,800]:
        val=quad(density,0,a,epsabs=1e-12)[0]+1/(192*np.pi**2*a)
        rows.append([a,val,quad(potential,0,a,epsabs=1e-12)[0],quad(trace,0,a,epsabs=1e-12)[0]-1/(192*np.pi**2*a)])
    return rows


if __name__=='__main__':
    ir=[response(t,.01/np.sqrt(t)) for t in (1,4,16,64,256,1024,4096)]
    assert abs(ir[-1]['shear']-1/6)<.0001
    assert abs(ir[-1]['volume_reversible']-1/6)<.0001
    assert abs(ir[-1]['volume_raw']+1/3)<.0001
    print(json.dumps(dict(response=ir,check=[response(t,2*np.pi/48) for t in (1,3,6)],
                          determinant=bare()),indent=2))
