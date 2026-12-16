"""Simultaneous mode preservation and zero-mode lifting with native phase controls."""
import json,numpy as np
from sympy import Matrix
from toe_20261216_exchange import E,P,read
def solve():
    m=[59,93,139];V=sorted(set(range(80))-{v for i in m for v in E[i]})
    A=np.array([[int((min(i,j),max(i,j)) in E) for j in V] for i in V])
    def b(w):return np.array([int((min(w,v),max(w,v)) in E) for v in V])
    x=b(23)-b(34);y=b(64)-b(77)
    K=np.stack([x,A@x,A@A@x-3*x,A@A@A@x-4*A@x],axis=1)
    print('end',K.T@y)
    assert np.array_equal(K.T@K,np.diag([4,12,12,24]))
    assert np.array_equal(A@K,K@np.array([[0,3,0,0],[1,0,1,0],[0,1,0,2],[0,0,1,0]]))
    dark=[i for i,(a,b1) in enumerate(E) if a in V and b1 in V and not K[V.index(a)].any() and not K[V.index(b1)].any()]
    assert 39 in dark
    H=A[:37,37:].copy()
    fixed=[i for i in range(37) if K[i].any()]
    deficiency=len(fixed)-Matrix(H[fixed]).rank()
    assert deficiency==2
    flips=[]
    for e in dark:
        if e==39:continue
        i,j=E[e];a,b1=V.index(i),V.index(j)-37
        H[a,b1]=-1
        if np.linalg.matrix_rank(H)>25+len(flips):flips.append(e)
        else:H[a,b1]=1
    i,j=V.index(9),V.index(70)-37
    ranks=[]
    for z in [-1,0,1]:
        H[i,j]=z
        T=Matrix(H)
        ranks.append([z,T.rank(),int(T.det(method='domain-ge'))])
    print(len(dark),flips,ranks)
    assert ranks==[[-1,34,0],[0,35,0],[1,35,0]]
    assert len(flips)==10 and len(dark)==51
    # A nonconstant 35-minor and rank drop at -1 certify all other complex phases.
    T=Matrix(H)
    J=list(T.rref()[1]);I=list(T[:,J].T.rref()[1])
    minor=int(T[I,J].det(method='domain-ge'))
    assert minor and i in I and j in J
    D=np.zeros((74,74),object);R=D.copy()
    for a,b1,l,h in next(r for r in read('charge_inertia')['rows'] if r['deleted']==m)['intervals']:
        i,j=V.index(a),V.index(b1);D[i,j]=D[j,i]=(l+h)//2;R[i,j]=R[j,i]=h-D[i,j]
    W=abs(K).T@R@abs(K)
    B=Matrix((K.T@D@K-np.diag(W.sum(1))).tolist())
    minors=[int(B[:i,:i].det()) for i in range(1,5)]
    assert min(minors)>0
    from itertools import combinations
    gap,a,b1=max((int(abs((D[i]-D[j])@x)-(R[i]+R[j])@abs(x)),V[i],V[j]) for i,j in combinations(range(74),2) if (K[i]==K[j]).all())
    assert gap>0
    return dict(vertices=V,basis=K.tolist(),opposite_projection=(K.T@y).tolist(),dark=dark,
                flips=flips,fixed_row_deficiency=deficiency,minor=[I,J,minor],rank_and_det=ranks,positive_minors=minors,leakage=[gap,a,b1])
if __name__=='__main__':
    (P/'toe_20261216_dark_results.json').write_text(json.dumps(solve(),indent=2)+'\n')
