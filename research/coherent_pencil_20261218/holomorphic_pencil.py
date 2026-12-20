"""Charged analytic spurion in a heavy bilinear, including kinetic mixing."""
import numpy as np,json
def run():
    I=np.eye(5)
    U=np.column_stack([(I[:,i]+s*I[:,i+3])/np.sqrt(2) for s in [1,-1] for i in [0,1]]+[I[:,2]])
    D=np.diag([1,1,1,-1,-1])
    W=np.array([[1,0],[0,1],[0,0],[1,0],[0,1]])
    Y=-1j*D@W@np.array([[0,1],[-1,0]])@W.T@D
    q=np.array([1,1,-1,-1,0])
    powers=-(q[:,None]+q)/2
    assert np.allclose((U.T@D@U)[powers!=0],0)
    assert np.allclose((U.T@Y@U)[powers!=1],0)
    rng=np.random.default_rng(69)
    def draw(n,m):return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
    err=[];broken=[];vertex=[]
    for _ in range(128):
        A=draw(5,5)*(powers==0)
        B=draw(5,5)*(powers==1)
        Z=draw(5,5)*(powers==-1)
        X=np.linalg.inv(A)
        assert np.linalg.norm(B@X@B)<1e-10
        L=draw(3,5);R=draw(5,3)
        def eff(s):
            M=A+s*B
            def change():
                F=draw(5,5)
                return np.linalg.inv(np.linalg.cholesky(I+F@F.conj().T).conj().T)
            P,Q=change(),change()
            target=L@(X-s*X@B@X)@R
            val=L@Q@np.linalg.solve(P.T@M@Q,P.T@R)
            err.append(float(np.linalg.norm(val-target)/np.linalg.norm(target)))
            return L@np.linalg.solve(M+.01*s.conjugate()*Z,R),L@Q@np.linalg.solve(P.T@M@Q,R)
        a,b,c=map(eff,[-1,0,1])
        for k,arr in enumerate([broken,vertex]):
            arr.append(float(np.linalg.norm(a[k]+c[k]-2*b[k])/np.linalg.norm(b[k])))
    assert max(err)<1e-9
    return dict(allowed=powers.tolist(),max_matching_error=max(err),median_conjugate_curvature=float(np.median(broken)),inconsistent_vertices=float(np.median(vertex)))
if __name__=='__main__':print(json.dumps(run(),indent=2))