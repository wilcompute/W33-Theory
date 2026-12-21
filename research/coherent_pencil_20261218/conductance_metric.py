"""DC homogenization, edge-observable reconstruction and Bloch curvature on the K4 cover."""
from crystal_walk import steps
from itertools import combinations
import numpy as np,json
edges=list(combinations(range(4),2))
B=np.array([np.eye(4)[j]-np.eye(4)[i] for i,j in edges])
W=np.array([steps()[i,j] for i,j in edges])
assert np.allclose(B.T@W,0) and np.allclose(W.T@W,4*np.eye(3))
def homogenize(c):
    C=np.diag(c)
    R=np.diag(1/c)
    # Fix the additive potential at vertex zero.
    b=B[:,1:]
    h=-np.linalg.solve(b.T@C@b,b.T@C@W)
    D=W+b@h
    assert np.allclose(B.T@C@D,0)
    H=D.T@C@D
    g=W.T@R@W/4
    assert np.allclose(H@g,4*np.eye(3))
    return H,g
def pack(h):return h[np.triu_indices(3)]
def band(c,k):
    d=np.array([np.exp(1j*k@w)*np.eye(4)[j]-np.eye(4)[i] for (i,j),w in zip(edges,W)])
    return np.linalg.eigvalsh(d.conj().T@np.diag(c)@d)[0]
def main():
    M=np.array([pack(np.outer(w,w)) for w in W]).T
    assert abs(round(np.linalg.det(M)))==16
    rng=np.random.default_rng(7212)
    errors=[]
    rates=[]
    for _ in range(128):
        c=np.exp(rng.uniform(-1.5,1.5,6))
        H,g=homogenize(c)
        assert np.allclose(np.linalg.solve(M,4*pack(g)),1/c)
        # Uniformization with a common holding scale, observations include directed traversals.
        P=-B.T@np.diag(c)@B
        tau=1/(2*max(-np.diag(P)))
        P=np.eye(4)+tau*P
        assert np.allclose(P.sum(1),1) and P.min()>=0
        joint=np.array([(P[i,j]+P[j,i])/4 for i,j in edges])
        assert np.allclose(2*joint/tau,c)
        k=rng.normal(size=3)
        k/=np.linalg.norm(k)
        errors.append([float(abs(band(c,k*z)/(z*z*(k@H@k)/4)-1)) for z in [.08,.04,.02]])
    for v in [1,2,3,4]:
        T=np.diag([v,1,1])
        rates.append([v,np.linalg.solve(M,4*pack(T)).tolist()])
    print(json.dumps(dict(dyad_det=int(round(np.linalg.det(M))),samples=len(errors),
        maximum_band_errors=np.max(errors,axis=0).tolist(),resistances=rates)))
if __name__=='__main__':main()
