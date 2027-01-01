"""Doubled Euclidean exchange operator. Time-dependent heat Hessian minus frozen response."""
import numpy as np, json, sys
from pathlib import Path
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'record_space_20270101'))
from cone import coin,X
basis=np.array([coin(e) for e in np.eye(3)])
def h(a,k):
    U=np.exp(-1j*X@k)[:,None]*np.tensordot(a,basis,1)
    return (U.conj().T-U)/(2j)
def dense(n,u):
    # compare independent Fourier truncation against the Duhamel coefficient
    from scipy.linalg import eigvalsh
    t=.38
    k=np.array([.32,-.73,.5])
    m=np.arange(-10,11)
    Q=np.diag(np.ones(len(m)-1),1)
    Q=(Q+Q.T)/2
    A=h(n,k)
    J=h(u,k)
    lam=((n*np.sin(k))**2).sum()
    assert np.allclose(A@A,np.eye(4)*lam)
    def trace(e,q):
        D=np.kron(np.diag(m),np.eye(4))+1j*(np.kron(np.eye(len(m)),A)+e*np.kron(q,J))
        return np.exp(-t*eigvalsh(D.conj().T@D)).sum()
    def delta(e):
        return trace(e,Q)-.5*(trace(e/np.sqrt(2),np.eye(len(m)))+trace(-e/np.sqrt(2),np.eye(len(m))))
    eps=.001
    num=(delta(eps)+delta(-eps))/(2*eps**2*t*trace(0,Q))
    R=ratio(t,1)
    pred=t/4*((R-1)*(2*n*u@np.sin(k)**2)**2+R*((u*np.sin(k))**2).sum())
    assert abs(num-pred)<1e-7,(num,pred)
    return [float(num),float(pred)]
def ratio(t,w):
    x,b=np.polynomial.legendre.leggauss(48)
    a=(x[:,None]+1)/2
    m=np.arange(-int(10/np.sqrt(t))-w,int(10/np.sqrt(t))+w+1)
    return b@np.exp(-t*((1-a)*m**2+a*(m+w)**2)).sum(1)/(2*np.exp(-t*m*m).sum())
def run(n,u,w):
    n=np.sqrt(n)
    u=np.array(u)-n*(n@u)
    u/=np.linalg.norm(u)
    r=u/n
    goal=((r@r)-r.sum()**2)/24
    rows=[]
    for t in [.04,.01,.0025,.000625]:
        step=.1*t
        k=np.pi*np.arange(16384)/16384
        z=(np.sin(k)/step)**2
        W=np.exp(-t*np.outer(n*n,z))
        W/=W.sum(1)[:,None]
        mean=W@z
        var=W@(z*z)-mean**2
        R=ratio(t,w)
        dl=2*n*u
        scalar=t/4*(R-1)*((dl@mean)**2+dl**2@var)/w**2
        spin=t/4*R*(u**2@mean)
        rows.append([t,scalar,spin,scalar+spin])
    assert abs(rows[-1][-1]-goal)<.007*abs(goal)+.0002,(rows,goal)
    return dict(n=n.tolist(),u=u.tolist(),omega=w,target=goal,rows=rows,dense=dense(n,u))
if __name__=='__main__':
    rows=[run(*s) for s in [([1/3]*3,[1,-1,0],1),([.6,.3,.1],[0,1,1],2),([.98,.01,.01],[0,1,1],1)]]
    print([(s['target'],s['rows'][-1]) for s in rows])
    (p/'kinetic.json').write_text(json.dumps(rows,indent=1)+'\n')
