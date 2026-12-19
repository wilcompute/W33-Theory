"""Canonical two-qubit Pauli geometry relative to the CSS polarization."""
import numpy as np, itertools,json
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
L=np.array([np.kron(Y,I),np.kron(Z,Y),np.kron(X,Y)])
R=np.array([np.kron(Y,X),np.kron(Y,Z),np.kron(I,Y)])
E=np.eye(4)
def commdim(G):
    return 16-int(np.linalg.matrix_rank(np.vstack([np.kron(E,m)-np.kron(m.T,E) for m in G])))
def run():
    for A in [L,R]:
        assert np.allclose([a@b+b@a for a in A for b in A],np.einsum('ij,kl->ijkl',np.eye(3),2*E).reshape(9,4,4))
    assert np.allclose(L[0]@L[1]@L[2],1j*E) and np.allclose(R[0]@R[1]@R[2],-1j*E)
    assert all(np.allclose(a@b,b@a) for a in L for b in R)
    M=np.array([[a@b for b in R] for a in L])
    assert np.linalg.matrix_rank(np.vstack([E.reshape(1,16),L.reshape(3,16),R.reshape(3,16),M.reshape(9,16)]))==16
    V=np.array([a+b for a,b in zip(L,-R)])/2
    # Build the commutator Casimir on the nine products.
    F=M.reshape(9,4,4)
    ad=np.array([np.einsum('aij,bij->ab',F.conj(),v@F-F@v)/4 for v in V])
    c=sum(a@a for a in ad)
    assert np.allclose(np.linalg.eigvalsh(c),[0,2,2,2,6,6,6,6,6])
    gl=[]
    for perm in itertools.permutations(range(1,4)):
        U=E[:,[0,*perm]]
        def find(a):
            return next(i for i,b in enumerate([*L,*R]) if np.allclose(U@a@U.T,b))
        ids=[find(a) for a in [*L,*R]]
        p=[i%3 for i in ids[:3]]
        odd=sum(i>j for i,j in itertools.combinations(p,2))%2
        assert ids==[j+3*odd for j in p]+[j+3*(1-odd) for j in p]
        gl.append(ids)
    # L and -R have matching orientation. Singlet projector is (I+sum L_i R_i)/4.
    h=(E+sum(M[i,i] for i in range(3)))/4
    assert np.allclose(h@h,h) and np.isclose(np.trace(h),1)
    return dict(permutations=gl,casimir=np.linalg.eigvalsh(c).round(8).tolist(),commutants=[commdim(G) for G in [L,R,V,[*L,*R]]])
if __name__=='__main__':print(json.dumps(run(),indent=2))
