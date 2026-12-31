"""Exact Gaussian-integral one-dressed-loss KL certificate for moving collision code."""
import numpy as np
import scipy.sparse as sp
import itertools as it,json
from exchange import affine_code
def maxabs(A):
    if sp.issparse(A):return int(np.max(np.abs(A.data))) if A.nnz else 0
    return int(np.max(np.abs(A)))
def pair_mat(A,B):
    # A=A_r+i A_i; return real and imaginary of A^dagger B with exact int64
    a,c=A;b,d=B
    return a.T@b+c.T@d,a.T@d-c.T@b
def main():
    states=list(it.combinations(range(18),6));n=len(states);loc={s:i for i,s in enumerate(states)}
    m=np.array([sum(i>=9 for i in s)-3 for s in states])
    C,tr=affine_code();C=np.rint(C*np.sqrt(3)).astype(int)
    # P entries are integer /3. Apply the exact single-particle beam splitter
    # (I+i sigma_x)/sqrt2 to six creation operators; denominator 3*8=24.
    P0=np.zeros((n,16),dtype=np.int64)
    P0[[loc[tuple(a)+tuple(9+i for i in b)] for a,b in it.product(tr,tr)]]=np.kron(C,C)
    Rr=np.zeros_like(P0);Ri=np.zeros_like(P0)
    terms=0;nonzero=0
    for j,s in enumerate(states):
        if not np.any(P0[j]):continue
        for mask in range(64):
            vs=[(i+9)%18 if (mask>>k)&1 else i for k,i in enumerate(s)]
            terms+=int(np.count_nonzero(P0[j]))
            if len(set(vs))<6:continue
            sign=(-1)**sum(a>b for a,b in it.combinations(vs,2))
            i=loc[tuple(sorted(vs))]
            order=mask.bit_count()%4
            if order in (0,2):Rr[i]+=sign*(1 if order==0 else -1)*P0[j]
            else:Ri[i]+=sign*(1 if order==1 else -1)*P0[j]
            nonzero+=int(np.count_nonzero(P0[j]))
    X=(sp.csr_matrix(Rr),sp.csr_matrix(Ri))
    Gr,Gi=pair_mat(X,X)
    assert maxabs(Gr-576*sp.eye(16,dtype=np.int64))==0 and maxabs(Gi)==0
    # The six-fermion state has gauge electric flux determined by site populations.
    # Each dressed loss returns to a COMMON five-fermion / compensator syndrome
    # coordinate using a supplied charge-reference Wilson shift. This is not
    # an assertion of correction of a truly escaped external charge.
    st5=list(it.combinations(range(18),5));loc5={s:i for i,s in enumerate(st5)};N=len(st5)
    L=[]
    for i in range(18):
        r=[];c=[];a=[]
        for j,s in enumerate(states):
            if i not in s:continue
            k=s.index(i);r.append(loc5[s[:k]+s[k+1:]]);c.append(j);a.append((-1)**k)
        L.append(sp.csr_matrix((np.array(a,dtype=np.int64),(r,c)),shape=(N,n)))
    def loss_group(mats,indices):
        return tuple(sp.hstack([L[i]@A for i in indices],format='csr')for A in mats)
    A=loss_group(X,range(18));Gr,Gi=pair_mat(A,A)
    assert maxabs(Gr-192*sp.eye(288,dtype=np.int64))==0 and maxabs(Gi)==0
    # For arbitrary phases diagonal in occupancy, same-site E_i^dagger E_j
    # preserve occupancy. Their KL matrix is therefore independent of phase.
    # Cross-site products change occupancy by exactly +-1. Prove each such
    # cross coefficient vanishes separately (before summing phase factors).
    cross=[]
    for k in range(-3,3):
        X1=tuple(sp.diags((m==k).astype(np.int64),dtype=np.int64)@A for A in X)
        X2=tuple(sp.diags((m==k+1).astype(np.int64),dtype=np.int64)@A for A in X)
        Y=loss_group(X1,range(9));Z=loss_group(X2,range(9,18))
        Mr,Mi=pair_mat(Y,Z)
        assert maxabs(Mr)==0 and maxabs(Mi)==0
        cross.append(dict(from_m=k,to_m=k+1,entries=Mr.shape[0]*Mr.shape[1],residual=0))
    # P0 normalization denominator 3, before splitter. Verify initial exact KL.
    B0=(sp.csr_matrix(P0),sp.csr_matrix(P0.shape,dtype=np.int64))
    Y0=loss_group(B0,range(18));Mr,Mi=pair_mat(Y0,Y0)
    assert maxabs(Mr-3*sp.eye(288,dtype=np.int64))==0 and maxabs(Mi)==0
    print(json.dumps(dict(fock_six_states=n,fock_five_states=N,beam_splitter_terms=terms,surviving_terms=nonzero,
        rotated_integer_denominator=24,exact_KL_numerator=192,individual_error_operator_blocks=324,
        adjacent_occupancy_cross_coefficients=cross,exact_initial_KL_numerator=3,
        conclusion='All diagonal occupancy phases preserve the dressed one-mode-loss KL condition on the rotating code. No true charge escape or continued error-transparent evolution assumed.'),indent=2))
if __name__=='__main__':main()
