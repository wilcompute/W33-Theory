"""Four delayed paths for a light Higgs output from two incident spin modes."""
from vacuum_landscape import geometry
import numpy as np,json
def run():
    A,H,S,_,_=geometry()
    B=(S[:,:,None]*S[:,None,:]).reshape(128,256)
    d,V=np.linalg.eigh(A);l=d.round()
    assert np.allclose(l,d)
    roots=sorted(set(map(int,l)))
    source={k:float(np.linalg.norm(V[:,l==k].T@B)**2) for k in roots}
    modes=[k for k in roots if source[k]>1e-7]
    assert modes==[-2,2,10,14,26]
    # Controlled walks use calibrated reference phase -14*t on the delayed arm.
    times=np.pi*np.array([1,4])/16
    def response(err):
        return np.prod((1+np.exp(1j*np.outer(d*(1+err)-14,times)))/2,axis=1)
    Z=(V*response(0))@V.T
    assert np.allclose(Z@B,H@(H.T@B)/32)
    assert np.allclose(Z,H@H.T/32+(1-1j)/2*S@S.T/16)
    times6=np.pi*np.arange(6)/12
    six=np.exp(1j*np.outer(d-14,times6)).mean(1)
    assert np.allclose((V*six)@V.T,H@H.T/32)
    rows=[]
    for e in [0,.001,.01,.03,.05]:
        f=abs(response(e))**2
        for n in [1,2,3]:
            w={k:float((f[l==k]**n).mean())*source[k] for k in modes}
            rows.append(dict(offset=e,passes=n,light=w[14]/source[14],
                        unwanted_fraction=1-w[14]/sum(w.values())))
    # Ideal control cannot distinguish modes mixed by adjacency disorder.
    rng=np.random.default_rng(1313);noise=[]
    for drop in [.001,.01,.05]:
        vals=[]
        for j in range(32):
            X=np.triu(A*(rng.random(A.shape)>drop),1)
            d,V=np.linalg.eigh(X+X.T)
            Y=V.T@B
            for n in [1,2]:
                W=V@((response(0)**n)[:,None]*Y)
                L=H@(H.T@W)/32
                vals.append([np.linalg.norm(L)**2/source[14],np.linalg.norm(W-L)**2/np.linalg.norm(W)**2])
        noise.append(dict(drop=drop,mean_light_and_leakage=np.array(vals).reshape(-1,2,2).mean(0).tolist()))
    return dict(delays_pi=[0,1/16,1/4,5/16],source=source,clock=rows,disorder=noise)
if __name__=='__main__':print(json.dumps(run(),indent=2))
