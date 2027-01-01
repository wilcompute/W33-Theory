"""Two samplers, one conditional ensemble. Clock bias remains independent of lapse."""
from itertools import combinations
import numpy as np
from scipy.optimize import root
from scipy.special import softmax
a=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
d=np.array([a[i]-a[j] for i,j in combinations(range(4),2)])
I=np.eye(6)
U=np.stack([I[list(t)].sum(0) for t in combinations(range(6),3)])
edges=U[[abs(np.linalg.det(d[t>0]))>1 for t in U]]
def rates(logits):
    w=softmax(np.r_[logits,0.])
    wt=np.exp(edges@np.log(w))
    p=wt/wt.sum()
    y0=6*wt.sum();y1=wt.sum()/np.exp(U@np.log(w)).sum()
    return p@edges/3,y0,y1
def map10(v,b):
    q,y0,y1=rates(v[:5])
    r,f=v[5:7];shift=v[7:]
    y=y0+f*(y1-y0)
    m=6+2*r
    G=(d.T@np.diag((1-r)*y*q)@d+r*np.eye(3))/m
    T=r/m*(1-b*b+36*(1-r)*b*b/m**2)
    # Spatial chart transport dx -> dx - shift dt.
    F=np.zeros((4,4));F[1:,1:]=G
    F+=T*np.outer(np.r_[1,-shift],np.r_[1,-shift])
    return F[np.triu_indices(4)]
def jac(v,b):
    e=1e-5
    return np.stack([(map10(v+e*u,b)-map10(v-e*u,b))/(2*e) for u in np.eye(10)],axis=1)
def test():
    assert len(edges)==16
    q,y0,y1=rates(np.zeros(5))
    assert np.allclose(q,1/6) and np.allclose([y0,y1],[4/9,4/5])
    cov=np.cov(edges.T,bias=True)
    assert np.allclose(np.linalg.eigvalsh(cov),[0,.25,.25,.25,.375,.375])
    base=np.r_[np.zeros(5),.25,.5,0,0,0]
    rng=np.random.default_rng(83)
    out=[]
    for b in [0,.5,.83795314570458,1]:
        sv=np.linalg.svd(jac(base,b),compute_uv=False)
        assert min(sv)>1.e-4
        err=0
        for _ in range(12):
            x=base+.04*rng.normal(size=10)
            target=map10(x,b)
            sol=root(lambda z:map10(z,b)-target,base,tol=1.e-10)
            assert sol.success
            err=max(err,np.max(abs(sol.x-x)))
        assert err<1.e-8
        out.append([b,min(sv),max(sv),err])
    return dict(controls=out,activation=[y0,y1],covariance=np.linalg.eigvalsh(cov).tolist())
if __name__=='__main__':print(test())
