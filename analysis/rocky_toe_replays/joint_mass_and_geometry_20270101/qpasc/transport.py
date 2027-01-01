"""The same W(3,q) rank-one chart supports two inequivalent transport rules."""
import numpy as np
import json
from pathlib import Path
from collections import Counter
from fractions import Fraction
from qpasc import spaces

def data(p):
    S=spaces(p); n=len(S); ix={m:i for i,(_,m) in enumerate(S)}
    def plane(A):
        return sum(1<<sum(int(x)*p**j for j,x in enumerate(np.array(c)@A%p)) for c in __import__('itertools').product(range(p),repeat=len(A)))
    # L_X={(a,Xa)}, column convention
    L0=plane(np.array([[1,0,0,0],[0,1,0,0]]))
    def L(x):
        a,b,c=x;return plane(np.array([[1,0,a,b],[0,1,b,c]]))
    O=[(0,0),(1,0),(1,1),(2,0),(2,1),(2,2),(3,1),(3,2),(4,2)]
    def basis(mask):
        ids=[O.index((k,next(r for r in range(3) if p**r==(m&mask).bit_count()))) for k,m in S]
        w=Counter(ids); B=np.zeros((n,9))
        for i,t in enumerate(ids):B[i,t]=1/np.sqrt(w[t])
        return B
    B0=basis(L0)
    # Exact chain subspaces via Casimir-like commuting block projector.
    U=np.zeros((n,n))
    for i,(k,m) in enumerate(S):
        for j,(l,h) in enumerate(S):
            if l==k+1 and m&h==m:U[j,i]=1
    V=B0.T@U@B0
    # build orthogonal Jordan chains using bottom rank kernels
    Cs=[]; W=[]
    for r in range(3):
        ids=[i for i,(k,_) in enumerate(O) if k==r]
        Q=np.eye(9)[:,ids]
        _,sv,Z=np.linalg.svd(V.T@Q,full_matrices=True)
        a=Q@Z[-1]
        assert np.linalg.norm(V.T@a)<1e-12
        chain=[]
        for k in range(5-2*r):
            chain.append(a); a=V@a
            if k<4-2*r:a/=np.linalg.norm(a)
        C=np.stack(chain,axis=1);Cs.append(C);W.extend(chain)
    W=np.stack(W,axis=1);assert np.max(abs(W.T@W-np.eye(9)))<1e-12
    results=[]
    for x in ((1,0,0),(1,0,1)):
        L1=L(x);B1=basis(L1); overlap=B1.T@B0
        R=W.T@overlap@W;scalars=[];pred=np.zeros((9,9)); start=0
        for C in Cs:
            d=C.shape[1];s=np.trace(R[start:start+d,start:start+d])/d;scalars.append(str(Fraction(float(s)).limit_denominator(10**6)))
            pred[start:start+d,start:start+d]=s*np.eye(d);start+=d
        assert np.max(abs(R-pred))<1e-12
        # explicit permutation of all raw subspaces produced by symplectic graph translation
        a,b,c=x
        mapv=[]
        for v in range(p**4):
            i,j,k,l=[v//p**m%p for m in range(4)]
            mapv.append(i+p*j+p*p*((k+a*i+b*j)%p)+p**3*((l+b*i+c*j)%p))
        perm=[]
        for _,mask in S:
            target=0; z=mask
            while z:
                low=z&-z;i=low.bit_length()-1;target|=1<<mapv[i];z-=low
            perm.append(ix[target])
        P=np.zeros_like(B0);P[perm,:]=B0
        res=float(np.max(abs(B1.T@P-np.eye(9))))
        assert res<1e-12 and np.array_equal(U[np.ix_(perm,perm)],U)
        results.append(dict(rank_difference=1 if x[2]==0 else 2,bare_overlap_len_5_3_1=scalars,cotransport_error=res))
    return results
def main():
    ans={str(p):data(p) for p in (2,3,5)}
    print(ans)
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
