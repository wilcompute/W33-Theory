"""Construct site weights from frozen exchange returns, then measure the volume response."""
from shear import moments, response
from scipy.special import ive
import numpy as np
import json


def frozen(h,T):
    return (ive(0,2*T*np.exp(2*h))/ive(0,2*T))**2


def flow():
    rows=[]
    for T in [.1,.25,.5,1,2,10,100,1000]:
        b=2*T*moments(T)[0]
        err=np.max(abs(frozen(np.linspace(-.3,.3),T)/np.exp(-2*np.linspace(-.3,.3))-1))
        rows.append(dict(T=T,beta=b,volume_error=err,R_response=1/6-(b-1)**2/2))
    return rows


def local(N,t):
    # No frozen approximation here. Diagonal of the full varying-rate walk.
    h=.12*np.cos(2*np.pi*np.arange(N)/N)
    a=2-2*np.cos(2*np.pi*np.arange(24)/24)
    w,count=np.unique(np.round((a[:,None]+a[None,:]).ravel(),12),return_counts=True)
    eye=np.eye(N)
    L=2*eye-np.roll(eye,1,0)-np.roll(eye,-1,0)
    ret=np.zeros(N)
    for k,c in zip(w,count):
        l,U=np.linalg.eigh(L+np.diag(k*np.exp(2*h)))
        ret+=c*(U**2)@np.exp(-t*l)
    def centered(v):
        return v-v.mean()
    return dict(N=N,t=t,log_error=float(abs(centered(np.log(ret))+2*h).max()),
                beta=float(-np.log(ret)@h/(2*h@h)))


if __name__=='__main__':
    rows=[local(n,4) for n in (24,48,96)]
    print(json.dumps(dict(frozen=flow(),inhomogeneous=rows),indent=2))
