"""Two/three particle parity-cover test, spin-transport obstruction, gauge-dressed
pair creation on an actual native octagon, no relativistic dynamics asserted."""
import numpy as np,itertools as it,json,subprocess,tempfile,shutil
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
def short_cycle_check(adj):
    counts={4:0,6:0}
    for k in counts:
        def walk(p):
            if len(p)==k:
                return int(any(b==p[0] for b,i in adj[p[-1]]) and p[1]<p[-1])
            return sum(walk(p+[b]) for b,i in adj[p[-1]] if b>p[0] and b not in p)
        counts[k]=sum(walk([a]) for a in range(80))
    assert counts=={4:0,6:0}
    return counts
def cover(E,M):
    edges=[e for i,e in enumerate(E) if i not in M];p=Path(__file__).parent
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'token';subprocess.run(['g++','-O3','-std=c++17',str(p/'toe_20261215_token_moments.cpp'),'-o',str(exe)],check=True)
        inp='80 157\n'+'\n'.join(f'{a} {b}' for a,b in edges)+'\n'
        ans=json.loads(subprocess.check_output([str(exe)],input=inp,text=True))
    return ans
def spin():
    # Unitary spin connection on arms. Backtracking paths cancel; a->b
    # and b->a induce inverse transport. Result on unordered fibre is
    # (T^{-1} tensor T) SWAP, conjugate to SWAP, never scalar -I.
    S=np.eye(4).reshape(2,2,2,2).transpose(1,0,2,3).reshape(4,4)
    rng=np.random.default_rng(302);err=0
    for _ in range(64):
        q=rng.normal(size=4);q/=np.linalg.norm(q);a,b,c,d=q
        T=np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])
        U=np.kron(T.conj().T,T)@S
        Q=np.kron(T.conj().T,np.eye(2))
        err=max(err,float(np.max(abs(U-Q@S@Q.conj().T))))
        assert np.max(abs(U@U-np.eye(4)))<1e-12
        assert np.allclose(np.linalg.eigvalsh(U),[-1,1,1,1])
    # Cannot label all three spin pairs with singlet exchange eigenvalue -1.
    swaps=[]
    for a,b in it.combinations(range(3),2):
        perm=list(range(3));perm[a],perm[b]=perm[b],perm[a]
        swaps.append(np.eye(8).reshape((2,)*6).transpose(perm+[3,4,5]).reshape(8,8))
    P=sum((np.eye(8)-v)/2 for v in swaps)
    vals=np.linalg.eigvalsh(P);assert np.allclose(vals,[0]*4+[1.5]*4)
    return {'tested_SU2_transports':64,'conjugacy_residual':err,'spin_exchange_spectrum':[-1,1,1,1],'sum_three_singlet_projections_spectrum':vals.tolist(),'common_all_singlet_space_dimension':0}
def fock(E,M,adj):
    # Actual octagon. Reference B-sublattice filled; excitations on A
    # particles, B holes. Gauss law: E_prev-E_i = n_i-bg_i mod 3.
    def dfs(p):
        if len(p)==8:return p if any(b==p[0] for b,i in adj[p[-1]]) else None
        for b,i in adj[p[-1]]:
            if b not in p:
                r=dfs(p+[b])
                if r:return r
    cyc=dfs([0]);assert len(cyc)==8
    N=3;bg=sum(1<<i for i,v in enumerate(cyc) if v>=40);assert bg.bit_count()==4
    states=[]
    for n in range(256):
        if n.bit_count()!=4:continue
        for f in range(N):
            es=[];z=f
            for i in range(8):z=(z-((n>>i&1)-(bg>>i&1)))%N;es.append(z)
            assert z==f;states.append((n,tuple(es)))
    ids={st:i for i,st in enumerate(states)};D=len(states);assert D==210
    def hop(u,v,edges):
        R=np.zeros((D,D),dtype=int)
        for i,(n,es) in enumerate(states):
            if not(n>>u&1) or n>>v&1:continue
            sign=(-1)**sum(n>>j&1 for j in range(min(u,v)+1,max(u,v)))
            es=list(es)
            for j,k in edges:es[j]=(es[j]+k)%N
            R[ids[(n^(1<<u)^(1<<v),tuple(es))],i]=sign
        return R
    # Two distinct paths from 1 to 0, holonomy difference exactly loop shift.
    A=hop(1,0,[(0,-1)]);B=hop(1,0,[(j,1) for j in range(1,8)])
    W=np.zeros((D,D),dtype=int)
    for i,(n,es) in enumerate(states):W[ids[(n,tuple((v+1)%N for v in es))],i]=1
    assert np.array_equal(B,W@A) and np.array_equal(W@W@W,np.eye(D,dtype=int))
    # Pair creation on two disjoint A/B edges, their oriented charge
    # strings commute; local pair is a hard-core ladder, not fermion.
    C=hop(3,2,[(2,-1)])
    assert not np.any(A@A) and not np.any(C@C)
    assert np.array_equal(A@C,C@A)
    # One-particle operator with no source changes total charge and
    # cannot preserve physical Gauss in a closed graph.
    Z=A@A.T-A.T@A
    assert np.array_equal(Z,np.diag([((n>>0)&1)-((n>>1)&1) for n,e in states]))
    # Action of pair creation on reference, and independent double pair.
    src=ids[(bg,(0,)*8)];v=np.eye(D,dtype=int)[:,src]
    assert np.count_nonzero(A@v)==np.count_nonzero(C@v)==np.count_nonzero(A@C@v)==1
    # Singular values and rank exact count for gauge-dressed bilinear.
    return {'native_octagon':cyc,'physical_dimension':D,'reference_occupation':bg,'pair_creation_rank':int(np.count_nonzero(A)),'pair_nilpotent':True,'disjoint_pairs_commute':True,'path_difference_exact_Wilson_loop':True,'closed_Gauss_one_charge_creation_forbidden':True,'scope':'staggered particle-hole pair operators in fixed neutral total occupation; no relativistic pair-production rates'}
if __name__=='__main__':
    E,M,adj,L=graph();print(json.dumps({'short_spatial_cycle_counts':short_cycle_check(adj),'all_filling_sixth_moment_difference':'24*302*binomial(76,n-2) for 2<=n<=78; proof in report','many_particle_cover':cover(E,M),'spin_transport':spin(),'gauge_dressed_pair':fock(E,M,adj)},indent=2))
