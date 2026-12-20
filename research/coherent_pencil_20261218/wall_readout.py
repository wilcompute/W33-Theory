"""Loss-balanced coherent filters for a specific aligned-wall pair source."""
from vacuum_landscape import geometry
import numpy as np,json,itertools
def run():
    A,H,S,C,chi=geometry()
    pairs=[(a+s*1j*b)/np.sqrt(2) for a,b in itertools.combinations(np.eye(16),2) for s in (1,-1)]
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    ll,rr=[[z for z in pairs if np.allclose(chi@z,s*z) and np.isclose(np.linalg.norm((L@z)@z.conj())**2,2)] for s in (1,-1)]
    l=ll[0]
    r=max(rr,key=lambda b:np.linalg.norm((C@b)@l))
    t=np.tanh(np.linspace(-6,6,121))
    z=((1-t)*l[:,None]+(1+t)*r[:,None])/2
    B=(S@z)**2
    d,V=np.linalg.eigh(A)
    P=H@H.T/32
    target=P@B
    assert np.allclose(target,target[:,60,None]*(1-t*t))
    # Scalar alignment penalty on general fields
    rng=np.random.default_rng(942)
    w=rng.normal(size=(16,1000))+1j*rng.normal(size=(16,1000))
    a=(w+chi@w)/2;b=w-a
    ratio=np.sum(abs(np.einsum('in,aij,jn->an',w,C,w))**2,0)/(8*np.sum(abs(a)**2,0)*np.sum(abs(b)**2,0))
    assert max(ratio)<1
    # z normalized locally for a conditional two-copy input at the core.
    B0=B[:,60]/np.linalg.norm(S@z[:,60])**2
    weights={int(k):float(np.linalg.norm(V[:,d.round()==k].T@B0)**2) for k in np.unique(d.round())}
    times=np.pi*np.array([1,4])/16
    Y=V.T@B0
    # Three paths for the complete sparse aligned family, including arbitrary relative phases.
    restricted=0
    for a,b in itertools.product(ll,rr):
        if not np.isclose(np.linalg.norm((C@b)@a)**2,2):continue
        va,vb=S@a,S@b
        poly=V.T@np.column_stack([va**2,va*vb,vb**2])
        assert np.linalg.norm(poly[~np.isin(d.round(),[-2,2,14])])<1e-9
        restricted+=1
    assert restricted==48
    tau=np.arange(3)*np.pi/14
    w0=np.array([1,2*np.cos(np.pi/7),1])
    w0/=w0.sum()
    assert np.allclose(np.exp(1j*np.outer([-16,-12,0],tau))@w0,[0,0,1])
    short=[]
    for noise in [0,.005,.01]:
        n=4096
        r3=10**(-tau/times.max()/20)
        w=w0/r3;w/=w.sum()
        u=w*(1+noise*rng.normal(size=(n,3)))
        u/=u.sum(1,keepdims=True)
        theta=tau*(1+noise*rng.normal(size=(n,3)))
        ref=-14*tau+noise*rng.normal(size=(n,3))
        amp=u*r3*10**(-noise*rng.normal(size=(n,3))/20)
        response=sum(amp[:,j,None]*np.exp(1j*(theta[:,j,None]*d+ref[:,j,None])) for j in range(3))
        for k in (1,2):
            out=abs(response**k*Y)**2
            good=out[:,d.round()==14].sum(1)
            leak=out[:,d.round()!=14].sum(1)/out.sum(1)
            short.append(dict(sigma=noise,passes=k,mean_signal=float(good.mean()),mean_leak=float(leak.mean()),p95=float(np.quantile(leak,.95))))
    rng=np.random.default_rng(942)
    rows=[]
    for db,balance,noise in [(0,False,0),(1,False,0),(1,True,0),(1,True,.005),(1,True,.01)]:
        # dB of power loss for the longer elementary delay.
        r0=10**(-db*times/times.max()/20)
        p=1/(1+r0) if balance else np.full(2,.5)
        N=4096
        jitter=lambda:rng.standard_normal((N,2))*noise
        split=np.clip(p+jitter(),0,1)
        phase=times*(1+jitter())
        reference=-14*times+jitter()
        gain=r0*10**(-jitter()/20)
        f=np.ones((N,len(d)),complex)
        for j in range(2):
            f*=1-split[:,j,None]+(split*gain)[:,j,None]*np.exp(1j*(phase[:,j,None]*d+reference[:,j,None]))
        for n in (1,2):
            out=abs(f**n*Y)**2
            signal=out[:,d.round()==14].sum(1)
            leak=out[:,d.round()!=14].sum(1)/out.sum(1)
            if noise==0 and (balance or db==0):assert max(leak)<1e-22
            rows.append(dict(db=db,balanced=balance,sigma=noise,passes=n,signal=float(signal.mean()),mean_leak=float(leak.mean()),p95=float(np.quantile(leak,.95))))
    return dict(three_path=short,core_weights=weights,largest_random_ratio=float(max(ratio)),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))