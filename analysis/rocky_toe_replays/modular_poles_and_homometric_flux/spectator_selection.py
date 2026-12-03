#!/usr/bin/env python3
"""Exact endpoint rational checks for the spectator-defect exclusion."""
from fractions import Fraction as F
for g in [-F(1,6),F(1,8)]:
    b=F(8,3)*max(g,0)+F(4,3)*max(-g,0)
    d=F(1,4)-b
    cutoff=F(6,25)
    margin=cutoff*(cutoff+d)-F(20,9)*g*g
    assert cutoff+d>0 and margin>0
    print("g =",str(g),"quadratic margin =",str(margin))
gap=F(1,25)-F(5,82944)
assert gap>F(399,10000)
print("uniform energy margin =",str(gap),float(gap))
