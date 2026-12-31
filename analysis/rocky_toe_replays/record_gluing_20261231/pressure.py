"""Entropy per signed tick and curvature at a prescribed excursion frequency."""
from math import log2
from auto import moves
from growth import c
from collections import Counter
def test():
    zlist=[tuple(4 if i==j else i for i in range(4)) for j in range(4)]
    for z in zlist:
        costs=Counter((1+len(F)+1+len(B)) for i,F,t in moves(z) for j,B,u in moves(t))
        assert costs=={6:6,8:4}
        assert all(u in zlist for i,F,t in moves(z) for j,B,u in moves(t))
    def row(r):
        H=-r*log2(r/4)-(1-r)*log2((1-r)/6)
        v=(5+r)/(3+r)
        return dict(long_fraction=r,bits_per_tick=H/(6+2*r),tetra_per_tick=v,deficit_per_tick=c*v-1)
    a=row(.25)
    b=row(2*c/(1-c)-3)
    assert abs(a['bits_per_tick']-.5)<1e-14 and abs(b['deficit_per_tick'])<1e-14
    counts=[1]
    for i in range(1,501):
        counts.append(sum(m*counts[i-n] for n,m in costs.items() if n<=i))
    return dict(optimum=a,balanced=b,history_rate_500=log2(counts[-1])/500,
                capacity_counts_0_to_24=counts[:25])
