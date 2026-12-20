"""Exact signed-coordinate infinitesimal symmetry of the graph's light trilinear."""
from transition_net import *
from gauge_intersection import restrict
from three_axes import kernel,split,model,common
def run():
    v=cloud();w=np.r_[1,1,1,np.full(24,2)]
    X=v[~(v*w@v.T==7).any(1),7:]
    D=np.einsum('ai,aj,ak->ijk',X[:,:4],X[:,4:],X[:,4:])
    assert not (D%4).any()
    C=D//4
    assert np.array_equal(C[:,None]@C[None,:]+C[None,:]@C[:,None],2*np.eye(4)[:,:,None,None]*np.eye(16))
    # Infinitesimal real skew or imaginary symmetric block generators.
    chi=C[0]@C[1]@C[2]@C[3]
    assert np.array_equal(chi@chi,np.eye(16)) and chi.trace()==0
    dims=[];blocks=[]
    for sign in (-1,1):
        basis=[]
        for block in (range(4),range(4,20)):
            for i,j in itertools.combinations_with_replacement(block,2):
                if i==j and sign==-1:continue
                A=np.zeros((27,27),dtype=np.int64);A[i,j]=1;A[j,i]=sign
                basis.append(A)
        def defect(M):
            B=M[:,4:20,4:20]
            return np.einsum('nab,bij->naij',M[:,:4,:4],C)+B[:,None]@C+C@B[:,None].transpose(0,1,3,2)
        A=restrict(np.array(basis),defect)
        dims.append(len(A))
        blocks.extend(A[:,:20,:20]*(1 if sign==-1 else 1j))
    blocks=np.array(blocks)
    assert not (blocks[:,4:,4:]@chi-chi@blocks[:,4:,4:]).any()
    traces=np.c_[blocks[:,:4,:4].trace(axis1=1,axis2=2),blocks[:,4:,4:].trace(axis1=1,axis2=2),
                 (blocks[:,4:,4:]@chi).trace(axis1=1,axis2=2)]
    ps=kernel(blocks,split(traces))
    assert len(ps)==21
    brackets=np.array([a@b-b@a for a,b in itertools.combinations(blocks,2)])
    assert np.linalg.matrix_rank(split(brackets.reshape(len(brackets),-1)))==21
    # Recover sparse axes: row-support components for S are two disjoint K4,4 with all four signs.
    edges=Counter(tuple(np.flatnonzero(x)) for x in X[:,4:])
    assert all(v==4 for v in edges.values()) and len({tuple(x) for x in X[:,4:]})==128
    assert set(edges)=={(i,j) for k in (0,4) for i in range(k,k+4) for j in range(12-k,16-k)}
    assert (np.count_nonzero(X[:,:4],axis=1)==1).all()
    assert (np.count_nonzero(X[:,:4],axis=0)==32).all()
    pure=np.eye(20)[4]+1j*np.eye(20)[6]
    sm=kernel(ps,split(pure@ps))
    assert len(sm)==12
    # Compare the reconstructed action only after computing it in graph coordinates.
    old,Q=model()
    assert np.linalg.matrix_rank(np.vstack([split(sm.reshape(12,-1)),split(old[:,7:,7:].reshape(12,-1))]))==12
    Z=common(sm,sm)
    assert len(Z)==1
    charge=1j*Z[0]
    scale=round(np.sqrt(np.trace(charge[4:,4:]@charge[4:,4:]).real/120))
    assert np.array_equal(charge,scale*Q[7:,7:]) or np.array_equal(charge,-scale*Q[7:,7:])
    assert scale>0
    scan=Counter()
    for i,j in itertools.combinations(range(16),2):
        v=np.eye(20)[4+i]+1j*np.eye(20)[4+j]
        scan[len(kernel(ps,split(v@ps)))]+=1
    return dict(traceless=len(ps),fixed_vector=len(sm),scan=scan,center=len(Z),chirality=chi.diagonal().tolist(),skew=dims[0],imaginary=dims[1],continuous=sum(dims),clifford_checks=16)
if __name__=='__main__':print(json.dumps(run(),indent=2))
