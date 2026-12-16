"""E8 switches, local fourth moments, extremal adjoint gaps and cubic payload."""
from itertools import combinations
from pathlib import Path
from collections import Counter
import numpy as np,json
import toe_20261216_adjoint_switch as e

def run():
    flags=Counter()
    types=Counter()
    for a in range(240):
        F=np.flatnonzero(e.dot[a]==1)
        H=2*e.R[F]-e.R[a]  # six times the projected weights
        G=H@H.T
        assert np.array_equal(G,18*(2*e.dot[np.ix_(F,F)]-1))
        assert set(G.ravel())=={-54,-18,18,54}
        ix=np.flatnonzero(np.arange(56)<np.argmin(G,axis=1))
        assert len(ix)==28
        U=H[ix]
        # Sum of projectors = 4 times the rank-seven projector.
        assert np.array_equal(U.T@U,216*np.eye(9,dtype=int)-24*np.ones((9,9),int)-12*np.outer(e.R[a],e.R[a]))
        D=G[np.ix_(ix,ix)]//18
        assert np.array_equal(D**2,8*np.eye(28,dtype=int)+1)
        for i in ix:
            b=int(F[i])
            labels=G[i]//18
            assert sorted(Counter(labels).values())==[1,1,27,27]
            orth=np.flatnonzero((e.dot[a]==0)&(e.dot[b]==0))
            assert len(orth)==72
            sector=F[labels==1]
            adj=(e.dot[np.ix_(sector,sector)]==1).astype(int)
            assert np.array_equal(adj@adj,8*np.eye(27,dtype=int)+2*adj+8)
            # Three mutually nonadjacent light weights have vanishing E6 sum.
            other=1-adj-np.eye(27,dtype=int)
            assert np.trace(other@other@other)==270
            line=lambda t:min(int(t),e.opp[t])
            flags[tuple(sorted((line(a),line(b),line(e.idx[tuple(e.R[a]-e.R[b])]))))]+=1
        types[len(F)]+=1
    assert len(flags)==1120 and set(flags.values())=={6}
    a=e.idx[(2,2,2,-1,-1,-1,-1,-1,-1)]
    F=np.flatnonzero(e.dot[a]==1)
    J=np.where(e.S[np.ix_(F,F)]==a,e.eps[np.ix_(F,F)],0)
    assert np.array_equal(J.T,-J) and np.array_equal(J.T@J,np.eye(56))
    # One generator in the compact Cartan, overall scale suppressed.
    b=F[0]
    q=2*e.dot[b,F]-1
    M=J*q[None,:]
    assert np.array_equal(M.T,M) and np.array_equal(M@M,np.diag(q*q))
    invariant=0
    loc={i:j for j,i in enumerate(F)}
    for r in np.flatnonzero(e.dot[a]==0):
        L=np.zeros_like(J)
        for j,t in enumerate(F):
            if e.S[r,t]>=0:L[loc[e.S[r,t]],j]=e.eps[r,t]
        assert not (L.T@J+J@L).any()
        good=not (L.T@M+M@L).any()
        assert good==(e.dot[b,r]==0)
        invariant+=int(good)
    assert invariant==72
    # No linear opposite Weyl block arises from simply copying the same sign.
    # Particle-hole doubled Hamiltonian in the spin-charge conjugate basis.
    p=np.array([[3,1-2j],[1+2j,-3]])
    K=np.kron(np.eye(56),p)
    m=np.kron(M,np.eye(2))
    BdG=np.block([[K,m],[m,-K]])
    assert np.array_equal(BdG@BdG,np.diag(np.tile(np.repeat(14+q*q,2),2)))
    return dict(root_tests=sum(types.values()),axes_per_root=28,unoriented_A2=len(flags),
                ratios=list(map(int,q)),invariant_root_count=invariant,
                root=int(a),axis=int(b),weight_order=F.tolist(),J_pairs=np.argwhere(J==1).tolist(),
                mass_squared={'1':54,'9':2},BdG_squared={'15':216,'23':8})
if __name__=='__main__':
    result=run()
    print(result['unoriented_A2'],result['invariant_root_count'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
