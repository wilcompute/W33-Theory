"""Exact repair of the previous 135-state reflected ideal angular Pachner complex.
No previous file dependency. Character traces are exact fractions; only the
convergent Feshbach evaluation uses high-precision arithmetic."""
from itertools import combinations,permutations
from collections import Counter
from fractions import Fraction as F
import math,json
import mpmath as mp
from sympy.combinatorics import Permutation,PermutationGroup
C=combinations
P=[(p,(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))) for p in permutations(range(4))]
I=tuple(tuple(int(i==j) for i in range(4)) for j in range(4))
births=[[0,0],[0,2],[2,0],[0,3],[2,3],[3,2],[0,1],[6,0]]
def refl(f,i):
    v=tuple(sum(x[k] for x in f)-2*f[i][k] for k in range(4))
    return tuple(v if j==i else x for j,x in enumerate(f))
def det(V):return sum(s*math.prod(V[i][p[i]] for i in range(4)) for p,s in P)
def mul(x,y):return tuple(x[y[i]] for i in range(len(x)))
def inv(w):return tuple(-x for x in w[::-1])
def red(w):
    a=[]
    for x in w:
        if a and a[-1]==-x:a.pop()
        else:a.append(x)
    return tuple(a)
def cyc(w):
    w=red(w)
    while len(w)>=2 and w[0]==-w[-1]:w=w[1:-1]
    if not w:return ()
    return min(q[i:]+q[:i] for q in (w,inv(w)) for i in range(len(q)))
def canon(L):return sorted(set(cyc(w) for w in L)-{()})
def boundary(T,D):
    b=Counter()
    for t in T:
        for i in range(4):b[t[:i]+t[i+1:]]+=(1 if D[t]>0 else -1)*(-1)**i
    return {k:v for k,v in b.items() if v}
def volume(T,D,V):return sum(F(abs(D[t]),math.prod(sum(V[i]) for i in t)) for t in T)
def geometry():
    fs=[I]
    for a,i in births:fs.append(refl(fs[a],i))
    V=sorted(set.union(*[set(f) for f in fs]));n=len(V);ix={v:i for i,v in enumerate(V)}
    assert n==11
    U=frozenset(tuple(sorted(ix[v] for v in f)) for f in fs)
    D={T:det([V[i] for i in T]) for T in C(range(n),4)}
    circuits=[]
    for c in C(range(n),5):
        ts=[c[:i]+c[i+1:] for i in range(5)];co=[(-1)**i*D[t] for i,t in enumerate(ts)]
        if 0 in co:continue
        A=frozenset(t for t,r in zip(ts,co) if r>0);B=frozenset(t for t,r in zip(ts,co) if r<0)
        if sorted([len(A),len(B)])==[2,3]:
            assert boundary(A,D)==boundary(B,D) and volume(A,D,V)==volume(B,D,V)
            circuits.append((c,A,B))
    states=[U];idx={U:0};edges=[]
    for i,T in enumerate(states):
        for c,A,B in circuits:
            if A<=T and not T&B:N=(T-A)|B
            elif B<=T and not T&A:N=(T-B)|A
            else:continue
            if N not in idx:idx[N]=len(states);states.append(N)
            k=idx[N]
            if k>i:edges.append((i,k,c))
    assert len(states)==135 and len(edges)==255
    for T in states:assert boundary(T,D)==boundary(U,D) and volume(T,D,V)==volume(U,D,V)
    nei=[{} for _ in states]
    for i,j,c in edges:nei[i][j]=c;nei[j][i]=c
    def turn(a,b):
        c=nei[a][b];A=states[a]-states[b];B=states[b]-states[a]
        if len(A)==2:direction=1;T=A
        else:assert len(B)==2;direction=-1;T=B
        face=sorted(set.intersection(*(set(t) for t in T)));ap=min(set(c)-set(face))
        f=face if det([V[v] for v in face+[ap]])*direction>0 else face[::-1]
        p=list(range(n))
        for x,y in zip(f,f[1:]+f[:1]):p[x]=y
        return tuple(p)
    one=tuple(range(n))
    def hol(path):
        p=one
        for a,b in zip(path,path[1:]):p=mul(turn(a,b),p)
        return p
    for i,j,c in edges:assert mul(turn(i,j),turn(j,i))==one
    squares=[]
    for i in range(len(states)):
        for j,k in C(sorted(v for v in nei[i] if v>i),2):
            for l in sorted(set(nei[j])&set(nei[k])):
                if l>i:squares.append([i,j,l,k,i])
    assert len(squares)==150
    tree={0:[0]};te=set();todo=[0]
    for u in todo:
        for v in sorted(nei[u]):
            if v in tree:continue
            te.add(tuple(sorted((u,v))));tree[v]=tree[u]+[v];todo.append(v)
    ps=[Permutation(list(hol(tree[p[0]]+p[1:]+tree[p[0]][-2::-1]))) for p in squares]
    group=PermutationGroup(ps);assert all(p.is_even for p in ps) and group.order()==math.factorial(n)//2
    nt=[(i,j) for i,j,c in edges if (i,j) not in te];ids={e:j+1 for j,e in enumerate(nt)}
    def word(path):
        return tuple((1 if a<b else -1)*ids[tuple(sorted((a,b)))] for a,b in zip(path,path[1:]) if tuple(sorted((a,b))) in ids)
    orig=[word(path) for path in squares];R=canon(orig);live=set(ids.values());maps={i:(i,) for i in live};steps=[]
    while True:
        candidates=[]
        for i,r in enumerate(R):
            count=Counter(map(abs,r))
            for j,x in enumerate(r):
                if count[abs(x)]==1:candidates.append((len(r),i,j,abs(x)))
        if not candidates:break
        _,i,j,k=min(candidates);r=R[i];a=r[j+1:]+r[:j];w=inv(a) if r[j]>0 else a
        def sub(q):return red(y for x in q for y in (w if x==k else inv(w) if x==-k else (x,)))
        maps={i:sub(q) for i,q in maps.items()};R=canon(sub(q) for a,q in enumerate(R) if a!=i);live.remove(k);steps.append((k,w))
    assert len(live)==2 and not R and len(steps)==119
    gens=sorted(live)
    assert all(red(y for x in r for y in (maps[x] if x>0 else inv(maps[-x])))==() for r in orig)
    assert all(maps[g]==(g,) for g in gens)
    # Exact H27 finite Heisenberg representation on a logical qutrit.
    # (a,b,c) = omega^c X^a Z^b, ZX=omega XZ.
    def hm(g,h):
        a,b,c=g;x,y,z=h
        return ((a+x)%3,(b+y)%3,(c+z+b*x)%3)
    def hi(g):
        a,b,c=g;return ((-a)%3,(-b)%3,(-c+a*b)%3)
    one=(0,0,0);X=(1,0,0);Z=(0,1,0)
    def evalw(w):
        g=one
        for x in w:
            t=X if abs(x)==gens[0] else Z
            g=hm(t if x>0 else hi(t),g)
        return g
    labs={e:(evalw(maps[ids[e]]) if e in ids else one) for e in [(i,j) for i,j,c in edges]}
    def hop(u,v,g):
        t=labs[tuple(sorted((u,v)))]
        return hm(t if u<v else hi(t),g)
    def hol(path):
        g=one
        for u,v in zip(path,path[1:]):g=hop(u,v,g)
        return g
    assert all(hol(p)==one for p in squares)
    todo=[(0,one)];depth={todo[0]:0};root={}
    for q in todo:
        u,g=q
        if u==0:root[g]=depth[q]
        for v in nei[u]:
            r=(v,hop(u,v,g))
            if r not in depth:depth[r]=depth[q]+1;todo.append(r)
    assert len(depth)==135*27 and len(root)==27
    count={(0,one):1};first={}
    for k in range(1,1+max(root.values())+20):
        new=Counter();ends=Counter()
        for (u,g),m in count.items():
            for v in nei[u]:
                z=hop(u,v,g)
                if v==0:ends[z]+=m
                else:new[v,z]+=m
        count=new
        for z,m in ends.items():
            if z not in first:first[z]=[k,m]
    out=dict(geometry_states=len(states),edges=len(edges),squares=len(squares),all_square_holonomies_identity=True,free_generators=gens,lifted_states=len(depth),holonomy_order=len(root),shortest_root_lengths={str(q):k for q,k in sorted(root.items())},first_return={str(q):k for q,k in sorted(first.items())},group_commutator=hm(hm(hm(X,Z),hi(X)),hi(Z)),nonidentity_links=sum(t!=one for t in labs.values()))
    print(json.dumps(out,indent=2))
    with open('holonomy.json','w') as f:json.dump(out,f,indent=2)
if __name__=='__main__':geometry()
