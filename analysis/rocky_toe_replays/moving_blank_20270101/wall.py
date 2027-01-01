"""Exact decay solution, independently applied to unreduced four-channel shift."""
from pathlib import Path
import numpy as np,json
p=Path(__file__).resolve().parent
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
A=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
E=1j*A*(1+X.T[:,:,None]*X.T[:,None,:])/2
Cx=E[0]
B=(E[1]+E[2])/np.sqrt(2)
T=(E[1]-E[2])/np.sqrt(2)
def test(N):
    x=np.arange(-2*N,2*N,2)
    s=np.where(x<0,7/25,24/25)
    c=np.where(x<0,24/25,7/25)
    rho=np.where(x<0,9/4,3/7)
    a=.6*Cx+.8*B
    b=c[:,None,None]*Cx+s[:,None,None]*B
    def step(v,ky=0,kz=0,delta=0):
        phase=np.exp(-1j*(ky*X[:,1]+kz*X[:,2]))[:,None]
        w=phase*((np.cos(delta)*b+np.sin(delta)*T)@v)
        # even 2j to odd 2j+1 and then back to even
        w[:,2:]=np.roll(w[:,2:],-1,axis=0)
        y=phase*(a@w)
        y[:,:2]=np.roll(y[:,:2],1,axis=0)
        return y
    u=rho**(x//2)
    cols=[]
    for sign in [1,-1]:
        e=np.array([1,-sign*1j,0,0])/np.sqrt(2)
        assert np.allclose(Cx@e,sign*e)
        v=u[:,None]*(e-sign*rho[:,None]*(B@e)/3)
        cols.append(v/np.linalg.norm(v))
    Z=np.stack(cols,axis=-1)
    assert np.allclose(Z.reshape(-1,2).conj().T@Z.reshape(-1,2),np.eye(2))
    err=np.linalg.norm(step(Z)-Z)
    def matrix(q):return Z.reshape(-1,2).conj().T@step(Z,*q).reshape(-1,2)
    eps=1.e-5
    V=[1j*(matrix(eps*q)-matrix(-eps*q))/(4*eps) for q in np.eye(3)]
    gram=np.array([[np.trace(a@b).real/2 for b in V] for a in V])
    assert np.allclose(np.trace(V,axis1=1,axis2=2),0,atol=1e-7)
    return dict(N=N,residual=float(err),gram=gram.tolist(),orientation=float((np.trace(V[0]@V[1]@V[2])/2j).real))
out=[test(n) for n in (10,20,40,60)]
print(out[-1])
assert out[-1]['residual']<1.e-12 and np.linalg.det(out[-1]['gram'])>1.e-6
(p/'wall.json').write_text(json.dumps(out,indent=1)+'\n')
