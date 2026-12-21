"""Replay stored pulses directly on all 81 color kets, then test a six-defect entangler."""
import numpy as np
from itertools import product
from scipy.linalg import expm
from pathlib import Path
import json

def action(c,i):
    r=c.copy()
    r[:,i]=(2*c[:,i]-c[:,i+1])%3
    r[:,i+1]=c[:,i]
    return r@3**np.arange(c.shape[1]-1,-1,-1)

w=np.exp(2j*np.pi/3)
def four():
    c=np.array(list(product(range(3),repeat=4)))
    x,y,z=(c[:,:-1]-c[:,1:]).T%3
    # Gauge-even state averaging translations and simultaneous inversion.
    E=np.zeros((81,3),complex)
    for i in range(81):
        s=(x[i]+z[i])%3
        if s:E[i,(s*y[i])%3]=w**int((s*x[i])%3)/np.sqrt(18)
    I=np.eye(81)
    R=[I[:,action(c,i)] for i in range(3)]
    H=[2*I-(1+1j)*a-(1-1j)*a.T for a in R]
    assert np.allclose(E.conj().T@E,np.eye(3))
    d=json.loads(Path(__file__).with_name('exchange_pulses.json').read_text())
    out={}
    for k,g in [('shift',np.roll(np.eye(3),1,axis=0)),('quadratic',np.diag([w,1,1])),
                ('reflection',np.eye(3)[:,[0,2,1]])]:
        b=E.copy()
        for j,t in zip(d['sequence'],d[k]['times']):
            assert t>=0
            b=expm(-1j*t*H[j])@b
        out[k]=float(np.linalg.norm(b-E@g))
        assert out[k]<1e-9
    return out

def six():
    c=np.array(list(product(range(3),repeat=6)))
    x,y,z,t,u=(c[:,:-1]-c[:,1:]).T%3
    E=np.zeros((729,9),complex)
    for i in range(729):
        s=(x[i]+z[i]+u[i])%3
        if s:E[i,3*((s*x[i])%3)+(s*u[i])%3]=w**int((s*y[i])%3)/np.sqrt(54)
    assert np.allclose(E.conj().T@E,np.eye(9))
    g=action(c,2)
    # The middle exchange shifts y by -z, leaving the two logical labels fixed.
    vals=np.array([w**((1-a-b)%3) for a,b in product(range(3),repeat=2)])
    assert np.allclose(E[g.argsort()],E*vals)
    energy=(2-(1+1j)*vals-(1-1j)*vals.conj()).real
    amp=np.exp(-1j*np.pi*energy/9).reshape(3,3)/3
    prob=np.linalg.svd(amp,compute_uv=False)**2
    assert prob.min()>1e-6
    return prob.tolist()

if __name__=='__main__':print(json.dumps(dict(direct=four(),schmidt=six())))
