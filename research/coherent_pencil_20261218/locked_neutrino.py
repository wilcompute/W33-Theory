"""Independent two-parameter replay, conditioning on the Pass 13014 charged fits."""
import numpy as np,json,itertools
from pathlib import Path
from scipy.optimize import least_squares

target=np.array([.3039,.0224,.48,np.sqrt(7.49e-5/2.513e-3)])
errors=np.array([.0118,.00055,.03,.004])
def inputs():
    path=Path('../../data/toe_pass13014_joint_fit.json')
    if not path.exists():path=Path('data')/path.name
    d=json.loads(path.read_text())
    return [r for r in d if r['q'][0]==3e16 and r['q'][1]==.55 and r['q'][7]==1]
def charged(f):
    y=np.array(f['y'])
    S=np.diag(np.exp(y[:3]-y[0])*np.r_[1,f['q'][2]])
    a,b,c=y[4:7]**3*np.array([f['q'][3],1,1])
    w,V=np.linalg.eigh(3*S+np.array([[0,c,b],[c,0,a],[b,a,0]]))
    R=V[:,np.argsort(-abs(w))]@np.diag([1,1,f['eps']])
    return S,R

def obs(B,S,R):
    G=.5*np.linalg.inv(B)+np.linalg.inv(4*S/3+2*B)
    N=R.T@G@R
    w,V=np.linalg.eigh(N);o=np.argsort(abs(w),axis=-1)
    w=np.take_along_axis(w,o,-1)
    V=np.take_along_axis(V,o[...,None,:],-1)
    P=V**2;a=P[...,0,2]
    r=np.sqrt((w[...,1]**2-w[...,0]**2)/(w[...,2]**2-w[...,0]**2))
    return np.stack([P[...,0,1]/(1-a),a,P[...,1,2]/(1-a),r],-1),w,V

def run():
    f=inputs()[2];S,R=charged(f)
    Q=np.array(json.load(open('shell_selector.json'))['polar'])/20
    def info(x):
        B=x[0]*np.eye(3)+x[1]*S+x[-1]*Q
        return obs(B,S,R)
    def res(x):return (info(x)[0]-target)/errors
    p=[.0002742150145468012,-.0036719558331143234,-.0037702577544836084]
    assert abs(res(p)@res(p)-.14786123)<1e-5
    rows=[]
    for seed in [p,p[:2]]:
        fit=least_squares(res,seed,xtol=1e-13,ftol=1e-13)
        O,w,V=info(fit.x)
        m=w*np.sqrt(.002513/(w[2]**2-w[0]**2))
        rows.append(dict(parameters=fit.x.tolist(),chi2=float(fit.fun@fit.fun),observables=O.tolist(),
                    signed_eV=m.tolist(),sum_eV=float(sum(abs(m))),m_bb=float(abs(V[0]**2@m))))
    return dict(charged_chi=f['chi2'],fits=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))