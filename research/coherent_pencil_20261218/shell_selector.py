"""From the chiral quaternionic ruling overlaps to the full transposition class."""
from ruling_distance import lifts
import numpy as np,json,itertools
def run():
    M,Y=lifts()
    R=(np.einsum('auix,bvjx->abuvij',Y,Y)**2).sum((2,3,4,5))
    assert not (R%64).any()
    R//=64
    e=np.argmax(M.trace(axis1=1,axis2=2))
    d=np.rint(np.linalg.det(M)).astype(int)
    idx={tuple(m.ravel()):i for i,m in enumerate(M)}
    def mul(a,b):return idx[tuple((a@b).ravel())]
    right=np.array([[mul(a,b) for a in M] for b in M])
    left=np.array([[mul(b,a) for a in M] for b in M])
    # Pullback on functions reverses the order of the geometric action.
    left,right=right,left
    assert all(np.array_equal(R[np.ix_(p,p)],R) for p in left)
    results=[];blocks=[]
    for k in sorted(set(R[e])):
        A=(R==k).astype(int)
        B=np.einsum('i,ijk->jk',A[e],M)
        blocks.append(B)
        Z=sum(A[np.ix_(p,p)] for p in right)
        results.append(dict(score=int(k),degree=int(A[e].sum()),block=B.tolist(),
            central_T=int(np.trace(B))/3,central_A=int((A[e]*d)@M.trace(axis1=1,axis2=2))/3))
        if k==4:
            assert np.array_equal(Z,8*((M.reshape(24,9)@M.reshape(24,9).T==1)&(d[:,None]!=d)))
            C=Z//8
            cycles=np.linalg.matrix_power(A+np.eye(24,dtype=int),5)>0
            assert np.all(cycles.sum(1)==6)
    F=M.reshape(24,9)
    assert np.array_equal(C@F,2*F)
    H=np.einsum('i,ijk->jk',R[e],M)
    J=np.einsum('i,ijk->jk',R[e]*d,M)
    assert np.allclose(np.linalg.eigvalsh(H),[0,4,22]) and np.linalg.matrix_rank(J)==1
    words=[np.eye(3,dtype=int)]
    ranks=[]
    for _ in range(4):
        words+=[w@b for w in words for b in blocks]
        ranks.append(int(np.linalg.matrix_rank(np.reshape(words,(-1,9)))))
    return dict(shells=results,polar=H.tolist(),axial=J.tolist(),word_ranks=ranks,raw_spectrum=np.linalg.eigvalsh(R).round(6).tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))