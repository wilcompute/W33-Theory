"""Positive tensor spectra and arbitrary real scalar stress/density mixtures."""
import numpy as np
import json

def check():
    rng=np.random.default_rng(2718)
    shape=(10000,5)
    v,u=np.exp(rng.uniform(-1,1,size=(2,*shape)))
    t=rng.random(shape)
    b,e=rng.normal(size=(2,*shape))
    # Directly polarize local static numerators on dust + z * beam.
    def value(z):
        a=1+z
        T=z*z-2*v*v*z*z+v**4*a*a-.5*(z-v*v*a)**2
        return (t*T/v**2+(b*z+e*a)**2/u**2).sum(axis=1)
    A=value(0)
    C=(value(1)-value(-1))/4
    D=(value(1)+value(-1))/2-A
    S=((e/u)**2).sum(axis=1)
    assert np.allclose(D,(.5*t*(v-1/v)**2+((b+e)/u)**2).sum(axis=1))
    slack=np.sqrt(D/A)-np.abs(C/A-2+2*S/A)
    assert min(slack)>-1e-12
    # Saturation example: single tensor or a pure scalar.
    for T,B,E in [(1.,0.,0.),(0.,1.,-1.),(0.,.75,.5)]:
        t,b,e,u,v=[np.array([[z]]) for z in (T,B,E,.7,1.3)]
        a=value(0)
        c=(value(1)-value(-1))/4
        d=(value(1)+value(-1))/2-a
        assert np.allclose((c-2*a+2*(e/u)**2)**2,a*d)
    return dict(cases=len(A),minimum_slack=float(min(slack)),saturations=3)
if __name__=='__main__':print(json.dumps(check(),indent=2))
