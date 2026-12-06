from itertools import product

Q=range(3)
S=[tuple(int(p//3==j) for p in range(9)) for j in Q]
S.append(tuple(p%3 for p in range(9)))
L=tuple((p//3)*(p%3)%3 for p in range(9))
dot=lambda a,b:sum(x*y for x,y in zip(a,b))%3
assert dot(L,L)==1
assert all(dot(a,L)==0 and all(dot(a,b)==0 for b in S) for a in S)
C={}
for t in product(Q,repeat=5):
    v=tuple(sum(c*w[p] for c,w in zip(t,S+[L]))%3 for p in range(9))
    assert dot(v,L)==t[4] and v not in C
    C[v]=t[4]
assert len(C)==243
witness=min((v for v in C if C[v]),key=lambda x:sum(bool(t) for t in x))
assert sum(bool(t) for t in witness)==4
total=collisions=0
for erase in range(9):
    records={}
    for v,s in C.items():
        r=v[:erase]+v[erase+1:]
        variants=[r]
        for i,d in product(range(8),(1,2)):
            variants.append(r[:i]+((r[i]+d)%3,)+r[i+1:])
        for w in variants:
            total+=1
            if w in records:
                collisions+=1
                assert records[w]==s
            records[w]=s
    assert len(records)==3645
assert (total,collisions)==(37179,4374)
print("Quotient distance 4; witness:",witness)
print("Punctured single-word cases, same-coset collisions:",total,collisions)
print("Factorized joint cases:",9*len(C)**2*(1+8*8))
