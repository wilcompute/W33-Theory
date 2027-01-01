"""Untwisted Spin x Z3 necessary tests for specified light-field assumptions."""
from itertools import product
from math import gcd


def test():
    rows = []
    for a,b,c in product([1,-1],[1,-1],[0,1,-1]):
        # LH 10, bar5, optional sterile. Scalars do not enter.
        cubic = 10*a**3+5*b**3+c**3
        mixed = 3*a+b
        g = next(g for g in range(1,10) if g*cubic%9==g*mixed%3==0)
        hu,hd = (-2*a)%3,(-a-b)%3
        assert (hu+hd)%3!=0
        rows.append([a,b,c,g,hu,hd,(3*a+b)%3,(b+c+hu)%3])
    assert [r[:3] for r in rows if r[3]==3]==[[1,1,0],[1,-1,1],[-1,1,-1],[-1,-1,0]]
    # Equal-charge fields per family with no additional spectators.
    minimal = {d:9//gcd(9,d) for d in (15,16,27)}
    assert minimal=={15:3,16:9,27:1}
    # Universal charge allows no net charged family count except a multiple of three.
    aligned = []
    for x in product([1,-1],repeat=3):
        if 15*sum(x)%9==0:
            aligned.append(x)
    assert len(aligned)==2
    return dict(scan=rows,universal=minimal,three_families=aligned)

if __name__=='__main__':
    print(test())
