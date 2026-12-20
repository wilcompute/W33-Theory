"""Ward tests for virtual exchange sourced by two light spinor amplitudes."""
from transition_net import *
from charge_channels import model
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)];t=y*w@y.T
    z=y[~(t==7).any(1)];A=(z*w@z.T==5).astype(np.int64)
    S=z[:,11:];B=(S[:,:,None]*S[:,None,:]).reshape(128,-1)
    roots=[-6,-2,2,6,10,14,26]
    sm,Q=model()
    I=np.eye(16,dtype=int)
    T=[np.kron(a,I)+np.kron(I,a) for a in sm[:,11:,11:]]
    rows=[];bands=[];den=[]
    for l in roots:
        P=np.eye(128,dtype=np.int64);d=1
        for k in roots:
            if k!=l:P=P@(A-k*np.eye(128,dtype=np.int64));d*=l-k
        K=B.T@P@B
        if not K.any():continue
        R=np.array([a@K-K@a for a in T])
        assert (K*16%d==0).all()
        bands.append(l);den.append(d);rows.append(R/d)
    R=np.array(rows).reshape(len(rows),-1)
    assert np.array_equal(R*16,(R*16).round())
    gram=(R@R.T.conj()).real
    assert np.allclose(gram,np.round(gram))
    # Restore pure 14 output for any two spinor inputs by a polynomial in one-hop adjacency.
    C=B.copy();scale=1
    for k in [-2,2,10,26]:
        C=A@C-k*C;scale*=14-k
    H=z[:,7:11]
    assert np.array_equal(32*C,scale*H@(H.T@B))
    assert np.array_equal(gram,np.diag([65536,344064,40960,0,40960]))
    return dict(filter_denominator=scale,bands=bands,ward_gram=np.rint(gram).astype(int).tolist(),rank=int(np.linalg.matrix_rank(gram)),eigen=np.linalg.eigvalsh(gram).tolist())
if __name__=='__main__':print(json.dumps(run(),indent=2))
