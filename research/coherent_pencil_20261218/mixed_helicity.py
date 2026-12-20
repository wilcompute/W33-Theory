"""Toy conformal reduction. The coupling of the homogeneous CS coordinate is an ansatz."""
import numpy as np,json
from scipy.integrate import solve_ivp
def simulate(c,delay,sign,rate):
    S=np.sqrt(.23);C=np.sqrt(.77)
    minus=np.array([-S,C]);ph=np.array([C,S])
    k=1.;h=np.array([1.,-1.]);M=24*np.pi**2
    def background(t):
        a=1+.1*t
        d=np.tanh(2*(t-delay))
        return 2*a*a*(1+d),.4*a*(1+d)+4*a*a*(1-d*d),rate*(1+np.tanh(2*(t-2)))/2
    def rhs(t,y):
        r,v=y[:2];A=y[2:6].reshape(2,2);V=y[6:10].reshape(2,2)
        m,mp,sigma=background(t)
        d=6*r*(1-r)
        T=-k*k*A-m*np.outer(A@minus,minus)-sigma*V
        T[:,0]+=h*k*c*d*v*A[:,0]
        dv=-4*r*(1-r)*(1-2*r)-c*d*k*(h@(A[:,0]*V[:,0]))/M
        # anomaly proxy, relative normalization only
        anomaly=2*k*h@(C*C*A[:,1]*V[:,1]-S*S*A[:,0]*V[:,0])
        return np.r_[v,dv,V.ravel(),T.ravel(),sigma*(V*V).sum()-mp/2*sum((A@minus)**2),
                     anomaly-.5*(1-np.tanh(2*(t-delay)))*y[-1]]
    def energy(t,y):
        r,v=y[:2];A=y[2:6].reshape(2,2)
        return M/2*(v*v+4*r*r*(1-r)**2)+.5*(sum(y[6:10]**2)+k*k*sum(y[2:6]**2)+background(t)[0]*sum((A@minus)**2))+y[10]
    start=np.r_[.5,.501*sign,.001,0,.001,0,np.zeros(6)]
    sol=solve_ivp(rhs,[0,12],start,rtol=2e-10,atol=1e-12,method='DOP853')
    assert sol.success
    err=max(abs(energy(t,y)-energy(0,start)) for t,y in zip(sol.t,sol.y.T))/energy(0,start)
    assert err<1.e-7
    y=sol.y[:,-1];A=y[2:6].reshape(2,2)
    return dict(c=c,delay=delay,sign=sign,rate=rate,photon=k*h@(A@ph)**2,proxy=y[-1],balance=err)
if __name__=='__main__':
    rows=[simulate(c,t,s,d) for c in [0,4,12] for t in [2,5] for s in [-1,1] for d in [1,10]]
    for a,b in zip(rows,rows[2:]):
        if a['sign']==-1:assert abs(a['photon']+b['photon'])<1.e-10
    print(json.dumps(rows,indent=2))