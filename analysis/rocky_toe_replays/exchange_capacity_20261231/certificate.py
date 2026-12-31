"""Exact locality and positive parent certificate in six-pentad coordinates."""
from singlet import *
import sympy as s
from scipy.linalg import qr,helmert
from pathlib import Path
def terms():
    Z=6*np.eye(6,dtype=int)-np.ones((6,6),dtype=int)
    P=outer()
    for t in combinations(range(6),3):
        a,b,c=[P[e] for e in combinations(t,2)]
        G=[np.eye(6,dtype=int),a,b,c,a@b,b@a]
        for x,y in product(G,repeat=2):
            u=np.kron(Z@x,Z@y)
            yield u+u.T
def pair_test():
    I=np.eye(6,dtype=int)
    Z=6*I-np.ones_like(I)
    L=[np.kron(Z,Z)]
    for p in outer().values():
        L.extend(np.kron(Z@x,Z@y) for x,y in [(p,I),(I,p),(p,p)])
    X=np.array(L)
    K=np.stack([A.ravel(),B.ravel()]).T
    D=s.Matrix((X@K).reshape(len(X),-1).T)
    T=s.Matrix([np.trace(X,axis1=1,axis2=2).tolist()])
    rank=lambda M:len(M.to_DM().convert_to(s.QQ).rref()[1])
    assert rank(D)==rank(D.col_join(T))
    return int(rank(D))
def generate():
    from search_parent import search
    X=np.array(list(terms()))
    H=np.kron(helmert(6),helmert(6))
    goal=H.T@search()@H
    idx=qr(X.reshape(len(X),-1).T,pivoting=True,mode='economic')[2][:115]
    X=X[idx]
    coeff=np.linalg.lstsq(X.reshape(115,-1).T,goal.ravel(),rcond=1e-10)[0]
    K=np.stack([A.ravel(),B.ravel()]).T
    D=s.Matrix((X@K).reshape(115,-1).T)
    R,piv=D.rref()
    free=[k for k in range(115) if k not in piv]
    v=s.Matrix([round(x*1e10) for x in coeff])
    for i,j in enumerate(piv):v[j]=-sum(R[i,k]*v[k] for k in free)
    assert D*v==s.zeros(72,1)
    v=v*s.ilcm(*(x.q for x in v))
    return {str(int(i)):int(x) for i,x in zip(idx,v) if x}
def check(d):
    H=s.zeros(36)
    for i,X in enumerate(terms()):
        if str(i) in d:H+=s.Matrix(X)*d[str(i)]
    K=s.Matrix(np.stack([A.ravel(),B.ravel()]).T)
    assert H*K==s.zeros(36,2)
    # H has rank at most 23 because it acts in 25 dimensions and kills A,B.
    # Positive definiteness of a principal block of size 23 saturates inertia.
    indices=qr(np.array(H,float),pivoting=True)[2][:23].tolist()
    h=H.extract(indices,indices)
    determinants=[h[:k,:k].det(method='domain-ge') for k in range(1,24)]
    assert all(x>0 for x in determinants)
    eig=np.linalg.eigvalsh(np.array(H,float))
    return dict(pair_rank=pair_test(),positive_rank=23,gap_over_width=float(eig[-23]/eig[-1]),terms=len(d))
if __name__=='__main__':
    print(json.dumps(check(json.loads(Path(__file__).with_name('parent_terms.json').read_text())),indent=2))
