"""Even charge path rescue by one opposite internal branch terminal amplitude (spin-half gauge)."""
from pathlib import Path
from fractions import Fraction as F
import itertools as it,json
from collections import defaultdict

def run(N,twist):
    # baseline central charge at left, each intermediate site negative branch filled
    sites=[[0]]+[[2*i-1,2*i]for i in range(1,N)]+[[2*N-1]]
    empty=[s[0]for s in sites[1:-1]];filled=[s[1]for s in sites[1:-1]]
    ref=1+sum(1<<x for x in filled);end=(1<<(2*N-1))+sum(1<<x for x in filled)
    cuts=[sum(1<<j for v in sites[:i+1]for j in v)for i in range(N)]
    counts=[(ref&m).bit_count()for m in cuts]
    dp=[14]*(N-1);dm=dp.copy()
    def E(s):return tuple(1+(s&m).bit_count()-k for m,k in zip(cuts,counts)) # n_e=E_e+.5∈{0,1}
    def gap(s):return sum(w*(s>>i&1)for i,w in zip(empty,dp))+sum(w*(1-(s>>i&1))for i,w in zip(filled,dm))
    states={sum(1<<i for i in r)for r in it.combinations(range(2*N),N)}
    states={s for s in states if all(x in (0,1)for x in E(s))}
    assert ref in states and end in states
    def hop(s):
        f=E(s);out=defaultdict(int)
        for k in range(N):
            left,right=sites[k:k+2]
            pairs=list(zip(left,right))if len(left)==len(right)else list(it.product(left,right))
            for u,v in pairs:
                a,b=(u,v)if f[k]==0 else(v,u)
                if not(s>>b&1)or s>>a&1:continue
                sig=(-1)**((s&((1<<b)-1)).bit_count());ss=s^(1<<b)
                sig*=(-1)**((ss&((1<<a)-1)).bit_count());ss^=1<<a
                assert ss in states
                if twist and k==N-1 and u==filled[-1]:sig=-sig
                out[ss]-=sig
        return out
    A={ref:F(1)};off=[]
    for order in range(1,N+1):
        B=defaultdict(F)
        for s,w in A.items():
            for u,k in hop(s).items():B[u]+=w*k
        off.append(B[end])
        A={s:-w/gap(s)for s,w in B.items()if w and gap(s)>0}
    expected=F(0) if not twist else F(2,14**(N-1))
    assert all(x==0 for x in off[:-1])and off[-1]==expected
    # Exact full finite Hamiltonian verifies modified reflection rather than presumed particle-hole.
    import numpy as np
    from scipy.sparse import coo_matrix,diags
    from scipy.sparse.linalg import eigsh
    states=sorted(states); idx={s:i for i,s in enumerate(states)}
    row=[];col=[];val=[]
    for x in states:
        for y,h in hop(x).items():row.append(idx[y]);col.append(idx[x]);val.append(h)
    V=coo_matrix((val,(row,col)),shape=(len(states),len(states))).tocsr()
    D=diags([gap(x)for x in states])
    assert not(V-V.T).nnz
    perm=[2*N-1]+[None]*(2*N-2)+[0]
    for i in range(1,N):
        for x,y in zip(sites[i],sites[N-i]):perm[x]=y
    rr=[];rv=[]
    for x in states:
        occ=[i for i in range(2*N)if x>>i&1];m=[perm[i]for i in occ]
        sig=(-1)**sum(a>b for j,a in enumerate(m)for b in m[j+1:])
        if twist:sig*=(-1)**sum(i in filled for i in occ)
        y=sum(1<<i for i in m)
        assert y in idx and E(y)==tuple(1-f for f in reversed(E(x)))
        rr.append(idx[y]);rv.append(sig)
    R=coo_matrix((rv,(rr,range(len(states)))),shape=V.shape).tocsr()
    assert not(R@V-V@R).nnz and not(R@D-D@R).nnz
    spectra=[]
    for t in (.3,.6,1.0):
        en=np.sort(eigsh(D+t*V,k=2,which='SA',v0=np.random.default_rng(803+N).normal(size=len(states)),tol=1e-13,return_eigenvectors=False))
        spectra.append(dict(t=t,levels=en.tolist(),half_split=float((en[1]-en[0])/2),scaled=float((en[1]-en[0])/2/t**N)))
    return dict(reflection_commutes=True,spectra=spectra,N=N,physical_states=len(states),gaps_plus=dp,gaps_minus=dm,offdiagonal_coefficients=[str(x)for x in off],leading_expected=str(expected),twist=twist)
if __name__=='__main__':
    r=dict(scope='Exact finite spin-half equal-gap even mediator wire with internal branch terminal sign. Local gap choice and phase supplied.',cases=[run(N,twist)for N in (2,4,6,8)for twist in (False,True)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print('PASS even internal-flux paths',[(r['N'],r['physical_states'],r['leading_expected'])for r in r['cases']])
