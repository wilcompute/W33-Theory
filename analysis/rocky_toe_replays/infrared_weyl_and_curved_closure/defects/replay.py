from itertools import permutations,product
from collections import Counter

P=list(permutations(range(4))); one=P[0]
def pp(p,q): return tuple(p[i] for i in q)
def act(p,a): return sum(((a>>j)&1)<<p[j] for j in range(4))
def canon(a): return min(a,a^15)
A=range(8); T={tuple(z%3 for z in (j,k,k+j,k+2*j)) for j,k in product(range(3),repeat=2)}
def image(p,a):
    return {tuple((-1 if (a>>i)&1 else 1)*v[p.index(i)]%3 for i in range(4)) for v in T}
c={}
for p in P:
    hit=[a for a in A if image(p,a)==T]
    assert len(hit)==1
    c[p]=hit[0]
assert all(c[pp(p,q)]==c[p]^canon(act(p,c[q])) for p,q in product(P,repeat=2))
assert sorted(Counter(c.values()).values())==[3]*8
H=[p for p in P if c[p]==0]
assert len(H)==3
r=next(p for p in H if p!=one)
ranks={one:0,r:1,pp(r,r):2}
assert set(ranks)==set(H)
def inv(p): return tuple(p.index(i) for i in range(4))
t={a:next(p for p in P if c[p]==a) for a in A}
def affine(p,a):return canon(act(p,a))^c[p]
def exp(a,p):return ranks[pp(pp(inv(t[a]),p),t[a])]
def orbits(L):
    todo=set(A); o=[]
    while todo:
        a=min(todo); s={affine(p,a) for p in L}
        todo-=s; o.append(s)
    return o
for a,need in ((0,[8]),(3,[8]),(1,[2,6])):
    L=[p for p in P if canon(act(p,a))==a]
    O=orbits(L)
    assert sorted(map(len,O))==need
    for p in L:
        for y in A:
            if affine(p,y)!=y:continue
            e,f=exp(y,p),exp(y^a,p)
            if a==0: assert e==f
            if a==3: assert e==f==0
            if a==1 and p!=one: assert e!=0 and (e+f)%3==0
    print('self grade, stabilizer size, middle orbit sizes',a,len(L),need)
for j,k in product(range(3),repeat=2):
    s4=(1,1,0,1,1) if j==k else (0,0,1,1,1)
    d8=(1,1,1,1,2)
    s3=(2,2,2) if (j+k)%3==0 else (1,1,3)
    assert sum(m*d for m,d in zip(s4,(1,1,2,3,3)))==8
    assert sum(m*d for m,d in zip(d8,(1,1,1,1,2)))==8
    assert sum(m*d for m,d in zip(s3,(1,1,2)))==8
    print('X_j x X_k*',j,k,'S4',s4,'D8',d8,'S3',s3)
G=list(product(A,P))
def conj(p,g):
    a,q=g
    return canon(act(p,a)),pp(pp(p,q),inv(p))
todo=set(G); hist=Counter()
while todo:
    g=next(iter(todo)); o={conj(p,g) for p in H}; todo-=o; hist[len(o)]+=1
assert hist=={1:6,3:62}
assert 18*8**2+62*24**2==192**2
print('ordinary D(G) partial-condensate bimodules: 18 dimension 8, 62 dimension 24')
