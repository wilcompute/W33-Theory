from collections import defaultdict
from polar_pair import bits, polar, hypers, basis, restricted_rank, verify_lower, verify_upper, act, trans

def suspend(w,k):
    D=1<<(2*k)
    z={}
    for u,c in w.items():
        for y in [D,2*D]:
            for x in range(D):
                a=u|sum(1<<(v^(x+y)) for v in bits(u))
                z[a]=c*(1 if y==D else -1)
    return z

def dual(u,m):
    a=basis(u); mask=(1<<m)-1
    return sum(1<<j for j in range(1<<(2*m))
               if all((((j>>m)&(x&mask))^((x>>m)&(j&mask))).bit_count()%2==0 for x in a))

if __name__=='__main__':
    w=polar(3)
    s=suspend(w,3)
    assert len(s)==480 and restricted_rank(s,hypers)==479
    assert restricted_rank(s,lambda u:hypers(dual(u,4)))==479
    verify_lower(s);verify_upper(s,4)
    z=suspend(act(trans(5,10,64),w),3)
    verify_lower(z);verify_upper(z,4)
    assert sum(c*c for c in s.values())%3==0
    assert sum(c*z.get(u,0) for u,c in s.items())==160
    print(dict(weight=len(s),ranks=[479,479],external_pairing=160%3,internal_pairing=0))
