"""Compare all ten external responses for a de Sitter 1-5 move."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from toe_pass13151_curved import np,ETA,P4,second,sphere

def test(seed):
    X,T=sphere(24,seed)
    Y=X[T[np.argmax(abs(np.linalg.det(X[T])))]]
    t=np.array([.23]*4+[.36])
    Z=np.c_[np.sinh(t),np.cosh(t)[:,None]*Y[[0,1,2,3,3]]]
    a=np.array([.17,.21,.19,.25,.18])
    p=a@Z
    Z=np.vstack([Z,p/np.sqrt((p*ETA)@p)])
    G=(Z*ETA)@Z.T
    V=np.array([list(range(5))]+[[j for j in range(6) if j!=i] for i in range(5)])
    blocks=G[V[:,:,None],V[:,None,:]]
    assert np.all(np.linalg.det(blocks)<0)
    H=second(blocks)
    M=np.zeros((15,15))
    keys={tuple(e):k for k,e in enumerate(P4)}
    keys.update({(i,5):10+i for i in range(5)})
    for v,h in zip(V[1:],H[1:]):
        ix=[keys[tuple(v[e])] for e in P4]
        M[np.ix_(ix,ix)]+=h
    A,B,D=M[:10,:10],M[10:,:10],M[10:,10:]
    s=np.linalg.svd(D,compute_uv=False)
    K=-np.linalg.pinv(D,rcond=1e-7)@B
    F=A+B.T@K
    # Spatial TT probes in a local frame. Midpoint sampling of a plane wave.
    i,j=P4.T
    d=(Z[j]-Z[i])[:,1:]
    u=np.linalg.svd(Y.mean(0)[None])[2][1:]
    x,y,_=(d@u.T).T
    phase=np.cos(3*((Z[i,1:]+Z[j,1:])@u[2]/2-(t[i]+t[j])/2))
    Q=phase[:,None]*np.c_[x*x-y*y,2*x*y]
    norm=np.linalg.norm
    err=norm(F-H[0])/norm(H[0])
    rel=norm((F-H[0])@Q,axis=0)/norm(H[0]@Q,axis=0)
    res=norm(D@K+B)/norm(B)
    assert max(err,res,*rel,s[1]/s[0])<1e-6
    return dict(seed=seed,second_singular_ratio=s[1]/s[0],internal=res,all_external=err,
                plus_cross=rel.tolist(),frozen_error=norm(A-H[0])/norm(H[0]))
if __name__=='__main__':print(json.dumps([test(i) for i in range(1,11)],indent=2))
