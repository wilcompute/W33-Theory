"""Lift Pass 13014's fitted arrows to the correlation triplet and test a stricter texture."""
import json,numpy as np
from pathlib import Path
from scipy.linalg import null_space
def cubic(v):
    return v*(np.roll(v,-1)**2-np.roll(v,1)**2)
def lift(a):
    a=a/np.linalg.norm(a)
    x,y,z=a
    D=np.array([[0,z,y],[z,0,x],[y,x,0]])
    P=null_space(a[None,:])
    d,U=np.linalg.eigh(P.T@D@P)
    assert np.isclose(np.prod(d),1-2*sum(a**4))
    out=[]
    if d[0]<0<d[1]:
        for sign in [-1,1]:
            v=P@U@np.array([np.sqrt(d[1]),sign*np.sqrt(-d[0])])
            v/=np.linalg.norm(v)
            v/=np.cbrt(cubic(v)@a)
            assert np.linalg.norm(cubic(v)-a)<1e-8
            out.append(v.tolist())
    return out

def run():
    base=Path('../../data')
    if not (base/'toe_pass13014_joint_fit.json').exists():base=Path('data')
    fits=json.loads((base/'toe_pass13014_joint_fit.json').read_text())
    out=[]
    for f in fits:
        if 'y' not in f:continue
        y=np.array(f['y']);a=y[4:7]**3
        a/=np.linalg.norm(a)
        v=np.exp((y[:3]-y[0])/2)
        pred=abs(cubic(v));pred/=np.linalg.norm(pred)
        out.append(dict(q=f['q'],chi2=f['chi2'],axis=a.tolist(),preimages=lift(a),
                        locked_angle_deg=float(np.rad2deg(np.arccos(abs(a)@pred)))))
    g=np.random.default_rng(412).normal(size=(100000,3))
    g/=np.linalg.norm(g,axis=1)[:,None]
    return dict(branches=len(out),lifted=sum(bool(t['preimages']) for t in out),
                isotropic_rate=float(np.mean(2*(g**4).sum(1)>1)),rows=sorted(out,key=lambda t:t['chi2']))
if __name__=='__main__':print(json.dumps(run(),indent=2))