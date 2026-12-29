"""A coherent finite difference before counting. Require controlled ket and conjugate preparations."""
from cloud import gram
import numpy as np,json
def stencils(h,b):
    axes=np.eye(3)
    nodes=[np.zeros(3)]
    for a in axes:nodes.extend([a,-a])
    pairs=[(0,1),(0,2),(1,2)]
    for i,j in pairs:
        nodes.extend([s*axes[i]+t*axes[j] for s,t in [(1,1),(1,-1),(-1,1),(-1,-1)]])
    F=gram(h*np.array(nodes),[b]*3)
    H=np.zeros((6,len(nodes)))
    for i in range(3):
        H[i,0]=-2
        H[i,1+2*i:3+2*i]=1
        H[3+i,7+4*i:11+4*i]=np.array([1,-1,-1,1])/4
    # In orthonormal normal coordinates, R = sum ||sum Hii||^2 - sum ||Hij||^2.
    # P is used instead of P/sqrt(2), hence divide by 2.
    A=np.vstack([H[:3].sum(axis=0),H])
    weights=np.array([1,-1,-1,-1,-2,-2,-2])/(2*h**4)
    norm=np.sum(abs(A),axis=1)
    p=np.einsum('ai,ij,aj->a',A,F,A)/norm**2
    assert np.all((p>=0)&(p<=1))
    # independent pairwise and coherent estimators, combining repeated terms before counting
    W=np.triu(2*A.T@(weights[:,None]*A),1)
    V=weights*norm**2
    def stats(a,f):
        var=a*a*f*(1-np.clip(f,0,1))
        return dict(nonzero=int(np.count_nonzero(a)),equal=float(np.sqrt(var.sum()*np.count_nonzero(a))),
                    optimal=float(np.sqrt(var).sum()))
    estimate=p@V
    assert abs(estimate-np.sum(W*(F-1)))<1e-5
    return dict(h=h,b=b,target=6*(2-b*b),estimated=estimate,
        pair=stats(W,F),coherent=stats(V,p))
if __name__=='__main__':
    print(json.dumps([stencils(h,b) for b in (1,np.sqrt(2),2) for h in (.1,.05,.025,.0125)],indent=2))
