"""Spectral and cubic tests in the actual Albert basis, charge convention Q=6Y."""
from spinor_selector import *
def spectral(Q,weights):
    I=np.eye(len(Q));proj={};total=np.zeros_like(Q)
    for q,m in weights.items():
        a=I;d=1
        for t in weights:
            if t!=q:a=a@(Q-t*I);d*=q-t
        assert np.array_equal(a@Q,q*a) and a.trace()==d*m
        proj[q]=a/d;total+=a/d
    assert np.allclose(total,I)
    return proj
def model():
    G=next(actions());D,B=spin_basis()
    D=restrict(D,comm(G[32]));B=restrict(B,comm(G[32]))
    r=json.load(open('spinor_selector.json'))['selected']
    L=np.concatenate([D,1j*B])
    sm=np.einsum('ab,bij->aij',r['basis_coefficients'],L)
    Q=1j*np.einsum('a,aij->ij',r['centre_coefficients'][0],L)/2
    assert not (Q@sm-sm@Q).any()
    return sm,Q
def run():
    sm,Q=model()
    G=next(actions())
    S=spectral(Q[11:,11:],{0:1,1:6,2:3,-3:2,-4:3,6:1})
    V=spectral(Q[:11,:11],{0:1,2:3,-2:3,3:2,-3:2})
    assert np.array_equal(sum((-1)**q*P for q,P in S.items()),G[3,11:,11:])
    assert np.array_equal(sum((-1)**q*P for q,P in V.items()),G[3,:11,:11])
    J,N=product()
    C=np.zeros((11,16,16))
    for (i,j,k),a in N.items():
        if j>=11:
            C[i,j-11,k-11]+=a;C[i,k-11,j-11]+=a
    channels=[]
    for z in sorted(V):
        for x,y in itertools.combinations_with_replacement(sorted(S),2):
            W=np.einsum('ai,bj,ck,ijk->abc',V[z],S[x],S[y],C,optimize=True)
            if abs(W).max()<1e-9:continue
            assert z+x+y==0
            channels.append([z,x,y,int(np.linalg.matrix_rank(W.reshape(11,256)))])
    # Within compact SM, commute with all three real boosts, including rotations by Jacobi.
    B=spin_basis()[1];cuts={}
    for p in itertools.combinations(range(5),3):
        F=np.concatenate([(sm@B[i]-B[i]@sm).reshape(12,-1) for i in p],axis=1)
        cuts[str(p)]=12-rank(map(sparse,np.c_[F.real,F.imag].astype(int)))
    signs={q:round((P@G[32,11:,11:]).trace().real/P.trace().real) for q,P in S.items()}
    assert all(np.array_equal(P@G[32,11:,11:],signs[q]*P) for q,P in S.items())
    return dict(channels=channels,sign32=signs,commuting_gauge=cuts)
if __name__=='__main__':print(json.dumps(run(),indent=2))
