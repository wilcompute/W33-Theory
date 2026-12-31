"""Exact, rational test of the space of conservative area responses on a Lorentzian tent."""
import sympy as s
import json,itertools as it
from math import isqrt
def subsets(v,n):return list(it.combinations(v,n))
def test(seed):
    import random
    rng=random.Random(seed)
    X=s.Matrix(5,4,[rng.randint(-6,6)*5 for _ in range(20)])
    X=X.col_join(s.ones(1,5)*X/5)
    eta=s.diag(-1,1,1,1)
    edges=subsets(range(6),2)
    triangles=subsets(range(6),3)
    cells=[tuple(k for k in range(6) if k!=i) for i in range(5)]
    lengths=[((X[a,:]-X[b,:])*eta*(X[a,:]-X[b,:]).T)[0] for a,b in edges]
    assert 0 not in lengths
    def gram(v):
        def d(a,b):return s.eye(15)[edges.index(tuple(sorted((a,b)))),:] if a!=b else s.zeros(1,15)
        def g(i,j):return (d(v[0],i)+d(v[0],j)-d(i,j))/2
        basis=[s.Matrix([[g(i,j)[k] for j in v[1:]] for i in v[1:]]) for k in range(15)]
        G=sum((l*m for l,m in zip(lengths,basis)),s.zeros(len(v)-1))
        return G,basis
    D=[]; areas=[]; angles=[s.zeros(1,15) for _ in triangles]
    for face in triangles:
        G,M=gram(face)
        D.append(G.det());assert D[-1]
        areas.append(s.Matrix([[(G.adjugate()*m).trace() for m in M]]))
    for cell in cells:
        G,M=gram(cell)
        T=G.det()
        assert T<0 and isqrt(-T)**2==-T
        B=(-s.ones(4,1)).row_join(s.eye(4))
        J=G.inv()*B
        C=B.T*J
        assert all(C[i,i] for i in range(5))
        changes=[-J.T*m*J for m in M]
        for i,j in subsets(range(5),2):
            h=triangles.index(tuple(cell[k] for k in range(5) if k not in (i,j)))
            assert C[i,i]*C[j,j]-C[i,j]**2==D[h]/T
            U=s.Matrix([[d[i,j]-C[i,j]*(d[i,i]/C[i,i]+d[j,j]/C[j,j])/2 for d in changes]])
            angles[h]-=isqrt(-T)*U
    R=[a.T*b/(4*d) for a,b,d in zip(areas,angles,D)]
    assert sum((r-r.T for r in R),s.zeros(15))==s.zeros(15)
    A=s.Matrix([[r[i,j]-r[j,i] for r in R] for i,j in subsets(range(15),2)])
    # Exhibit a nonzero rational minor without computing the full symbolic rank.
    import numpy as np
    from scipy.linalg import qr
    ix=qr(np.array(A[:,:19].T,float),pivoting=True)[2][:19].tolist()
    assert A.extract(ix,list(range(19))).det(method='domain-ge')!=0
    # Independence of the area and gap of each triangle and a reference boundary triangle
    ranks=[areas[0].col_join(angles[0]).col_join(a).col_join(b).rank() for a,b in zip(areas,angles)]
    assert ranks==[2]+[4]*19
    assert s.Matrix.vstack(*angles[10:]).rank()>=1
    inside=s.Matrix.vstack(*(angles[k] for k,h in enumerate(triangles) if 5 in h))
    assert inside.rank()==1
    ix5=[k for k,e in enumerate(edges) if 5 in e]
    cols=[k for k,h in enumerate(triangles) if 5 in h]
    flat=A.extract([k for k,(a,b) in enumerate(subsets(range(15),2)) if a in ix5 and b in ix5],cols).rank()
    assert flat==4
    assert all(s.Matrix.vstack(areas[k],angles[k])[:,ix5].rank()==2 for k in cols)
    # Signed area Schlaefli gradient for every edge
    assert sum(angles,s.zeros(1,15))==s.zeros(1,15)
    return dict(seed=seed,vertices=X.tolist(),negative_edges=sum(int(d<0) for d in map(int,lengths)),
        timelike_triangles=sum(int(d<0) for d in map(int,D)),curl_rank=19,fixed_flat_rank=flat,minor_rows=ix,ranks=ranks)
if __name__=='__main__':print(json.dumps(test(42),indent=2,default=int))
