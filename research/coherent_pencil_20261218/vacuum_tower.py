"""Scalar harmonics of the connection metric above CP1 x CP3."""
import json
from math import comb
from collections import defaultdict

def levels(r,t):
    counts=defaultdict(int)
    for p in range(13):
        for q in range(13):
            m=p-q
            l=p+q
            d=comb(p+3,3)*comb(q+3,3)-comb(p+2,3)*comb(q+2,3)
            for n in range(10):
                a=abs(m)+2*n
                val=a*(a+2)-m*m+(l*(l+6)-m*m)/r+m*m/t
                counts[round(val,9)]+=(a+1)*d
    return sorted(counts.items())[:12]
def run():
    from scipy.optimize import brentq
    r=brentq(lambda a:a**3-4*a**2+4*a-6,2,4)
    t=2*r*r/(2*r*r+3)
    original=levels(1,1)
    assert original[:4]==[(0,1),(8,3),(9,16),(16,15)]
    # Independent dimensions on the S7 fiber
    for l in range(11):
        assert sum(comb(p+3,3)*comb(l-p+3,3)-comb(p+2,3)*comb(l-p+2,3) for p in range(l+1))==comb(l+7,7)-comb(l+5,7)
    return dict(induced=original,einstein=levels(r,t),product_gap=7,vertical_ricci=8)
if __name__=='__main__':print(json.dumps(run(),indent=2))