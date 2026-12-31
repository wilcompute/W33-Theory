"""Construct W33 directly and fold a two-pentad configuration."""
from itertools import combinations,product,permutations
from collections import Counter
import json
def norm(x):
    a=next(t for t in x if t)
    return tuple(a*t%3 for t in x)
def pair(x,y):
    return sum(x[j]*y[j+2]-y[j]*x[j+2] for j in range(2))%3
P=sorted({norm(v) for v in product(range(3),repeat=4) if any(v)})
L=sorted({tuple(sorted({P.index(norm(tuple((a*i+b*j)%3 for i,j in zip(x,y)))) for a,b in [(1,0),(0,1),(1,1),(1,2)]})) for x,y in combinations(P,2) if pair(x,y)==0})
assert len(P)==len(L)==40
lines=list(map(set,L))
def search():
    for A in combinations(range(40),5):
        S=set.union(*(lines[i] for i in A))
        if len(S)!=20:continue
        B=[i for i,l in enumerate(lines) if i not in A and l<=S]
        for C in combinations(B,5):
            if len(set.union(*(lines[i] for i in C)))==20:
                yield A,tuple(next(j for j in C if not lines[i]&lines[j]) for i in A)
A,B=next(search())
V=range(5)
edges=list(combinations(V,2))
x={(i,j):next(iter(lines[A[i]]&lines[B[j]])) for i,j in permutations(V,2)}
import numpy as np
def fold(a,b):
    v={(i,j):next(iter(lines[a[i]]&lines[b[j]])) for i,j in permutations(V,2)}
    shadow=[next(h for h,l in enumerate(lines) if {v[i,j],v[j,i]}<=l) for i,j in edges]
    assert len(set(shadow))==10
    for e,f in combinations(edges,2):
        count=sum(pair(P[v[i]],P[v[j]])==0 for i in (e,e[::-1]) for j in (f,f[::-1]))
        assert count==2*len(set(e)&set(f))
    return tuple(sorted(shadow))
def bracket(u,v):
    return sum(u[i]*v[i+3]+u[i+3]*v[i] for i in range(3))%2
def pentagram():
    base=list(combinations(range(4),2))
    labels={}
    for i,e in enumerate(base):
        j=i if i<3 else 8-i
        labels[e]=np.eye(6,dtype=int)[j]
    for i in range(4):
        labels[i,4]=sum(labels[e] for e in base if i in e)%2
    def check(labels):
        for e,f in combinations(edges,2):
            assert bracket(labels[e],labels[f])==int(not set(e)&set(f))
        signs=[]
        for i in V:
            u=np.zeros(6,int)
            exponent=0
            for e in edges:
                if i in e:
                    v=labels[e]
                    exponent+=v[:3]@v[3:]+2*(u[3:]@v[:3])
                    u^=v
            assert not u.any() and exponent%2==0
            signs.append(int((-1)**(exponent//2)))
        assert np.prod(signs)==-1
        return signs
    signs=check(labels)
    # E7 roots in sum-zero R8. A binary even subset modulo complements.
    reps=[sum(1<<i for i in I) for I in combinations(range(7),4)]
    def dot(a,b):return (a&b).bit_count()%2
    def choose(S):
        if len(S)==6:return S
        for r in reps:
            if all(dot(r,t)==(j==len(S)-3) for j,t in enumerate(S)):
                ans=choose(S+[r])
                if ans:return ans
    basis=choose([])
    def root(v):
        m=0
        for j in range(6):
            if v[j]:m^=basis[j]
        if m.bit_count()>4:m^=255
        I=[i for i in range(8) if m>>i&1]
        if len(I)==2:return np.eye(8)[I[0]]-np.eye(8)[I[1]]
        assert len(I)==4
        return np.array([.5 if i in I else -.5 for i in range(8)])
    R=np.stack([root(labels[e]) for e in edges])
    assert np.all(R.sum(axis=1)==0)
    assert np.array_equal(abs(R@R.T),[[2 if e==f else int(not set(e)&set(f)) for f in edges] for e in edges])
    return dict(signs=signs,edges=[''.join(map(str,e)) for e in edges],
                Pauli=[''.join('IXZY'[i+2*j] for i,j in zip(v[:3],v[3:])) for v in (labels[e] for e in edges)],
                doubled_E7_roots=(2*R).astype(int).tolist())
def test():
    sets=Counter(fold(a,b) for a,b in search())
    return dict(ordered_pairs=sum(sets.values()),shadow_sets=len(sets),multiplicity=dict(Counter(sets.values())),example=[A,B],**pentagram())
if __name__=='__main__':print(json.dumps(test()))
