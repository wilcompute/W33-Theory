"""Reduced Gaussian fit to Hoyle et al., hep-ph/0405262 Tables I-III, VI-VII, XI-XII."""
from pathlib import Path
import json
import numpy as np
from scipy.special import jv,j1
from scipy.optimize import brentq

data=[[[0.216,5.327,0.051,2.358,0.04,2.866,0.031],[0.234,5.283,0.022,2.287,0.015,2.794,0.024],[0.382,4.471,0.032,1.998,0.026,2.344,0.036],[0.577,3.729,0.044,1.671,0.031,1.835,0.026],[1.067,2.051,0.041,1.046,0.031,1.054,0.033],[1.556,0.974,0.052,0.642,0.043,0.608,0.046],[2.045,0.14,0.03,0.406,0.021,0.387,0.035],[3.022,-0.752,0.04,0.228,0.023,0.139,0.037],[3.999,-0.97,0.034,0.059,0.031,0.045,0.033],[4.977,-1.031,0.026,0.066,0.028,-0.027,0.038],[6.443,-0.909,0.042,0.063,0.028,0.008,0.031],[8.132,5.005,0.038,0.035,0.033,0.03,0.075],[8.134,5.008,0.065,0.077,0.396,0.056,0.228],[8.134,4.993,0.046,0.067,0.028,0.036,0.042],[8.798,3.846,0.066,0.075,0.048,0.044,0.076],[8.817,3.823,0.057,0.035,0.043,0.044,0.037],[10.773,1.78,0.045,0.058,0.027,0.039,0.025],[10.773,1.83,0.025,0.05,0.022,0.063,0.033]],[[0.137,31.287,0.081,10.024,0.042],[0.137,31.24,0.077,10.029,0.03],[0.162,30.75,0.094,9.842,0.034],[0.191,30.079,0.072,9.625,0.029],[0.372,26.382,0.047,8.368,0.023],[0.763,19.671,0.052,6.169,0.028],[1.545,10.03,0.037,3.349,0.021],[3.011,1.008,0.023,1.057,0.018],[3.7,-0.992,0.016,0.655,0.018],[5.459,-2.828,0.015,0.183,0.014],[7.903,-2.492,0.018,0.056,0.012]]]
# entries are height, radius, total missing mass, orbit radius, phase sign
parts=[[(2.002,4.7725,3.972,27.665,1),(1.847,4.769,11.770,27.655,1),(7.828,6.3449,88.666,27.664,-1)],
       [(2.979,3.1873,2.66177,26.667,1),(3.005,3.193,8.6228,26.685,1),
        (3.005,4.772,19.2592,38.697,-1),(6.998,7.9693,125.0984,36.666,-1)]]

def model(i,dk,cut,jitter):
    obs=np.array(data[i])
    gap=obs[:,0,None]
    k=np.arange(.5*dk,cut,dk)
    p,*rings=parts[i]
    def disk(r,n):return r[2]*jv(n,k*r[3])*2*j1(k*r[1])/(k*r[1])
    factors=[]
    for n in range(10,31-10*i,10):
        factors.append([2*66.743*n*dk*disk(p,n)*disk(a,n)*a[-1]**(n//10) for a in rings])
    factors=np.array(factors)
    def evaluate(lam):
        q=np.hypot(k,1/lam)
        def thick(h):return -np.expm1(-q*h)/(q*h)
        W=np.exp(-gap*q)*(k/q)*thick(p[0])
        total=0
        for j,a in enumerate(rings):
            lower=j==len(rings)-1
            w=W*thick(a[0])
            if lower:
                w=w*np.exp(-q*(rings[0][0]+[.010,.0014][i]))
                if i==0:w[11:]=0
            total=total+np.stack([w@factors[:,j,:].T,(-w*q)@factors[:,j,:].T,
                                  (-w*q)@factors[:,j,:].T*lower],axis=2)
        return total.reshape(-1,3)
    y=obs[:,1::2].ravel()
    sig=obs[:,2::2].ravel()
    ref=evaluate(np.inf)
    sig=np.hypot(sig,jitter*ref[:,1])
    def fit(T):
        # First-order scale, zero and gap offsets with Gaussian priors
        X=T*np.array([[.015,.005,.010],[.005,.005,.001]][i])
        if i==0:
            extra=X[:,1].copy()
            extra[:33]=0
            X[33:,1]=0
            X=np.column_stack([X,extra*5])
        X=X/sig[:,None]
        b=(y-T[:,0])/sig
        u=np.linalg.solve(X.T@X+np.eye(X.shape[1]),X.T@b)
        r=b-X@u
        return dict(chi=float(r@r+u@u),pulls=u.tolist(),residual=r.tolist())
    def calc(lam,weights=(32,20)):
        return fit(ref+weights[0]*evaluate(lam)+weights[1]*evaluate(lam*np.sqrt(10)/4))
    return fit(ref),calc,ref[:,0].tolist()

def run(dk,cut,jitter=0.):
    models=[model(i,dk,cut,jitter) for i in range(2)]
    base=sum(x[0]['chi'] for x in models)
    def delta(lam,w=(32,20)):
        return sum(x[1](lam,w)['chi'] for x in models)-base
    table=[[l,delta(l)] for l in [.04,.05,.06,.07,.08,.09,.1,.11,.12]]
    limit=brentq(lambda l:delta(l)-3.84,.04,.12)
    one=brentq(lambda a:delta(.1,(a,0))-3.84,0,100)
    print(base,table,limit,one,flush=True)
    return dict(jitter_mm=jitter,null=[x[0] for x in models],newton=[x[2] for x in models],scan=table,
                crossing_mm=limit,single_strength_at_100um=one,at_crossing=[x[1](limit) for x in models])
if __name__=='__main__':
    results=[run(.02,80),run(.01,160),run(.02,80,.002),run(.02,80,.005)]
    assert abs(results[0]['crossing_mm']-results[1]['crossing_mm'])<1e-6
    Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2)+'\n')
