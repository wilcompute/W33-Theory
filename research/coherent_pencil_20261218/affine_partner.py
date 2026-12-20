"""Exact linear response in the inverse of an affine Hermitian mass pencil."""
import numpy as np,json,sys
from pathlib import Path
def run(folder):
    rows=json.load(open(folder/'toe_pass13009_vectors.json'))
    sectors=json.load(open('partner_orbits.json'))['sectors']
    D=np.diag([1,1,1,-1,-1])
    Y=np.array([[1,0],[0,1],[0,0],[1,0],[0,1]])
    J=np.array([[0,1],[-1,0]])
    N=Y@J@Y.T
    assert not (Y.T@D@Y).any() and not (N@D@N).any()
    assert np.linalg.matrix_rank(N[:3,:3])==2
    result=[]
    for row in rows:
        alpha=row['alpha']
        A=np.array(row['A']);u=np.array(row['cross product']['o3'])
        # Reconstruct positive singular values from A_i sqrt(S_i) = alpha sqrt(det S) u_i.
        det=np.sqrt(np.prod((A/(alpha*u))**2))
        S=det*(alpha*u/A)**2
        v=np.cross(u,[0,0,1]);v/=np.linalg.norm(v)
        V=np.sqrt(S)[:,None]*np.column_stack([v,np.cross(u,v),u])
        assert np.allclose(alpha*np.cross(V[:,0],V[:,1]),A)
        assert np.allclose(V@V.T,np.diag(S))
        checks=[]
        for f in sectors:
            c=abs(f['B']);p=f['P']
            K=D/c-1j*alpha*p*(D@N@D)/c**2
            inv=c*D+1j*alpha*p*N
            assert np.allclose(K,K.conj().T) and np.allclose(K@inv,np.eye(5))
            assert np.allclose(np.linalg.det(K),1/c**5)
            effective=V@np.linalg.inv(K)[:3,:3]@V.T
            x,y,z=A
            expected=c*np.diag(S)+1j*p*np.array([[0,z,-y],[-z,0,x],[y,-x,0]])
            err=float(np.linalg.norm(effective-expected)/np.linalg.norm(expected))
            assert err<1e-10
            # Independent perturbation of just one negative entry, illustrating tuning.
            delta=np.zeros((5,5));delta[3,3]=1e-3/c
            changed=V@np.linalg.inv(K+delta)[:3,:3]@V.T
            checks.append(dict(Q=f['Q'],c=c,p=p,error=err,condition=float(np.linalg.cond(K)),
                 response_1permille=float(np.linalg.norm(changed-expected)/np.linalg.norm(expected))))
        result.append(dict(alpha=alpha,S=S.tolist(),checks=checks))
    return result
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'data'),indent=2))
