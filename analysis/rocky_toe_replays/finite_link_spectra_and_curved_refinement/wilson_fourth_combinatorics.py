#!/usr/bin/env python3
"""Exact Fourier support proof for matching fourth-order flux correlations."""
from collections import Counter
from itertools import product
from math import pi,cos
gens=((1,3),(-1,-3),(2,1),(-2,-1),(2,0))
for n in range(1,6):
    hits=Counter()
    for w in product(range(len(gens)),repeat=n):
        if w.count(4)%2==0: continue
        if any(sum(gens[j][i] for j in w)%4 for i in (0,1)): continue
        if n<5: raise AssertionError(w)
        hits[w.count(0)-w.count(1),w.count(2)-w.count(3),w.count(4)]+=1
assert hits==Counter({(2,2,1):30,(-2,2,1):30,(2,-2,1):30,(-2,-2,1):30})
assert all(sum(((-1)**(x+dx)) for dx,dy in product(range(2),repeat=2))==0 for x in range(4))
A=B=.6; C=.75; phi=pi/12;psi=pi/18;a=.06
def f(x,y,sign):
    return A*cos(pi*(x+3*y)/2+phi)+B*cos(pi*(2*x+y)/2+psi)+sign*C*(-1)**x
diff=sum(f(x,y,1)**5-f(x,y,-1)**5 for x,y in product(range(4),repeat=2))/16
expect=15*A*A*B*B*C*cos(2*phi)*cos(2*psi)
assert abs(diff-expect)<1e-12
print("reversing Fourier sign changes no moment up to order 4 (exact)")
print("zero-sum odd words at order 5:",sorted(hits.items()))
print("physical fifth local moment difference:",a**5*diff)
