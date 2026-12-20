"""Quaternion cycles and simultaneous stabilizers, using the same 27 coordinates."""
from charge_channels import *
def kernel(V,F):
    # column constraints on coefficients of supplied independent matrices
    U=np.eye(len(V),dtype=np.int64)
    for row in F.T:
        z=U@row
        if not z.any():continue
        k=np.flatnonzero(z)[0]
        assert int(abs(z).max())*int(abs(U).max())<2**50
        U=np.delete(z[k]*U-z[:,None]*U[k],k,axis=0)
        if not len(U):return V[:0]
        U//=np.gcd.reduce(abs(U),axis=1)[:,None]
    assert not (U@F).any()
    return np.einsum('ij,jkl->ikl',U,V)
def split(A):
    assert np.max(abs(A-np.rint(A)))<1e-10
    return np.c_[A.real,A.imag].astype(np.int64)
def common(V,W):
    for M in W:
        if not len(V):break
        V=kernel(V,split((V@M-M@V).reshape(len(V),-1)))
    return V
def run():
    J,_=product();G=next(actions());sm,Q=model()
    R=np.eye(27,dtype=int)
    for k in (3,11,19):
        R[k:k+8]=R[[k+i for i in [0,2,3,1,4,6,7,5]]]
    assert np.array_equal(R@R@R,np.eye(27)) and np.array_equal(J@R,J[R.argmax(1)[:,None],R.argmax(1)[None,:]])
    assert not comm(G[32])(R).any() and not comm(G[35])(R).any()
    W=sm
    dims=[]
    for j in [2,3,1]:
        s=np.eye(27)[11]+1j*np.eye(27)[11+j]
        W=kernel(W,split(s@W));dims.append(len(W))
    D,L=algebras()
    C=common(np.concatenate([D,1j*L]),sm)
    derived=rank(sparse(np.c_[B.real,B.imag].astype(int)) for x,y in itertools.combinations(C,2) for B in [x@y-y@x])
    t={bytes(m) for m in G}
    slices=[{0,1,2,3,3+j,11,11+j,19,19+j} for j in (1,2,3)]
    return dict(shared_dims=dims,slice_union=len(set.union(*slices)),slice_common=len(set.intersection(*slices)),
                transformed_group_overlap=sum(int(bytes(R.T@m@R) in t) for m in G),centralizer=len(C),derived=derived)
if __name__=='__main__':print(json.dumps(run(),indent=2))
