"""Fixed-branch control for the exploratory equal-coefficient fit. Identical starts throughout."""
from locked_neutrino import *
def run():
    rng=np.random.default_rng(608)
    S,R=charged(inputs()[2])
    H=np.array(json.load(open('shell_selector.json'))['polar'])
    rotations,upper=np.linalg.qr(rng.normal(size=(512,3,3)))
    rotations*=np.sign(np.diagonal(upper,axis1=1,axis2=2))[:,None,:]
    allq=np.concatenate([H[None],rotations@H@rotations.transpose(0,2,1)])
    allq=allq/np.max(abs(allq),axis=(1,2))[:,None,None]
    seeds=np.array([[a*b,b] for b in [-.0004,-.004,-.04,.004] for a in [-.075,-.4,.1,.5]])
    # physical parameters, finite differences scaled uniformly
    x=np.tile(seeds,(len(allq),1))
    D=S+np.repeat(allq,len(seeds),axis=0)
    def res(x):
        B=x[:,0,None,None]*np.eye(3)+x[:,1,None,None]*D
        return (obs(B,S,R)[0]-target)/errors
    r=res(x);lam=np.full(len(x),.001)
    for _ in range(55):
        h=np.maximum(abs(x),1e-6)*1e-6
        J=np.stack([(res(x+h*e)-r)/h[:,i,None] for i,e in enumerate(np.eye(2))],axis=2)
        A=J.transpose(0,2,1)@J
        step=np.linalg.solve(A+lam[:,None,None]*A*np.eye(2)+1e-12*np.eye(2),J.transpose(0,2,1)@r[:,:,None])[:,:,0]
        test=res(x-step)
        ok=(test**2).sum(1)<(r**2).sum(1)
        lam=np.clip(lam*np.where(ok,.4,5),1e-10,1e12)
        x[ok]-=step[ok];r[ok]=test[ok]
    best=(r**2).sum(1).reshape(len(allq),-1).min(1)
    assert best[0]<2.28
    return dict(starts=len(seeds),original=best[0],controls_better=int(sum(best[1:]<=best[0])),
        median=np.median(best[1:]),controls=best[1:].tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))