"""Build the two right-sector operators before any hypercharge assignment."""
import numpy as np,json,itertools
from graph_flavor import support,kernel,symmetry,sub,charges

def projector(rows):
    q,d,v=np.linalg.svd(rows,full_matrices=False)
    W=v[d>1e-8]
    P=W.conj().T@W
    exact=(np.rint(2*P.real)+1j*np.rint(2*P.imag))/2
    assert np.allclose(P,exact) and np.array_equal(exact@exact,exact)
    assert np.array_equal(rows@exact,rows)
    return exact

def run(A):
    H,S=support(A);ps,chi,_=symmetry(H,S)
    C=np.einsum('ai,aj,ak->ijk',H,S,S)//4
    I=np.eye(16,dtype=np.int64)
    even=np.array([I,*[x@y for x,y in itertools.combinations(C,2)],chi])
    K=np.eye(256,dtype=np.int64).reshape(256,16,16)
    for g in even:K=sub(K,K@g-g@K)
    assert len(K)==32
    # Support overlap, irrespective of row or column signs.
    neighbors=(abs(S).T@abs(S))>0
    np.fill_diagonal(neighbors,False)
    cases=[]
    for i,j in itertools.combinations(range(16),2):
        twins=np.array_equal(neighbors[i],neighbors[j])
        dim,_=charges(ps,chi,i,j)
        assert twins==(dim==12)
        if not twins:continue
        r=(I+chi[i,i]*chi)//2
        v=I[i]+1j*I[j]
        line=projector(v@even)
        direction=projector(v@K)
        # Two orbits intersect in the vacuum. Take the complement to the right-isospin direction.
        assert line.trace()==2 and direction.trace()==4
        assert np.array_equal(line@direction,v.conj()[:,None]*v/2)
        P=r-direction
        B=4*line-r
        assert np.array_equal(P@P,P) and P.trace()==4
        assert not (P@B-B@P).any()
        assert not (v@P).any()
        # Independent comparison with the center of the stabilizer.
        w=np.r_[np.zeros(4),v];sm=sub(ps,w@ps)
        central=sub(sm,sm[:,None]@sm-sm@sm[:,None])
        Q=1j*central[0,4:,4:]
        q=B+3*(2*P-r)
        ratio=(Q@q).trace()/(q@q).trace()
        assert ratio!=0 and np.allclose(Q@r,ratio*q)
        census=[]
        for b in [-1,3]:
            for p in [0,1]:
                proj=(line if b==3 else r-line)@(P if p else direction)
                census.append(dict(B=b,P=p,Q=b+3*(2*p-1),rank=int(proj.trace().real)))
        if cases:assert census==cases[0]['sectors']
        cases.append(dict(axes=[i,j],sectors=census))
    assert len(cases)==24
    return dict(axes=[c['axes'] for c in cases],commutant=len(K),sectors=cases[0]['sectors'])
if __name__=='__main__':
    edges=np.array(json.load(open('shell_edges.json')))
    A=np.zeros((edges.max()+1,)*2,dtype=np.int64);A[tuple(edges.T)]=1
    print(json.dumps(run(A+A.T),indent=2))
