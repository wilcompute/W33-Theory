"""Find sparse six-qutrit CZ preparations for the encoded Bell resource, modulo local Cliffords."""
import numpy as np,json,itertools
from collections import Counter
def inv(A):
    n=len(A);M=np.c_[A,np.eye(n,dtype=int)]%3
    for i in range(n):
        ix=M[i:,i].nonzero()[0]
        if not len(ix):return None
        j=i+ix[0];M[[i,j]]=M[[j,i]];M[i]*=M[i,i];M[i]%=3
        c=M[:,i].copy();c[i]=0;M=(M-c[:,None]*M[i])%3
    return M[:,n:]
def main():
    # CSS state uniform over row span of C
    C=np.array([[1,1,1,0,0,0],[0,0,0,1,1,1],[0,1,2,0,1,2]])
    D=C.copy();D[2,3:]*=-1
    assert not (C@D.T%3).any()
    O=np.zeros_like(C);X=np.vstack([C,O]);Z=np.vstack([O,D])
    opt=[(1,0,0,1),(0,1,-1,0),(1,1,0,1),(1,2,0,1)]
    hist=Counter();best=16
    for ix in itertools.product(range(4),repeat=6):
        a,b,c,d=np.array([opt[i] for i in ix]).T
        R=inv(X*a+Z*b)
        if R is None:continue
        M=R@(X*c+Z*d)%3
        assert np.array_equal(M,M.T)
        n=int(np.count_nonzero(np.triu(M,1)));hist[n]+=1
        if n<best:best=n;record=dict(local=ix,matrix=M.tolist())
    return dict(hist=hist,best=best,record=record)
if __name__=='__main__':print(json.dumps(main(),indent=2))
