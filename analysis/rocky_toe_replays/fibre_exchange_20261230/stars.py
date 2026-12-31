"""Integer verification of all local rank tests at the 600-cell auxiliary witness."""
from fibre import np,json,Path
from math import isqrt
from itertools import product,permutations
def verify():
    if not __debug__:raise ValueError('enable assertions')
    S=10**12;Q=10**6
    g=(S+isqrt(5*S*S))//4
    v=[[int(a==b)*s*S for a in range(4)] for b in range(4) for s in (1,-1)]
    v.extend([[s*(S//2) for s in p] for p in product((1,-1),repeat=4)])
    for p in permutations(range(4)):
        if sum(p[a]>p[b] for a in range(4) for b in range(a+1,4))%2:continue
        for a,b,c in product((1,-1),repeat=3):
            z=[a*g,b*(S//2),c*(g-S//2),0]
            v.append([z[t] for t in p])
    edges=[(a,b) for a in range(120) for b in range(a+1,120)
           if sum(x*z for x,z in zip(v[a],v[b]))>8*S*S//10]
    stars=[{a} for a in range(120)]
    for a,b in edges:stars[a].add(b);stars[b].add(a)
    Y=json.loads((Path(__file__).resolve().parent.parent/'flat_lifts_20261230/witness.json').read_text())['Y']
    rows=[v[a]+Y[a] for a in range(120)]
    out=[]
    for group in (stars,[stars[a]&stars[b] for a,b in edges]):
        mx=0;me=0
        for labels in group:
            M=np.array([rows[a] for a in sorted(labels)],dtype=object)
            if len(labels)==7:M=M.T
            assert M.shape in ((13,8),(8,7))
            R=np.rint(Q*np.linalg.pinv(M.astype(float)/S)).astype(np.int64).tolist()
            err=np.array(R,dtype=object)@M-S*Q*np.eye(M.shape[1],dtype=object)
            rr=sum(x*x for r in R for x in r)
            ee=sum(x*x for x in err.flat)
            mx=max(mx,rr);me=max(me,ee)
        assert mx<(5000*Q)**2 and me*10000<(S*Q)**2
        out.append(dict(cases=len(group),max_inverse_sq=int(mx),max_error_sq=int(me)))
    return out
if __name__=='__main__': print(json.dumps(verify(),indent=2))
