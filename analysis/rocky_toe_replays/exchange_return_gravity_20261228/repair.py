"""Evaluate the tuned response with the finite-wavenumber lattice coefficients."""
from shear import *
cfg=json.load(open('barrier.json'))
def run(q):
    A=B=P=0
    for t,weight in zip([.25,2.],cfg['weights']):
        a=response(t,q)
        m,v=moments(t)
        P+=weight*(m-t*v)
        A+=weight*a['shear']/2
        B+=weight*(-a['volume_reversible']/2+
                   cfg['arithmetic_fraction']*m*(2*np.sin(q/2)/q)**2/8)
    return dict(q=q,P=P,shear=A,volume=B,ratio=-B/A)
data=[run(q) for q in [.4,.2,.1,.05,.025,.0125,.00625]]
assert abs(data[-1]['ratio']-1)<.0001
print(json.dumps(data,indent=2))
