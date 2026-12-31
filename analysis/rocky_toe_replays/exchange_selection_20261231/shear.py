"""Frame anisotropy, a finite isotropic repair and its cubic obstruction."""
import numpy as np,json
from itertools import combinations
from scipy.spatial.transform import Rotation
def run():
    I=np.eye(3)
    B=np.array([(np.outer(x,y)+np.outer(y,x))/np.sqrt(2) for x,y in combinations(I,2)]+[np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)])
    E=np.array([(x+q*y)/np.sqrt(2) for x,y in combinations(I,2) for q in [-1,1]])
    def frame(E):return np.einsum('ki,aij,kj->ka',E,B,E)
    F=frame(E)
    W=F.T@F
    assert np.allclose(W,np.diag([1]*3+[.5]*2))
    Y=8*np.eye(5)-10*W
    assert np.allclose(Y,np.diag([-2]*3+[3]*2))
    def D(r):return np.einsum('aij,bij->ab',B,r@B@r.T)
    r=Rotation.from_rotvec([0,0,np.pi/4]).as_matrix()
    contrast=float(np.linalg.norm(Y@D(r)-D(r)@Y,2))
    assert abs(contrast-5)<1e-12
    def tt(n):
        _,_,V=np.linalg.svd((B@n).T)
        return np.linalg.eigvalsh(V[3:]@W@V[3:].T).tolist()
    T=Rotation.create_group('I').as_matrix()
    sets=[]
    for R in T:
        A=E@R.T
        if not any((abs(A@G.T).max(axis=1)>1-1e-9).all() for G in sets):sets.append(A)
    assert len(sets)==5
    P=np.vstack(sets)
    def moment(Q,k):
        Z=frame(Q)
        return np.einsum('ia,ib,ic->abc',Z,Z,Z)/len(Z) if k==3 else Z.T@Z/len(Z)
    assert np.allclose(moment(P,2),np.eye(5)*2/15)
    # Average the icosahedral directions with the five frames to cancel order-six anisotropy.
    axes=Rotation.from_matrix(T).as_rotvec()
    U=axes[np.isclose(np.linalg.norm(axes,axis=1),2*np.pi/3)]/(2*np.pi/3)
    goal=(8/105)*np.einsum('aij,bjk,cki->abc',B,B,B)
    X=moment(P,3);Z=moment(U,3)
    w=float(((goal-X)*(Z-X)).sum()/((Z-X)**2).sum())
    err=float(np.linalg.norm((1-w)*X+w*Z-goal))
    assert 0<w<1 and err<1e-12 and np.allclose(moment(U,2),moment(P,2))
    assert abs(w-117/245)<1e-12
    # Every monomial through degree nine against the exact sphere average.
    import math
    df=lambda n:math.prod(range(n,0,-2))
    errors=[]
    for d in range(2,11,2):
        errd=0.
        for i in range(d+1):
            for j in range(d-i+1):
                a=[i,j,d-i-j]
                exact=0 if any(n%2 for n in a) else math.prod(df(n-1) for n in a)/df(d+1)
                avg=lambda V:float(np.prod(V**a,axis=1).mean())
                errd=max(errd,abs((1-w)*avg(P)+w*avg(U)-exact))
        errors.append(errd)
    assert max(errors[:-1])<1e-12 and errors[-1]>1e-6
    return dict(spectrum=np.linalg.eigvalsh(W).tolist(),mix=contrast,axis=tt(I[0]),
                diagonal=tt(np.ones(3)/np.sqrt(3)),frames=len(sets),
                monomial_errors=errors,axis_weight=w,before=float(np.linalg.norm(X-goal)),after=err)
if __name__=='__main__':print(json.dumps(run(),indent=2))
