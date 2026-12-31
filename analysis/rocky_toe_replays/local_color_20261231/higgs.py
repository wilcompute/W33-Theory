"""Gauge response as a real Gram matrix, with a second misaligned doublet."""
from fractions import Fraction as F
import numpy as np,json
def indices(n,w=F(1)):
    # Weight w on the lepton sector as a response, not a change to anomaly counting.
    C=F(2);W=F(n+w,2)
    Y=sum(F(d*q*q,4*n*n) for d,q in [(2*n,1),(n,-1-n),(n,n-1)])+w*F(3,2)
    return dict(colors=n,lepton_weight=str(w),C=str(C),W=str(W),Y=str(Y),sin_squared=str(W/(W+Y)))
def test():
    x=np.array([[0,1],[1,0]])
    y=np.array([[0,-1j],[1j,0]])
    z=np.diag([1,-1])
    rows=[]
    for g,gp in [(1.,1.),(.8,.3),(1.,np.sqrt(.6))]:
        ops=np.array([g*x,g*y,g*z,gp*np.eye(2)])/2
        for angle in (0.,.02,.1,1.,np.pi):
            a=np.array([0,1]);b=np.array([np.sin(angle/2),np.cos(angle/2)])
            J=np.hstack([ops@a,ops@b])
            M=(J@J.conj().T).real
            T=np.linalg.eigvalsh(M)
            assert np.isclose(np.linalg.det(M),g**6*gp**2*np.sin(angle/2)**2/16,atol=1e-14)
            assert np.linalg.matrix_rank(M)==(3 if angle==0 else 4)
            if angle==0:assert np.linalg.norm(M@np.array([0,0,gp,g]))<1e-13
            rows.append(dict(g=g,gp=gp,angle=angle,eigenvalues=T.tolist()))
    table=[indices(n) for n in (3,5,7,9)]+[indices(3,F(2))]
    for n in range(3,50):
        assert F(indices(n)['sin_squared'])==F(n,2*(n+1))
    return dict(table=table,spectra=rows)
if __name__=='__main__':print(json.dumps(test(),indent=2))
