"""Enumerate all port assignments up to within-parity permutations."""
from itertools import combinations,product
from collections import Counter
import numpy as np,json
from intrinsic_schedule import step,cycles

def ports():
    V=np.array([t for t in product((-1,1),repeat=3) if np.prod(t)==1])
    W=np.array([(v-w)//2 for v in V for w in V if not np.array_equal(v,w)])
    return W

def main():
    W=ports()
    C=Counter()
    for orbit in cycles():
        n=np.bincount([step(tuple(map(int,x)))[0][0] for x in orbit],minlength=12)
        assert np.all(n==6+(n[0]-6)*(-1)**np.arange(12))
        C[int(n[0]-6)]+=1
    types=Counter()
    worst={}
    for ids in combinations(range(12),6):
        H=W[list(ids)]
        drift=H.sum(0)
        dev=H.T@H-4*np.eye(3,dtype=int)
        kind=(int(drift@drift),int((dev**2).sum()))
        types[kind]+=1
        if not drift.any():
            for amp in C:
                M=(48*np.eye(3)+2*amp*dev)/72
                vals=np.linalg.eigvalsh(M)
                worst.setdefault(amp,[]).append(float(vals[-1]/vals[0]))
    assert len(types)>1 and (0,0) not in types
    # Unbiased one-site port marginal after averaging one-step cyclic offsets.
    assert np.allclose(W.T@W/12,np.eye(3)*2/3)
    print(json.dumps(dict(amplitudes=dict(C),classes={str(k):v for k,v in sorted(types.items())},
        drift_free=sum(v for (r,d),v in types.items() if r==0),
        isotropic=sum(v for (r,d),v in types.items() if d==0),
        eigenvalue_ratios={k:[min(v),max(v)] for k,v in worst.items()})))
if __name__=='__main__':main()
