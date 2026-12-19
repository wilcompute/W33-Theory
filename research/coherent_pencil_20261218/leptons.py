import numpy as np
from inverse import mixing,defect
from scipy.optimize import brentq
import json

def data(io,m):
    p,q,r,d=(.308,.562,.02224,285) if io else (.307,.561,.02195,177)
    U=mixing(np.sqrt(p*(1-r)),np.sqrt(q*(1-r)),np.sqrt(r),np.radians(d))
    return U,np.sqrt(m*m+np.array([.002510-.0000749,.002510,0] if io else [0,.0000749,.002534]))

def run(io,m,a,b,details=False):
    U,mass=data(io,m)
    phases=np.exp(1j*np.array([0,a,b]))
    B=(U*(phases/mass))@U.T
    L=np.sqrt([1,.511/105.658,.511/1776.86])
    H=B/np.outer(L,L)
    Q,s,_=np.linalg.svd(H)
    W=L[:,None]*Q
    norms=np.linalg.norm(W,axis=0)
    W/=norms
    R=defect(W)
    if not details:return R
    weights=np.diag(Q.conj().T@H@Q.conj())*norms**2
    return dict(m=m,a=a,b=b,ratio=1+R,total=sum(mass),
        mbb=abs((U[0]**2*phases)@mass),singular=s.tolist(),
        errors=[np.linalg.norm((W*weights)@W.T-B)/np.linalg.norm(B),
                np.linalg.norm((W*norms**2)@W.conj().T-np.diag(L**2))])

def census(io,m,n=96):
    grid=np.linspace(0,2*np.pi,n+1)
    rows=[]
    for a in grid[:-1]:
        def f(b):return run(io,m,a,b)
        y=np.array([f(x) for x in grid])
        for j in np.flatnonzero(y[1:]*y[:-1]<0):
            b=brentq(f,grid[j],grid[j+1],xtol=1e-14)
            w=run(io,m,a,b,True)
            assert abs(w['ratio']-1)<1e-7 and max(w['errors'])<1e-8
            rows.append(w)
    rows.sort(key=lambda w:w['mbb'])
    return dict(io=io,m=m,count=len(rows),examples=rows[:1]+rows[-1:])

if __name__=='__main__':
    from scipy.optimize import differential_evolution
    out=[census(io,m) for io in (0,1) for m in [.00001,.001,.002,.003,.004,.005,.01,.02,.03]]
    def minimum(m):
        return differential_evolution(lambda x:run(False,m,*x),[(0,2*np.pi)]*2,
            seed=17,popsize=20,tol=1e-8,atol=1e-10).fun
    threshold=brentq(minimum,.001,.005)
    print(json.dumps(dict(scan=out,estimated_onset=threshold),indent=2))
