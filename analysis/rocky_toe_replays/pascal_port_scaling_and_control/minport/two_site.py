from collections import Counter
from itertools import combinations
from orbit_activation import table,vectors
from paired_activation import null,pr,add,dot
V,O,A,B=table(); S=O[0]; orbit=set(S)
balls=[i for i,u in enumerate(V[3]) if (u&S[0]).bit_count()>=4 or (u&S[1]).bit_count()>=4]
ports=[i for i in balls if V[3][i] in orbit]
exterior=sorted(set(balls)-set(ports))
def columns(rows):
    out=[0]*len(V[3])
    for i,r in enumerate(rows):
        for j in vectors(r): out[j]|=1<<i
    return out
ca,cb=columns(A),columns(B)
def min_pair(X,Z):
    assert len(X)==len(Z)==7
    x,z=next((x,z) for x in X for z in Z if dot(x,z))
    def sector(K,g,d):
        if dot(g,d)==2: g=g[::-1]
        i=next(i for i,u in enumerate(K) if dot(u,d))
        basis=[]
        for j,u in enumerate(K):
            if j==i: continue
            k=dot(u,d)
            basis.append(add(*u,*(g[::-1] if k==1 else g)) if k else u)
        a=[g]
        for v in basis: a += [add(*u,*v) for u in a]+[add(*u,*v[::-1]) for u in a]
        assert len(a)==729 and all(dot(u,d)==1 for u in a)
        return list({u|v for u,v in a})
    a,b=sector(X,x,z),sector(Z,z,x)
    return min(j.bit_count() for j in a),min(j.bit_count() for j in b),min((u|v).bit_count() for u in a for v in b)
print('ports',ports)
print('exterior',len(exterior))
good=[]
enabled=[]
minimal=[]
for n in range(11):
    total=0
    for t in combinations(ports,n):
        ids=sorted(exterior+list(t)); z,x=null(ca,ids),null(cb,ids)
        p=pr(x,z)
        if p:
            assert p==1
            total+=1
            f=frozenset(t)
            if n==2:good.append((t,min_pair(x,z)))
            if not any(g<=f for g in minimal):minimal.append(f)
        elif n>=7: raise AssertionError("more than three erasures needed")
    enabled.append(total)
assert enabled==[0,0,9,62,165,236,208,120,45,10,1]
assert len(good)==9 and sum(q==(64,64,64) for _,q in good)==3
print('enabled counts by retained site count',enabled)
print('minimal', [tuple(sorted(g)) for g in minimal])
for t,m in good: print(t,m)
