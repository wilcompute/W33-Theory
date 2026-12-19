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
from collections import defaultdict
short=[]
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
        if len(q)==96:
            pos={x:i for i,x in enumerate(q)}
            short.append((int(a),np.array([[pos[p[x]] for x in q] for p,s in gens]),np.array([[s[x] for x in q] for p,s in gens])))
        if len(q)==192:
            assert ok
            seeds.append(int(a))
    return dict(hist={str(k):v for k,v in out.items()},invariants=sum(v for (_,ok),v in out.items() if ok),free=len(seeds),seeds=seeds)
r={name:analyze(a,b) for name,a,b in [('A',0,300),('BCTX',300,98580),('YZ',98580,n)]}
# Traverse the same quotient words on every signed orbit.
perms=[np.array(AutPL(c,g).perm) for g,c in t['generators']]
words=[(np.arange(24),-1,-1)];seen={tuple(words[0][0])}
for j,(p,_,_) in enumerate(words):
    for i,g in enumerate(perms):
        k=g[p]
        if tuple(k) not in seen:words.append((k,j,i));seen.add(tuple(k))
assert len(words)==192
classes=defaultdict(list)
for seed,pg,sg in short:
    idx=np.arange(96)
    elements=[(idx,np.ones(96,int))]
    for _,j,i in words[1:]:
        p,s=elements[j]
        elements.append((pg[i,p],sg[i,p]*s%3))
    assert all(len(p)==96 for p,s in elements)
    # Verify permutation word convention against every edge by signed action.
    loc={tuple(p):i for i,(p,_,_) in enumerate(words)}
    for (p,s),(w,_,_) in zip(elements,words):
        for i,g in enumerate(perms):
            a,b=elements[loc[tuple(g[w])]]
            assert np.array_equal(a,pg[i,p]) and np.array_equal(b,sg[i,p]*s%3)
    chi=tuple(int(np.sum((3-2*s)[p==idx])) for p,s in elements[1:])
    classes[chi].append(seed)
pairs=[]
for k,v in classes.items():
    if any(k) and k>tuple(-i for i in k):
        pairs.extend(list(zip(v,classes.get(tuple(-i for i in k),[]))))
print(len(classes),len(short),len(pairs))
json.dump(dict(counts=[len(x) for x in classes.values()],pairs=pairs),open('orbit_pairs.json','w'),indent=2)
