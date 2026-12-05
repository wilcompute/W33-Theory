"""Exact minimizers and shell ratios for magnetic energy of the cubic clock regulator."""
from itertools import product, combinations_with_replacement
from fractions import Fraction as F
from math import comb
import json

def minimum(L,K,m):
    n=L**2; R=abs(m)*K; cap=(K-1)//6
    if R>n*cap:return None
    a,r=divmod(R,n)
    return (n-r)*a*a+r*(a+1)**2,a,r
def witness(L,K,M):
    xyz=list(product(range(L),repeat=3))
    links={(*x,j):0 for x in xyz for j in range(3)}
    field={}
    for h,m in enumerate(M):
        ans=minimum(L,K,m)
        if ans is None:return None
        _,a,r=ans
        i,j=(h+1)%3,(h+2)%3
        sg=1 if m>=0 else -1
        f={(x,y):sg*(a+(x*L+y<r)) for x,y in product(range(L),repeat=2)}
        S=[sum(f[x,y] for x in range(L)) for y in range(L)]
        assert sum(S)==m*K
        for t in xyz:
            x,y=t[i],t[j]
            if x==L-1:links[(*t,i)]-=sum(S[:y])
            links[(*t,j)]+=sum(f[u,y] for u in range(x))
            field[(*t,h)]=f[x,y]
    def add(x,i):
        w=list(x);w[i]=(w[i]+1)%L;return tuple(w)
    for t in xyz:
        for h in range(3):
            i,j=(h+1)%3,(h+2)%3
            curl=links[(*t,i)]+links[(*add(t,i),j)]-links[(*add(t,j),i)]-links[(*t,j)]
            lifted=(curl+K//2)%K-K//2
            assert abs(lifted)*6<K
            assert lifted==field[(*t,h)]
    actual=sum(x*x for x in field.values())
    assert actual==L*sum(minimum(L,K,m)[0] for m in M)
    return actual
# Small independent integer allocation enumeration verifies the balanced minimum pattern.
cnt=0
for L in (3,4):
    for K in (7,8,9,10,12,16,20):
        n=L**2; cap=(K-1)//6
        hist={}
        for p in combinations_with_replacement(range(-cap,cap+1),n):
            t=sum(p);e=sum(x*x for x in p)
            hist[t]=min(hist.get(t,e),e)
        for m in (-2,-1,0,1,2):
            ans=minimum(L,K,m)
            assert (ans[0] if ans else None)==hist.get(m*K)
            cnt+=1
rows=[]
for L,K in ((3,9),(4,8),(4,16),(4,24),(4,31),(6,18),(6,36),(6,54),(8,128)):
    e=witness(L,K,(0,0,1)); e2=witness(L,K,(0,0,2))
    assert witness(L,K,(1,-1,1))==3*e
    q=minimum(L,K,1)
    rows.append(dict(L=L,K=K,clock_ratio=str(F(K,L**2)),single_normalized_min=str(F(e*L,K*K)),
                     second_vs_four_times_first=str(F(e2,4*e)) if e2 is not None else None,
                     flux_minimizers_lower_bound=comb(L*L,q[2]),
                     normalized_quantum_error_bound_at_eta_10=str(F(6*L**4,K*K*10**4))))
print(json.dumps(dict(integer_enumeration_cases=cnt,rows=rows),indent=2))
