"""Exact roots-of-unity checks of the H27/three-qutrit intertwiner and all erasure decoders."""
from itertools import product
from collections import defaultdict,Counter
import json
F=range(3)
G=list(product(F,repeat=3))
def U(g,j):
    a,b,c=g
    return (j+a)%3,(c+b*j)%3
def conjU(g,j):
    out,phase=U(g,j)
    return out,(-phase)%3
def S(g,d,e):
    a,b,c=g
    return ((d+a)%3,(e+b)%3),(-c-b*d)%3
def mapC(d,e,t):
    return ((2*t+d)%3,d),(-e*t)%3
def tensor(g,p):
    z=list(U(g,j) for j in p)
    return tuple(q[0] for q in z),sum(q[1] for q in z)%3
def code(x,s):
    return tuple((x+j*s)%3 for j in F)
counts=Counter()
for g,d,e,t in product(G,F,F,F):
    y,p=mapC(d,e,t)
    yy,x=tensor(g,y)
    de,q=S(g,d,e)
    yy2,r=mapC(*de,t)
    assert yy==yy2 and (p+x-q-r)%3==0
    counts['intertwiner_terms']+=1
# 1+omega+omega^2=0; equal multiplicities cancel, else return residual classes.
for secret in F:
    w=defaultdict(Counter)
    for d,e,t in product(F,repeat=3):
        ref,p=mapC(d,e,t)
        w[((secret+d)%3,*ref)][(p+e*secret)%3]+=1
    for bits,z in w.items():
        if bits in {code(x,secret) for x in F}:assert z=={0:3}
        else:assert z[0]==z[1]==z[2]
        counts['encoded_amplitude_groups']+=1
    for g,x in product(G,F):
        y,p=tensor(g,code(x,secret))
        assert p==0 and y==code((x+g[0])%3,secret)
        counts['stationarity_terms']+=1
def decode(i,j,a,b):
    k=3-i-j
    s=((b-a)*pow(j-i,-1,3))%3
    y=(a+(k-i)*s)%3
    return s,y
for k in F:
    i,j=[q for q in F if q!=k]
    assert len({decode(i,j,a,b) for a,b in product(F,repeat=2)})==9
    for a,b,g in product(F,F,G):
        secret,y=decode(i,j,a,b)
        (a1,b1),p=tensor(g,(a,b))
        s1,y1=decode(i,j,a1,b1)
        y2,q=conjU(g,y)
        assert s1==secret and y1==y2 and p==q
        counts['covariant_recovery_terms']+=1
    for x,secret in product(F,F):
        y=code(x,secret)
        assert decode(i,j,y[i],y[j])==(secret,y[k])
        counts['unitary_recoveries']+=1
    # Two SUMs plus one scale: b<-b-a; b<-(j-i)^(-1)b; a<-a+(k-i)b.
    # The reshuffled permutation for output order (y, s) gives Schmidt rank 9.
    reshuffle_rows=set(); reshuffle_cols=set()
    for a,b in product(F,F):
        s,y=decode(i,j,a,b)
        u=(b-a)%3; u=(u*pow(j-i,-1,3))%3
        v=(a+(k-i)*u)%3
        assert (u,v)==(s,y)
        reshuffle_rows.add((y,a)); reshuffle_cols.add((s,b))
        counts['two_sum_compilation_basis_cases']+=1
    assert len(reshuffle_rows)==len(reshuffle_cols)==9
    counts['schmidt_rank_9_decoders']+=1
    # Trace every matrix unit over the other two shares, on to the single kept share.
    other=(i,j)
    for s,t in product(F,F):
        out=Counter()
        for x,y in product(F,F):
            A,B=code(x,s),code(y,t)
            if all(A[u]==B[u] for u in other):out[(A[k],B[k])]+=1
        assert out==({(d,d):1 for d in F} if s==t else {})
        counts['exact_single_share_channel_matrix_units']+=1
print(json.dumps(dict(counts=counts,physical_qutrits=3,reference_dimension=9,logical_qutrits=1,
                      coherent_erasures_corrected=[0,1,2],stationarity_invariant_dimension=3),indent=2))
