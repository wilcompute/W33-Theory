#!/usr/bin/env python3
"""Matrix-valued central orbital extension of the McKay joint block decomposition."""
from mckay import *

def orbit_extension():
    # Two-orbit spaces: arbitrary symmetric 2x2 coefficient matrices for central
    # shells; stacking may retain exact irreducible labels but lose [K,B]=0.
    v=octa(); data=group(v); N=len(v); m=2
    rel=data['rel']; U=data['U']; M=data['M']; dims=data['dims']
    A=np.isclose(v[rel,0],1/np.sqrt(2)).astype(float)
    C=np.isclose(v[rel,0],.5).astype(float)
    la=np.array([np.vdot(p,A).real/d**2 for p,d in zip(data['P'],dims)])
    lc=np.array([np.vdot(p,C).real/d**2 for p,d in zip(data['P'],dims)])
    results=[]
    for r in [0.,.125,.5,1.]:
        R=np.diag([1.,2.]); S=np.array([[.3,r],[r,.6]])
        K=np.kron(np.kron(A,np.eye(2)),R)+np.kron(np.kron(C,np.eye(2)),S)
        UU=np.kron(U,np.eye(2))
        B=UU.conj().T@K@UU
        mat=[a*R+c*S for a,c in zip(la,lc)]
        pairs=[(i,j) for i,j in it.product(range(len(dims)),repeat=2) if M[i,j]]
        prednorm=sum(M[i,j]*dims[i]*dims[j]*np.linalg.norm(mat[i]@mat[j]-mat[j]@mat[i])**2 for i,j in pairs)
        err=abs(np.linalg.norm(K@B-B@K)**2-prednorm)
        assert err<1e-8
        eig=np.sort(np.concatenate([np.tile(np.linalg.eigvalsh(mat[j]-mat[i]),M[i,j]*dims[i]*dims[j]) for i,j in pairs]))
        residual=np.max(abs(eig-np.linalg.eigvalsh(B-K)))
        assert residual<1e-9
        assert np.max(abs(eig+eig[::-1]))<1e-9
        results.append(dict(r=r,dimension=4*N,commutator_norm_squared=float(prednorm),norm_formula_residual=float(err),spectrum_residual=float(residual)))
    return results


if __name__=='__main__':
    print(json.dumps(orbit_extension(),indent=2))
