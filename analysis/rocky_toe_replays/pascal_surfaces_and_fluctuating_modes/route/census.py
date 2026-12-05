import replay as r
from collections import Counter
from functools import cache
ch=r.chords
def project(v): return [v[i]%3 for i in ch]
def basis(rows):
    bas={}
    for row in rows:
        v=reduce(row,bas)
        if any(v):
            k=next(i for i,x in enumerate(v) if x)
            bas[k]=[(x*v[k])%3 for x in v]
    return bas
def reduce(v,bas):
    v=v[:]
    for i,row in bas.items():
        a=v[i]
        if a: v=[(x-a*y)%3 for x,y in zip(v,row)]
    return v
@cache
def state(a):
    f=r.faces(a)
    return f, basis([project(x) for x in f])
def local_walk(mask,root,pivot):
    v=root
    j=pivot
    while True:
        row=ordered[v]
        out=row[(row.index(j)+1-2*(mask>>v&1))%3]
        a,b=r.edges[out]
        s=1 if a==v else -1
        yield out,s
        v=b if s==1 else a
        if v==root: break
        j=out
ordered=[sorted((j for _,j,_ in row),key=lambda j:j%3) for row in r.links]
out=Counter()
for a in range(1<<14):
    fa,ba=state(a)
    for root in range(14):
        b=a^(1<<root)
        fb,bb=state(b)
        if len(fa)!=len(fb): continue
        g=(9-len(fa))//2
        if ba==bb: continue
        if not any(any(reduce(project(f),ba)) for f in fb):continue
        out[g,'nonidentical']+=1
        found=set()
        for _,j,_ in r.links[root]:
            walk=list(local_walk(a,root,j))
            if any(i==j for i,s in walk):continue
            ell=project([sum(s for ii,s in walk if ii==i) for i in range(21)])
            if not any(reduce(ell,ba)): continue
            for sign in (-1,1):
                if all(not any(reduce([(f[i]+sign*f[j]*t)%3 for i,t in zip(ch,ell)],ba)) for f in fb):
                    found.add(sign)
        if found:out[g,'either sign']+=1
        if 1 in found:out[g,'positive']+=1
expected={(2,"either sign"):2688,(2,"nonidentical"):2688,(2,"positive"):1344,(3,"either sign"):99456,(3,"nonidentical"):99456,(3,"positive"):49728}
assert out==expected
for (g,kind),number in sorted(out.items()): print(g,kind,number)

# The first nontrivial masks agreeing everywhere within two hops of root 7
# but requiring incompatible pivot/sign choices in this rotor model.
root=7
ball={root}
for _ in range(2):
    ball |= {w for u in ball for w,_,_ in r.links[u]}
assert all((5>>v&1)==(21>>v&1) for v in ball)
for a,expected_choice in [(5,{(11,1)}),(21,{(4,1)})]:
    fa,ba=state(a)
    fb,bb=state(a^(1<<root))
    assert len(fa)==len(fb)==3
    found=set()
    for _,j,_ in r.links[root]:
        walk=list(local_walk(a,root,j))
        if any(i==j for i,s in walk): continue
        ell=project([sum(s for ii,s in walk if ii==i) for i in range(21)])
        if not any(reduce(ell,ba)): continue
        for sign in (-1,1):
            if all(not any(reduce([(f[i]+sign*f[j]*t)%3 for i,t in zip(ch,ell)],ba)) for f in fb):
                found.add((j,sign))
    assert found==expected_choice
    print('radius-2 counterexample',root,a,sorted(found))
