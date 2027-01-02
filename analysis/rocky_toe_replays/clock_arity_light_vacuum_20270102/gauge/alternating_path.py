"""Native 12/16 alternating detuning: exact charge-one odd path coefficient on spin-half."""
from pathlib import Path
from fractions import Fraction as F
import itertools as it,json
from collections import defaultdict

def run(N):
    # baseline central charge at left, each intermediate site negative branch filled
    sites=[[0]]+[[2*i-1,2*i]for i in range(1,N)]+[[2*N-1]]
    empty=[s[0]for s in sites[1:-1]];filled=[s[1]for s in sites[1:-1]]
    ref=1+sum(1<<x for x in filled);end=(1<<(2*N-1))+sum(1<<x for x in filled)
    cuts=[sum(1<<j for v in sites[:i+1]for j in v)for i in range(N)]
    counts=[(ref&m).bit_count()for m in cuts]
    dp=[16 if i%2==1 else 12 for i in range(1,N)];dm=[28-x for x in dp]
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
                out[ss]-=sig
        return out
    A={ref:F(1)};off=[]
    for order in range(1,N+1):
        B=defaultdict(F)
        for s,w in A.items():
            for u,k in hop(s).items():B[u]+=w*k
        off.append(B[end])
        A={s:-w/gap(s)for s,w in B.items()if w and gap(s)>0}
    expected=-F(2,(12*16)**((N-1)//2))
    assert all(x==0 for x in off[:-1])and off[-1]==expected
    return dict(N=N,physical_states=len(states),gaps_plus=dp,gaps_minus=dm,offdiagonal_coefficients=[str(x)for x in off],leading_expected=str(expected))
if __name__=='__main__':
    r=dict(scope='Exact finite spin-half alternating mediator wire. Endpoints by themselves unbalanced; use coordination-completed degree-six local neighborhoods for the diagonal certificate.',cases=[run(N)for N in (3,5,7,9)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
    print('PASS odd alternating native-gap paths',[(r['N'],r['physical_states'],r['leading_expected'])for r in r['cases']])
