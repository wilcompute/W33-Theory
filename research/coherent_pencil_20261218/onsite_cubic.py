"""Direct recovery of the light Albert cubic from the unweighted graph."""
from transition_net import *
from graded_248 import tensors
from charge_channels import model
def run():
    y=cloud();w=np.r_[1,1,1,np.full(24,2)];t=y*w@y.T
    z=y[~(t==7).any(1)];A=(z*w@z.T==5).astype(np.int64);X=z[:,7:]
    d=tensors()[0][7:,7:,7:]
    local=np.einsum("ia,ib,ic->abc",X,X,X)
    assert np.array_equal(local,2*d)
    sm,Q=model()
    for T in sm[:,7:,7:]:
        B=(T@local.reshape(20,-1)).reshape(20,20,20)
        assert not (B+B.transpose(1,2,0)+B.transpose(2,0,1)).any()
    roots=[-6,-2,2,6,10,14,26];ranks={}
    S=X[:,4:];pairs=(S[:,:,None]*S[:,None,:]).reshape(128,-1)
    for l in roots:
        P=np.eye(128,dtype=np.int64)
        for k in roots:
            if k!=l:P=P@(A-k*np.eye(128,dtype=np.int64))
        ranks[l]=int(np.linalg.matrix_rank(P@pairs))
    # Quantum vertex multiplication, Frobenius ratio of pair products surviving the light projection.
    gram=X.T@X
    norms=np.diag(gram)
    weight=float(((pairs.T@X)**2/norms).sum()/(pairs*pairs).sum())
    return dict(tensor_entries=local.size,nonzero=int(np.count_nonzero(local)),scale=2,checked_generators=len(sm),
                pair_ranks=ranks,light_frobenius_fraction=weight)
if __name__=='__main__':print(json.dumps(run(),indent=2))
