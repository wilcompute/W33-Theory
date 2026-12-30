"""Demonstration of nonlinear deficit matching at a fixed reference projection."""
from certificate import json,np,blocks,setup,model
from pathlib import Path
def test():
    X,i,j,A=setup()
    data=json.loads(Path(__file__).with_name('witness.json').read_text())
    Y=np.array(data['Y'])/1e10
    u=np.array(data['u'])/1e10
    for _ in range(2):
        J,q=blocks(i,j,Y)
        R=np.linalg.pinv(np.c_[A,J])
        du=R@(A@u+q)
        u-=du[:480]
        Y-=du[480:].reshape(Y.shape)
    _,w,l,H,P=model(120,1)
    assert np.array_equal(w.E,np.c_[i,j])
    C=P.T@H@P
    D=np.eye(w.m)-H@P@np.linalg.pinv(C,hermitian=True,rcond=1e-10)@P.T
    K=D@H
    vals,Z=np.linalg.eigh((K+K.T)/2)
    assert sum(vals<-1e-6)==250
    Z=Z[:,:250]
    inv=R[480:]@(np.sin(l)[:,None]*Z/vals[:250])
    probe=np.cos(np.arange(250)*1.137)
    probe*=.002/np.linalg.norm(probe)
    out=[]
    for t in (.1,.05,.025):
        y=Y.copy()
        hist=[]
        for step in range(15):
            U=np.c_[X*np.sqrt(1-t*t*(y*y).sum(1))[:,None],t*y]
            ll=np.arccos((U[i]*U[j]).sum(1))
            gap=w.gap(ll)
            r=Z.T@(D@gap)-t*t*probe
            hist.append(np.linalg.norm(r)/np.linalg.norm(t*t*probe))
            if hist[-1]<1e-7:break
            y-=(inv@(r/t**2)).reshape(y.shape)
        assert hist[-1]<1e-7
        out.append(dict(t=t,relative=hist,target_norm=t*t*np.linalg.norm(probe),
                        raw_norm=np.linalg.norm(gap),maximum_height=t*np.linalg.norm(y,axis=1).max()))
    return out
if __name__=='__main__':print(json.dumps(test(),indent=2))
