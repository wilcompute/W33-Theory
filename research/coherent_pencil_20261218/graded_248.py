"""Integer identities for the Z3 presentation of complex E8, in the committed 27 basis."""
from gauge_intersection import *
def tensors():
    _,N=product()
    d=np.zeros((27,)*3,dtype=np.int64)
    for m,v in N.items():
        for p in itertools.permutations(m):d[p]+=v
    w=np.r_[1,1,1,np.full(24,2,dtype=np.int64)]
    dual=4*d
    for i in range(3):
        z=w.reshape([27 if j==i else 1 for j in range(3)])
        assert not (dual%z).any()
        dual=dual//z
    assert np.array_equal(d.reshape(27,-1)@dual.reshape(27,-1).T,40*np.eye(27))
    return d,dual
def run():
    d,h=tensors();I=np.eye(27,dtype=np.int64)
    # 12 times the e6 component of [x_i, dual^k]. Row j -> column l.
    M=-3*np.einsum('ijm,mkl->ikjl',d,h)+12*np.einsum('jk,il->ikjl',I,I)+4*np.einsum('ik,jl->ikjl',I,I)
    assert not np.trace(M,axis1=2,axis2=3).any()
    flat=M.reshape(729,729)
    # Trace projector on row matrices has first two indices reversed.
    P=M.swapaxes(0,1).reshape(729,729)
    assert np.array_equal(P@P,72*P) and np.trace(P)==78*72
    # Check cubic preservation for every mixed bracket and then the xxx and dual Jacobi sums.
    for A in M.reshape(-1,27,27):
        t=(A@d.reshape(27,-1)).reshape(27,27,27)
        assert not (t+t.transpose(1,2,0)+t.transpose(2,0,1)).any()
    for C,B in [(d,M),(h,M.swapaxes(0,1))]:
        for i in range(27):
            # sum_m C[i,j,m] B[k,m] + cyclic
            X=np.einsum('jm,kmab->jkab',C[i],B,optimize=True)
            Y=np.einsum('jkm,mab->jkab',C,B[i],optimize=True)
            assert not (X+X.swapaxes(0,1)+Y).any()
    # For xxy Jacobi the delta_ac delta_bd coefficient is exactly this defining identity.
    # The dual y y x case follows by exchanging d,h and negative transpose.
    assert np.array_equal(M,M.transpose(2,3,0,1))
    G=next(actions());points=np.array([point([i,j]) for i in [0,1,2,3,8,9,10,11] for j in [4,5,6,7,12,13,14,15]])
    J,_=product();W=np.r_[1,1,1,np.full(24,2)]
    for y in points:
        A=np.einsum('i,ijk->jk',y,J)
        X=3*(A-3*I);Y=A@(6*I-A)
        # Gaussian integer gate scaled by nine.
        U=X+1j*Y
        assert np.array_equal(U@np.diag(W)@U.conj().T,81*np.diag(W))
        assert np.array_equal(np.einsum('ia,jb,kc,abc->ijk',U,U,U,d,optimize=True),729*d)
    return dict(dimensions=[78,8,81,81],mixed_rank=78,gate_tests=len(points),signed_actions=len(G),
        d_nonzero=int(np.count_nonzero(d)),dual_scaled_nonzero=int(np.count_nonzero(h)),
        family_pair_counts=[int(i!=j) for i in range(3) for j in range(3)])
if __name__=='__main__':print(json.dumps(run(),indent=2))
