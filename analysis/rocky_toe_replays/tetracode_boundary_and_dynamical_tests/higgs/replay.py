from itertools import permutations
from collections import Counter
P=list(permutations(range(4)))
def act(p,a):
    return sum(((a>>j)&1)<<p[j] for j in range(4))
def canon(a):
    return a ^ 15 if a>=8 else a
G=[(a,p) for p in P for a in range(8)]
idx={g:i for i,g in enumerate(G)}
def mul(g,h):
    a,p=g
    b,q=h
    return canon(a^act(p,b)),tuple(p[j] for j in q)
M=[[idx[mul(g,h)] for h in G] for g in G]
I=[row.index(0) for row in M]
def fixed(g):
    a,p=G[g]
    return {x for x in range(8) if canon(a^act(p,x))==x}
F=list(map(fixed,range(len(G))))
def torus(H):
    seen=set()
    reps=[]
    for a in H:
        for b in H:
            if M[a][b]!=M[b][a] or (a,b) in seen:
                continue
            seen.update((M[M[t][a]][I[t]],M[M[t][b]][I[t]]) for t in H)
            reps.append((a,b))
    return reps
T=torus(range(192)); K=torus(range(0,192,8))
assert (len(T),len(K))==(146,21)
classes=Counter(0 if F[a]&F[b] else 1 if F[a]|F[b] else 2 for a,b in T)
assert classes=={0:21,1:55,2:70}
print("Torus classes, bins 0,L,2L:",len(T),len(K),sorted(classes.items()))
patterns=Counter()
for a,b in T:
    n0=len(F[a]&F[b])
    n1=len(F[a])+len(F[b])-2*n0
    patterns[n0,n1,8-n0-n1]+=1
assert len(patterns)==12
print("patterns, counts:",sorted(patterns.items()))
def lowest(n,h,J):
    k0=next(k for k,c in enumerate(n) if c)
    a,b=J*k0,h+J*k0
    for _ in range(80):
        e=(a+b)/2
        if not a<e<b:
            break
        if sum(h*c/(8*(h+J*k-e)) for k,c in enumerate(n) if c)>1:
            b=e
        else:
            a=e
    return (a+b)/2
for J in (.125,1.,8.):
    energies=sorted((k,round(lowest(k,1.,J),9)) for k in patterns)
    for k,e in energies:
        assert min(i for i,v in enumerate(k) if v)*J-1e-9<=e
    print("h=1, J=",J,energies)
