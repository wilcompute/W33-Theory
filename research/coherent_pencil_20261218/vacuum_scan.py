"""Check all sign-compatible coordinate pure spinors and all invariant three-planes."""
from three_axes import *
def run():
    G=next(actions());D,B=spin_basis()
    F=np.concatenate([restrict(D,comm(G[32])),1j*restrict(B,comm(G[32]))])
    hist=Counter();charges=Counter();vac=[];all_common=F
    for n in [0,4,8,12]:
        for i,j in itertools.combinations(range(n,n+4),2):
            v=np.eye(27)[11+i]+1j*np.eye(27)[11+j]
            assert not (v@B@v).any()
            A=kernel(F,split(v@F))
            assert len(A)==12
            Z=common(A,A);assert len(Z)==1
            Q=1j*Z[0]
            # normalize by trace(6Y)^2 = 120 on the 16
            scale=int(round(np.sqrt((Q@Q)[11:,11:].trace().real/120)))
            assert scale>0
            Q=Q/scale
            if np.linalg.matrix_rank(Q[11:,11:]-np.eye(16))!=10:Q=-Q
            S=spectral(Q[11:,11:],{0:1,1:6,2:3,-3:2,-4:3,6:1})
            V=spectral(Q[:11,:11],{0:1,2:3,-2:3,3:2,-3:2})
            assert np.array_equal(sum((-1)**q*P for q,P in S.items()),G[3 if n in (0,8) else 32,11:,11:])
            assert np.array_equal(sum((-1)**q*P for q,P in V.items()),G[32,:11,:11])
            for p in itertools.combinations(range(5),3):
                hist[len(common(A,B[list(p)]))]+=1
            charges[tuple(Q.flatten())]+=1
            vac.append((i,j,3 if n in (0,8) else 32))
            if len(all_common):all_common=kernel(all_common,split(v@all_common))
    return dict(vacua=vac,distinct_charge_matrices=len(charges),cut_hist=hist,simultaneous=len(all_common))
if __name__=='__main__':print(json.dumps(run(),indent=2))
