"""Decode signed monomial actions on the entire Monster coordinate frame."""
from mmgroup import MM,MMV,AutPL
import numpy as np,json
from collections import Counter
V=MMV(3)
n=196884
idx=np.arange(n)
def action(g):
    def apply(a):return (V('V',a.astype(np.uint8))*g).as_bytes().astype(int)
    s=apply(np.ones(n))
    assert np.all(s!=0)
    p=sum((apply(idx//3**i%3)*s%3)*3**i for i in range(12))
    assert np.array_equal(np.sort(p),idx)
    x=np.random.default_rng(71).integers(3,size=n)
    assert np.array_equal(apply(x),s*x[p]%3)
    return p,s
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gens=[action(MM(AutPL(c,g))) for g,c in t['generators']]
fixed=np.ones(n,bool)
for k in json.load(open('residual.json'))['K']:
    p,s=action(MM(AutPL(k,0)))
    assert np.array_equal(p,idx)
    fixed&=s==1
assert fixed.sum()==24852
def analyze(lo,hi):
    todo=set(idx[lo:hi][fixed[lo:hi]])
    out=Counter();seeds=[]
    while todo:
        a=min(todo);q=[a];sign={a:1};ok=True
        for x in q:
            for p,s in gens:
                y=p[x];u=sign[x]*s[x]%3
                if y not in sign:q.append(y);sign[y]=u
                elif sign[y]!=u:ok=False
        assert sign.keys()<=todo
        todo.difference_update(q)
        out[len(q),ok]+=1
        if len(q)==192:
            assert ok
            seeds.append(int(a))
    return dict(hist={str(k):v for k,v in out.items()},invariants=sum(v for (_,ok),v in out.items() if ok),free=len(seeds),seeds=seeds)
r={name:analyze(a,b) for name,a,b in [('A',0,300),('BCTX',300,98580),('YZ',98580,n)]}
print(r,flush=True)
assert sum(x['invariants'] for x in r.values())==192
json.dump(r,open('frame_orbits.json','w'),indent=2)
