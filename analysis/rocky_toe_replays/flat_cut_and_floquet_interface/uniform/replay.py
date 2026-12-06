from math import cos,pi,sin,sqrt
from random import Random
from cmath import exp

rng=Random(12061206)
for L in (3,4,7,10,15):
    N=L*L
    for _ in range(50):
        # Prescribed translation cycle in a finite quotient. Slab shifts
        # sum to zero; all phase penalties are evaluated on the full graph.
        q=2*N+1
        v=[rng.randrange(q) for _ in range(N-1)]
        v.append(-sum(v)%q)
        a=rng.uniform(-.5,.5)/N
        rr=[(0 if rng.random()<.06 else rng.uniform(.3,1.)) for _ in range(q)]
        # Interleave smooth and nonsmooth tests, both normalized.
        if _%2==0:
            rr=[1+.001*sin(2*pi*x/q) for x in range(q)]
        norm=sqrt(sum(r*r for r in rr))
        rr=[r/norm for r in rr]
        phi=[rng.uniform(-pi,pi) for r in rr]
        z=[r*exp(1j*p) for r,p in zip(rr,phi)]
        K=G=P=mass=loss=0.
        for x in range(q):
            y=x
            mn=rr[x]
            loop=0.
            for w in v:
                u=(y+w)%q
                mn=min(mn,rr[u])
                da=a+phi[u]-phi[y]
                loop+=2*sin(da/2)**2
                # Summing this running walk over x reindexes each edge once.
                P+=rr[u]*rr[y]*2*sin(da/2)**2
                G+=(rr[u]-rr[y])**2
                K+=abs(exp(1j*a)*z[u]-z[y])**2/2
                y=u
            assert y==x
            mass+=mn*mn
            loss+=(rr[x]-mn)**2
            if mn>0:
                assert loop+1e-12>=2*sin(N*a/2)**2/N
        assert abs(K-G/2-P) < 1e-9*max(K,1)
        assert loss<=N*G+1e-12
        assert mass+1e-12>=max(0,1-sqrt(N*G))**2
        assert P+1e-12>=2*sin(N*a/2)**2/N*mass
    print(f"L={L}, {N} shifts, 50 verified tests")
