"""Adversarial search for low mass in the 180-210 degree window, Pass 13005 fixed shapes."""
import json,numpy as np
from scipy.optimize import least_squares
from pathlib import Path
decode=lambda x:np.array(x)@[1,1j]
def obs(W,Ue,p):
    n=np.array([1,np.exp(p[0]+1j*p[2]),np.exp(p[1]+1j*p[3])])
    M=(W*n)@W.T
    R,d,_=np.linalg.svd(M)
    m=1/d
    U=Ue.conj().T@R
    A=abs(U)**2
    a=A[0,1]/(1-A[0,2]);b=A[0,2];c=A[1,2]/(1-b)
    cos=(A[1,0]-a*(1-c)-(1-a)*b*c)/2
    sin=(U[0,0]*U[1,1]*U[0,1].conjugate()*U[1,0].conjugate()).imag/(1-b)
    delta=np.degrees(np.arctan2(sin,cos))%360
    o=np.array([a,b,c,(m[1]**2-m[0]**2)/(m[2]**2-m[0]**2)])
    return o,delta,m.sum()*np.sqrt(2514/(m[2]**2-m[0]**2))
def search(frame,seed):
    W=decode(frame['W']);rng=np.random.default_rng(seed)
    res=[]
    for sign,ue in frame['U'].items():
        U=decode(ue)
        def residual(p,cap=90):
            o,t,s=obs(W,U,p)
            return np.r_[(o-frame['T'])/frame['E'],max(0,abs(t-195)-15)*5,max(0,s-cap)*5]
        init=rng.uniform([-3,-3,-np.pi,-np.pi],[3,4,np.pi,np.pi],(1600,4))
        starts=list(sorted(init,key=lambda p:np.linalg.norm(residual(p)))[:20])+list(init[:20])
        for cap in (89.9,200):
            for p in starts:
                q=least_squares(residual,p,args=(cap,),bounds=(-12,12),max_nfev=110)
                o,t,s=obs(W,U,q.x)
                res.append(dict(cap=cap,sign=sign,cost=float(q.fun[:4]@q.fun[:4]),penalty=float(q.fun[4:]@q.fun[4:]),delta=t,total=s,p=q.x.tolist()))
    return [min((r for r in res if r['cap']==cap),key=lambda r:r['cost']+r['penalty']) for cap in [89.9,200]]
if __name__=='__main__':
    data=json.load(open(Path(__file__).with_name('flavor_frames.json')))
    print(json.dumps({k:search(v,117+i) for i,(k,v) in enumerate(data.items())},indent=2))
