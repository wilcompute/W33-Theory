"""A rank-four source, a probe made of the same gates and a missing comparison."""
from contest import decode,json
import numpy as np
def words(n,steps,seed):
    # Three wires, one excitation. Discard the symmetric direction.
    B=np.array([[1,1],[-1,1],[0,-2]])/np.sqrt([2,6])
    S=np.array([B.T@np.eye(3)[order]@B for order in ([1,0,2],[0,2,1])])
    theta=np.arccos(1/3)
    G=np.cos(theta)*np.eye(2)-1j*np.sin(theta)*S
    pool=np.array([np.eye(2),*G,*G.conj()])
    rng=np.random.default_rng(seed)
    U=np.tile(np.eye(2,dtype=complex),(n,1,1))
    for _ in range(steps):U=pool[rng.integers(5,size=n)]@U
    return U

def moments(steps,n=50000):
    U=words(n,steps,19)
    a=U.trace(axis1=1,axis2=2).real/2
    return [steps,float(a.mean()),float((a**2).mean()),float((a**4).mean()),float((a**6).mean())]

def score(A,B):
    return np.einsum('nij,mij->nm',A.conj(),B).real/2

def trial(n=32,steps=48):
    U=words(n,64,333)
    G=score(U,U)
    R=(1-G)/2
    w,M,V=decode(R)
    assert np.linalg.matrix_rank(G,tol=1e-9)==4
    # Direct gate probes. No eigenvectors, input dimension or neighbours used
    # to choose winner and second. Kernel exponent four from the wire algebra.
    obs=np.zeros_like(G)
    for seed in range(20):
        A=words(10000,steps,seed+700)
        z=score(A,U)
        i=z.argmax(1)
        best=z[np.arange(len(i)),i]
        assert best.min()>0
        gap=best[:,None]-z
        denom=R[i].copy()
        denom[np.arange(len(i)),i]=1
        gap[np.arange(len(i)),i]=np.inf
        j=(gap/denom).argmin(1)
        np.add.at(obs,(i,j),best**(-4)/R[i,j])
    P=obs/obs.sum(1)[:,None]
    tv=abs(P-M/M.sum(1)[:,None]).sum(1)/2
    assert obs[M==0].sum()==0 and tv.mean()<.08
    # Hidden comparison from three anchors plus two oriented traces
    a,b,c,d,e=U[:5]
    ids=[0,1,2]
    H=G[:3,:3];det=np.linalg.det(H)
    p=G[3,ids]@np.linalg.solve(H,G[ids,4])
    def orientation(q):
        t=(a.conj().T@b@c.conj().T@q).trace().real/2
        v=score(U[:3],q[None])[:,0]
        return t-(H[0,1]*v[2]-H[0,2]*v[1]+v[0]*H[1,2])
    prediction=p+orientation(d)*orientation(e)/det
    assert abs(prediction-G[3,4])<1e-9
    return dict(n=n,edges=w.m,mean_tv=tv.mean(),max_tv=tv.max(),missed=int(((M>0)&(P==0)).sum()),
                false=int(((P>0)&(M==0)).sum()),orientation_prediction=prediction,
                comparison=G[3,4],reflected=2*p-prediction,anchor_det=det)
if __name__=='__main__':print(json.dumps(dict(short=trial(),long=trial(steps=256),moments=[moments(k) for k in (4,12,32,64,128)]),indent=2))
