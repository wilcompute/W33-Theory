"""Fixed-link-sector Heawood flux/geometry conversion (Python + NumPy)."""
from collections import Counter
import json
import numpy as np

EDGES = [(m, 7 + (m + d) % 7) for m in range(7) for d in [0,6,4]]
DARTS = [p for a,b in EDGES for p in [(a,b),(b,a)]]
STARS = [[i for i,(u,v) in enumerate(DARTS) if u == a] for a in range(14)]
SINGLE = np.eye(21,dtype=int)

def move(mask):
    ans = []
    for i,(_,v) in enumerate(DARTS):
        star = STARS[v]
        ans.append(star[(star.index(i^1) + (1 if (mask>>v)&1 else -1)) % 3])
    return ans

def cycles(p):
    unused = set(range(len(p)))
    ans = []
    while unused:
        i = min(unused)
        c = []
        while i in unused:
            c.append(i)
            unused.remove(i)
            i = p[i]
        ans.append(tuple(c))
    return ans

def profile(cs, a):
    return sorted((len(c),sum((-1)**(i%2)*a[i//2] for i in c)%3) for c in cs)

def precision(p,a,eps):
    U = np.zeros((42,42),dtype=complex)
    U[p,np.arange(42)] = np.exp((2j*np.pi/3)*a[np.arange(42)//2]*(-1)**np.arange(42))
    w,V = np.linalg.eigh(np.eye(42)-eps*(U+U.conj().T))
    return (V * np.sqrt(w)) @ V.conj().T, np.sqrt(w)

def overlap(P,Q):
    return np.exp(42*np.log(2)+0.5*(np.linalg.slogdet(P)[1]+np.linalg.slogdet(Q)[1])-np.linalg.slogdet(P+Q)[1])

def var(l,w,eps):
    return np.mean((1-2*eps*np.cos((2*np.pi/l)*(np.arange(l)+w/3)))**(-.5))/2

def main():
    counts=Counter()
    pairs=[]
    for r in range(1<<14):
        src=cycles(move(r))
        if sorted(map(len,src)) != [6]*7:
            continue
        counts['flat masks']+=1
        for v in range(14):
            s=r^(1<<v)
            dst=cycles(move(s))
            assert sorted(map(len,dst)) == [6]*4+[18]
            counts['flat up-flips']+=1
            removed=set(src)-set(dst)
            added=set(dst)-set(src)
            assert len(removed)==3 and len(added)==1
            assert sorted(i for c in removed for i in c) == sorted(next(iter(added)))
            for e,a in enumerate(SINGLE):
                counts['tested unoriented single-link shifts']+=1
                assert profile(src,a) == [(6,0)]*5+[(6,1),(6,2)]
                can_convert=profile(dst,a) == [(6,0)]*4+[(18,0)]
                incident=sum((2*e in c or 2*e+1 in c) for c in removed)
                assert can_convert == (incident==2)
                assert can_convert == (v in EDGES[e])
                if can_convert:
                    pairs.append((r,s,v,e))
    counts['resonant face-flat conversions'] = len(pairs)
    assert counts['flat masks']==16 and counts['flat up-flips']==224
    r,s,v,e=pairs[0]
    a=SINGLE[e]
    results=[]
    for eps in (.1,.3,.45,.49):
        P,p=precision(move(r),a,eps)
        Q,q=precision(move(s),a,eps)
        assert np.max(np.abs(p-q))<2e-14
        S=overlap(P,Q)
        assert 0<S<1
        delta=32*(var(6,0,eps)-var(6,1,eps))**2
        bad=next(b for b in range(21) if (r,s,v,b) not in pairs)
        _,qbad=precision(move(s),SINGLE[bad],eps)
        assert np.max(np.abs(p-qbad))>1e-8
        results.append(dict(epsilon=eps, Franck_Condon_overlap=S, quartic_detuning_slope=delta,
                        off_channel_energy_gap=abs(sum(qbad)-sum(p))))
    print(json.dumps(dict(census=counts,witness=dict(flat_mask=r,nonflat_mask=s,vertex=v,edge=e,
            endpoints=EDGES[e]),witness_results=results),indent=2))

if __name__=='__main__':
    main()
