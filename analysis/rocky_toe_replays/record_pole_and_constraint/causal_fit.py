"""Infer, without using the target in the solve, the four instantaneous coefficients cancelling TT tails."""
import numpy as np,json

def data(m,n=24,dt=.5,extra=0.,speed=1.,tensor=1.):
    l=4*np.sin(np.pi*np.arange(n)/n)**2
    k=[l[:,None,None],l[None,:,None],l[None,None,:]]
    q=sum(k)
    inv=1/np.where(q==0,1,q)
    a=sum(x*y for x,y in zip(k,m))
    b=sum(x*y*y for x,y in zip(k,m))
    tr=sum(m)
    W=tensor*(sum(y*y for y in m)-2*b*inv+(a*inv)**2+(-.5)*(tr-a*inv)**2)+extra*(tr-a*inv)**2
    r=np.minimum(np.arange(n),n-np.arange(n))
    d=r[:,None,None]+r[None,:,None]+r[None,None,:]
    src=lambda i:float(i in (2,3,4))
    U=[0*q,0*q]
    for i in range(1,10):U.append(2*U[-1]-U[-2]+dt**2*(src(i)-speed**2*q*U[-1]))
    def omega(A,i):return (2*A[i]-A[i+1]-A[i-1])/dt**2
    columns=[]
    for i in (2,3,4,5):
        f=(2*src(i)-src(i+1)-src(i-1))/dt**2
        F=(2*omega(U,i)-omega(U,i+1)-omega(U,i-1))/dt**2
        pieces=[f*a*(tr-a*inv)*inv,f*(b-a*a*inv)*inv,src(i)*a*a*inv,
                f*(a*inv)**2,F*W]
        columns.append(np.stack([np.fft.ifftn(k[0]*z).real[d>i+2] for z in pieces],axis=1))
    return np.concatenate(columns)
def fit():
    m1=data([1,0,0])
    both=np.vstack([m1,data([1,1,0])])
    A,y=both[:,:4],-both[:,4]
    c,_,rank,s=np.linalg.lstsq(A,y,rcond=None)
    B=data([.25,-.7,1.3],32,.41)
    err=np.max(abs(B[:,:4]@c+B[:,4]))
    assert rank==4 and err<1e-11 and np.allclose(c,[1,-2,.5,-.5])
    controls=[]
    for beta in (.125,.5):
        R=np.vstack([data(m,extra=beta) for m in ([1,0,0],[1,1,0])])
        y=np.linalg.lstsq(R[:,:4],-R[:,4],rcond=None)[0]
        assert np.allclose(y,[1-2*beta,-2,.5+beta,-.5-beta])
        controls.append(dict(beta=beta,fit=y.tolist()))
    return dict(extra_scalar=controls,one_rank=int(np.linalg.matrix_rank(m1[:,:4],tol=1.e-12)),rank=int(rank),
        coefficients=c.tolist(),singular=s.tolist(),heldout_TT=max(abs(B[:,4])),heldout_fit=err)
if __name__=='__main__':print(json.dumps(fit(),indent=2))
