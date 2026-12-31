"""Exact electric error test on the six ordered ports of a gauged tree."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'exchange_capacity_20261231'))
from singlet import A,B,outer,combinations,permutations,product,np,json
from functools import lru_cache
P=outer()
@lru_cache(None)
def report(groups):
    # Twirl the two logical traceless real matrices and cross term over
    # independent within-cell permutations of the color and weak factors.
    pp=[np.arange(6)]
    for group in groups:
        for k in range(1,len(group)):
            a=group[k]
            pp=[f[u] for f in pp for u in [np.arange(6)]+[P[b,a].argmax(1) for b in group[:k]]]
    v=A.ravel();w=B.ravel()
    dif=np.stack([np.outer(v,v)-3*np.outer(w,w),np.outer(v,w)])
    z=dif.reshape(2,6,6,6,6)
    z=sum(z[:,p,:][:,:,:,p,:] for p in pp)
    z=sum(z[:,:,p,:,:][:,:,:,:,p] for p in pp)
    return int(np.max(abs(z)))
def check(*sets):
    groups={}
    for i in range(6):
        groups.setdefault(tuple(i in s for s in sets),[]).append(i)
    return report(tuple(sorted(tuple(v) for v in groups.values())))
def run():
    one=[(i,) for i in range(6)]
    pairs=list(combinations(range(6),2))
    triples=[t for t in combinations(range(6),3) if 0 in t]
    assert all(check(e,f)==0 for e,f in combinations(one,2))
    assert all(check(e)==0 for e in pairs)
    ok3=[t for t in triples if not check(t)]
    safe=[t for t in ok3 if all(not check(t,s) for s in one)]
    assert safe==ok3==[(0,1,2)]
    oks=[p for p in pairs if all(not check(p,s) for s in one)]
    ok2=[(a,b) for a,b in combinations(pairs,2) if not set(a)&set(b) and not check(a,b)]
    assert not oks and not ok2
    return dict(safe=safe,known_triples=ok3,compatible_with_all_leaves=oks,compatible_pair_cuts=ok2,
                other_triples_rejected=len(triples)-len(ok3))
if __name__=='__main__':print(json.dumps(run(),indent=2))
