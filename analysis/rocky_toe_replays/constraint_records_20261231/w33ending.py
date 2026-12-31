"""Exact minimum fully erased witness support on W(3,q) point graphs, prime q."""
import itertools,json,math
import numpy as np
from scipy.special import xlogy
def unit(v,q):
    p=next(i for i,z in enumerate(v) if z%q)
    return tuple(int(z*pow(int(v[p]),-1,q)%q) for z in v)
def run(q):
    pts=sorted(set(unit(v,q) for v in itertools.product(range(q),repeat=4) if any(v)))
    P=np.array(pts,dtype=np.int64); N=len(pts); idx={p:i for i,p in enumerate(pts)}
    J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]],dtype=int)
    orth=(P@J@P.T)%q==0
    A=orth.astype(np.int64)-np.eye(N,dtype=np.int64)
    k=q*(q+1);I=np.eye(N,dtype=np.int64);O=np.ones((N,N),dtype=np.int64)
    assert N==(q+1)*(q*q+1)
    assert np.all(A.sum(1)==k)
    assert np.array_equal(A@A,k*I+(q-1)*A+(q+1)*(O-I-A))
    # Integer numerator of negative spectral projector, denominator 2q(q+1)
    T=(q*q-1)*I-(q+1)*A+O
    den=2*q*(q+1);assert np.array_equal(T@T,den*T); assert np.array_equal(A@T,-(q+1)*T)
    rank=int(np.trace(T)//den); assert rank==q*(q*q+1)//2
    used=set(); planes=set(); supports=set()
    for i,j in zip(*np.where(np.triu(~orth,1))):
        i,j=int(i),int(j)
        if (i,j) in used:continue
        plane=tuple(sorted({idx[unit(P[i]+a*P[j],q)] for a in range(q)}|{j}))
        assert len(plane)==q+1; assert not A[np.ix_(plane,plane)].any()
        used.update(itertools.combinations(plane,2)); planes.add(plane)
        complement=tuple(np.flatnonzero(orth[i]&orth[j]).tolist())
        assert len(complement)==q+1
        assert not A[np.ix_(complement,complement)].any()
        assert A[np.ix_(plane,complement)].all()
        support=tuple(sorted(plane+complement)); supports.add(support)
        v=np.zeros(N,dtype=np.int64);v[list(plane)]=1;v[list(complement)]=-1
        assert np.array_equal(A@v,-(q+1)*v)
        # equality support indeed loses one exact normal mode
        assert np.array_equal(T@v,den*v)
    assert len(planes)==q*q*(q*q+1); assert len(supports)==len(planes)//2
    return dict(q=q,points=N,rank=rank,min_complete_loss=2*(q+1),minimal_support_count=len(supports),nondegenerate_planes=len(planes),pair_projector_eigs_adjacency=[(q-1)/(2*(q+1)),.5],pair_projector_eigs_nonadjacency=[(q*q-1)/den,(q*q+1)/den])
if __name__=='__main__':
    out=[run(q) for q in (2,3,5,7)]
    print(json.dumps(out,indent=2))
