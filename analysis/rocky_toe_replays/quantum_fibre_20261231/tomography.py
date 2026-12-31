"""Local transfer Jacobian on the same fixed-edge lifts. Frobenius norm on labeled data."""
from memory import basis,np
import json
def check(t):
    X,_,(i,j),A,_=basis(t)
    G=X@X.T
    rates=(1+G[i,j])/2
    assert min(rates)>0 and len(i)==1920
    R=np.eye(120)[i]-np.eye(120)[j]
    H=(R.T*rates)@R
    e,U=np.linalg.eigh(H)
    dH=np.einsum('ia,ib,ic->abc',R,R,A/2,optimize=True).reshape(-1,92)
    Q=np.einsum('ia,ijc,jb->abc',U,dH.reshape(120,120,-1),U,optimize=True)
    rows=[]
    for tau in [.01,.04,.1,.25]:
        x=-tau*e
        dx=(x[:,None]-x)/2
        F=-tau*np.exp((x[:,None]+x)/2)*np.sinc(1j*dx/np.pi).real
        M=(F[:,:,None]*Q).reshape(-1,92)
        s=np.linalg.svd(M,compute_uv=False)
        lower=tau*np.exp(-tau*e[-1])*np.linalg.svd(A,compute_uv=False)[-1]/np.sqrt(2)
        assert s[-1]>=lower>0
        rows.append(dict(time=tau,least=s[-1],largest=s[0],lower_bound=lower))
    return dict(t=t,samples=rows)
if __name__=='__main__':print(json.dumps([check(.1),check(.05)],indent=2))
