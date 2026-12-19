"""A real tangent exchange model on CP2. Angles in radians internally."""
import numpy as np,json
from scipy.optimize import minimize_scalar
def columns(x,phi):
    a,b,f=x
    return np.array([[np.cos(a),1,np.cos(b)],[np.sin(a),0,np.sin(b)*f*np.exp(1j*phi)],
                     [0,0,np.sin(b)*np.sqrt(1-f*f)]])
def tangents(W):
    v=W[:,1]
    Z=W[:,[0,2]]
    z=v.conj()@Z
    X=Z*(z.conj()/abs(z))-np.outer(v,abs(z))
    return X/np.linalg.norm(X,axis=0)
def levels(W,real=True):
    X=tangents(W)
    J=np.vstack((X.real,X.imag)) if real else X
    H=np.block([[np.zeros((2,2)),J.conj().T],[J,np.zeros((len(J),len(J)))]])
    return np.linalg.eigvalsh(H)[:2]
def run(x):
    a,b,f=x
    def energy(t,real=True,n=2,eps=0):
        W=columns(x,t)
        return float(sum(levels(W,real)[:n])+eps*abs(W[:,0].conj()@W[:,2])**2)
    grid=np.linspace(0,np.pi,101)
    rng=np.random.default_rng(65)
    for t in grid:
        W=columns(x,t)
        R=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))[0]
        assert np.allclose(levels(W),levels((R@W)*np.exp(1j*rng.random(3))))
        assert np.allclose(levels(W),-np.sqrt(1+np.array([1,-1])*abs(f*np.cos(t))))
    def allowed(deg):
        u=f*np.sin(np.radians(deg))
        return ((1-u)**(-.5)-(1+u)**(-.5))/(4*np.cos(a)*np.cos(b)*np.sin(a)*np.sin(b))
    return dict(shape=x,barrier=energy(0)-energy(np.pi/2),single=energy(0,n=1)-energy(np.pi/2,n=1),
        complex_variation=np.ptp([energy(t,False) for t in grid]),curvature=f*f/2,
        epsilon_3deg=allowed(3),angle_deg=[(e,float(np.degrees(minimize_scalar(lambda t:energy(t,eps=e),
         bounds=(0,np.pi),method='bounded',options={'xatol':1e-12}).x))) for e in [0,.01,.05,.1,allowed(3)]])
if __name__=='__main__':
    print(json.dumps([run(row['z'][:3]) for row in json.load(open('trees.json'))],indent=2))
