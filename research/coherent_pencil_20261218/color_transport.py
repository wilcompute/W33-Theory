"""Recover complex qubit lines including phases directly from sparse graph vacua."""
import numpy as np,json,itertools
from collections import Counter
from vacuum_landscape import geometry

def rays():
    _,_,_,C,chi=geometry()
    L=np.array([a@b for a,b in itertools.combinations(C,2)])
    # Select one weak spin, leaving the color four-space.
    d,V=np.linalg.eigh((np.eye(16)-chi)@(np.eye(16)+1j*L[0])/4)
    V=V[:,d>.5]
    assert V.shape==(16,4)
    rays=[]
    for a,b in itertools.combinations(np.eye(16),2):
        for s in (-1,1):
            z=(a+1j*s*b)/np.sqrt(2)
            if not np.allclose(chi@z,z) or not np.isclose(np.linalg.norm((L@z)@z.conj())**2,2):continue
            X=V.conj().T@(C@z).T
            P=X@X.conj().T/2
            assert np.allclose(P@P,P) and np.isclose(P.trace(),1)
            u=np.linalg.eigh(P)[1][:,-1]
            if all(abs(v.conj()@u)<.99 for v in rays):rays.append(u)
    assert len(rays)==12
    R=np.array(rays)
    M=np.round(abs(R.conj()@R.T)**2,8)
    order=np.argsort(-(M@M)[0])
    return R[order]

def run():
    R=rays()
    P=R[:,:,None]*R[:,None,:].conj()
    def rank(mats):return int(np.linalg.matrix_rank(np.reshape(mats,(-1,16)),tol=1e-8))
    assert rank(P)==8
    assert np.linalg.norm(R[:6].conj()@R[6:].T)<1e-9
    B=R.conj()@R.T
    hist=Counter()
    for i,j,k in itertools.permutations(range(12),3):
        w=B[i,j]*B[j,k]*B[k,i]
        if abs(w)>1e-8:
            assert np.isclose(abs(w),1/np.sqrt(8))
            hist[int(round(np.angle(w)*4/np.pi))]+=1
    assert hist=={-1:48,1:48}
    phases={}
    for n in range(1,7):
        G=B**n
        phases[n]=dict(rank=int(np.linalg.matrix_rank(G,tol=1e-8)),spectrum=np.round(np.linalg.eigvalsh(G),8).tolist())
        if n==4:
            p=np.ones(12,complex)
            for start in (0,6):
                for j in range(start,start+6):
                    if j==start:continue
                    k=next(k for k in range(12) if k not in (start,j) and abs(G[start,k]*G[k,j])>.01)
                    p[j]=np.conj(G[start,k]*G[k,j])*16
            assert np.allclose(p.conj()[:,None]*G*p,np.eye(12)-.25*(np.isclose(abs(B)**2,.5)))
    bridge=np.outer(R[0],R[6].conj())
    closure=list(P)+[bridge+bridge.conj().T]
    for _ in range(3):
        X=np.array([a@b for a in closure for b in closure]).reshape(-1,16)
        _,s,U=np.linalg.svd(X,full_matrices=False)
        closure=U[s>1e-9].reshape(-1,4,4)
    assert len(closure)==16
    return dict(phase_pi_over_4=dict(hist),tensor=phases,rank=rank(P),with_one_bridge=len(closure))
if __name__=='__main__':print(json.dumps(run(),indent=2))