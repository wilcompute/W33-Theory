"""W(3,q) route Gram with two-unit finite phase battery."""
import itertools as it,json
import numpy as np, sympy as s
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def run(q):
    pts=[]
    for v in it.product(range(q),repeat=4):
        if not any(v):continue
        if next(a for a in v if a)!=1:continue
        pts.append(v)
    P=np.asarray(pts);n=len(P);J=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    A=((P@J@P.T)%q==0).astype(int)-np.eye(n,dtype=int)
    k=q*(q+1);l=q-1;m=q+1;Q=np.array([[0,k,0],[2,2*l,2*(k-1-l)],[0,2*m,2*(k-m)]],dtype=int)
    assert np.all(A.sum(1)==k)
    assert np.min(np.linalg.eigvalsh(np.eye(n)+A/(q+1)))>=-1e-10
    r=np.max(np.linalg.eigvals(Q).real);summary=dict(q=q,n=n,quotient=Q.tolist(),charpoly=str(s.Matrix(Q).charpoly().as_expr()),perron=float(r),numerator_one=float(n+k/(q+1)),numerator_two=float(n+r/(q+1)),state_count=n*(n+1)//2)
    if q<=3:
        alloc=list(it.combinations_with_replacement(range(n),2));idx={a:i for i,a in enumerate(alloc)}
        typ=[0 if i==j else 1 if A[i,j] else 2 for i,j in alloc]
        rr=[];cc=[]
        for r0,(a,b) in enumerate(alloc):
            targets=set()
            for orig,other in [(a,b),(b,a)]:
                for dest in np.flatnonzero(A[orig]):
                    targets.add(idx[tuple(sorted((int(dest),other)))])
            census=np.bincount([typ[t] for t in targets],minlength=3)
            assert np.array_equal(census,Q[typ[r0]])
            rr.extend([r0]*len(targets));cc.extend(targets)
        H=coo_matrix((np.ones(len(rr)),(rr,cc)),shape=(len(alloc),len(alloc))).tocsr()
        assert (H-H.T).nnz==0
        top=eigsh(H,k=1,which="LA",return_eigenvectors=False)[0];assert abs(top-r)<1e-10
        summary.update(full_perron=float(top),equitable_rows_checked=len(alloc))
    return summary
print(json.dumps([run(q) for q in (2,3,5,7)],indent=2))
