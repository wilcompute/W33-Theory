from itertools import product
from math import comb
Z=range(3); nz=list(product(Z,Z))[1:]
for s,y,m0,m1,n0,n1 in product(Z,repeat=6):
    a,b=(y+s)%3,(y+2*s)%3
    c,d=(a-n0)%3,(b-n1)%3
    u=(d-c)%3
    assert (u-s-n0+n1)%3==0
    assert (c+2*u-y-n0-n1)%3==0
    assert (m0*a+m1*b-y*(m0+m1)-s*(m0-m1))%3==0
assert sum((z+w)%3==(x-v)%3==0 for x,z,v,w in list(product(Z,repeat=4))[1:])==8
for k,truth in enumerate(((24,0,0),(168,0,24),(456,8,48)),1):
    out=[0,0,0]
    for labels in product(nz,repeat=k):
        detected=any(sum(e)%3 for e in zip(*labels))
        benign=k==3 and len(set(labels))==1
        out[0 if detected else 1 if benign else 2]+=comb(3,k)
    assert tuple(out)==truth
for label,i,shift in product(product(Z,repeat=4),range(12),(1,2)):
    v=list(label)*3; v[i]=(v[i]+shift)%3
    assert tuple(max(set(v[j::4]), key=v[j::4].count) for j in range(4))==label
n=0
for erased,bad,error in product(range(9),range(9),nz):
    if erased==bad: continue
    A,B=erased//3,bad//3
    flagged=B if B!=A else None
    discarded=A if flagged is None else flagged
    assert not any(i==B and B!=A for i in range(3) if i!=discarded)
    assert B==discarded
    n+=1
assert n==576
print("729 Bell identities; 8 benign and 72 harmful pair Paulis")
print("192 weight-two receiver faults: 168 detected, 24 harmful and undetected")
print("1944 classical readout cases; 576 routed one-erasure/one-fault patterns")
