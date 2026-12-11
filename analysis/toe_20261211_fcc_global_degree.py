"""Exact FCC improved Wilson-Dirac free-symbol topology (2026-12-11).

Independent extension of 3f7468e0039e279ecc04111dfb32a563a0322b5a
and 8f38b0f7f91522d701fa40c07421f2142c849ba4.

Run with standard Python: python analysis/toe_20261211_fcc_global_degree.py
All degree signs use the convention that the Gamma inversion adds +1.
No claim of interacting index equality, anomaly cancellation or physical
chiral Standard Model matter follows from the free-symbol degree.

Proof: write c_i=cos(k_i), s_i=sin(k_i). The kinetic symbol is
d_i=s_i*(c_i+4*sum_{j!=i}c_j)/9.
Let A be the coordinates with nonzero sine, I the remaining coordinates.
For |A|=n>0 the active system has coefficient matrix with diagonal 1
and off-diagonal 4, eigenvalues 1+4(n-1), -3 (n-1 times).
Thus all active cosines equal -4*sum_{i in I}c_i/(1+4(n-1)).
Admit exactly those with absolute value <1. Each active coordinate
then has two sine signs. Divide counts by two for the free reciprocal
translation k -> k+(pi,pi,pi). No kinetic zeros are omitted.
The active Jacobian block is -diag(s) M diag(s)/9. Inactive
derivatives are diagonal and proportional to c_i*(c_i+4*sum_{j!=i}c_j).
Hence exact signs require no trigonometric floating point.
Wilson W=2-(2/3)*sum_{i<j}c_i*c_j. For a gapped symbol,
the normalized Clifford vector maps the reciprocal torus to a sphere.
The signed sum over preimages with W<mu is the degree in our convention.
Appending temporal sin(t), 1-cos(t) gives the four-dimensional degree
as nu4(mu)=nu3(mu)-nu3(mu-2). Gap closings are the tabulated thresholds.
The same classification works for diagonal/off-diagonal ratio 0<r<1:
active cosines = -sum_I c_i/(r+n-1), and the off-grid threshold is
8/3-(2/3)*(r/(1+r))**2. Counts and signs remain unchanged.
At r=0 there are continuous kinetic zero lines; do not extrapolate
isolated-root formulas to that singular endpoint.

Independent numerical check on user's Windows workstation:
4096 seeds, scipy.optimize.root, analytic Jacobian, deduplication
by rounded cos/sin tuple modulo simultaneous sign reversal:
26 zeros, grouped (W, sign, count) =
(0,+,1),(2,-,4),(2.64,+,12),(2.666667,-,9).
Server midpoint quadrature N=64 yielded degrees near 0,+1,-3,0
at mu=-0.5,1,2.3,3. Narrow +9 interval was underresolved (4.33 at
2.65); exact enumeration, not this quadrature, certifies it.
Prior art: https://doi.org/10.1038/s42005-023-01326-6
and https://doi.org/10.1103/PhysRevB.83.245445.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json

def classify(r=F(1,4)):
    assert 0 < r < 1
    counts = Counter()
    for n in range(4):
        for active in combinations(range(3), n):
            inactive = [i for i in range(3) if i not in active]
            for fixed in product((-1,1), repeat=len(inactive)):
                c = [None]*3
                for i,v in zip(inactive,fixed):
                    c[i]=F(v)
                if n:
                    v=-F(sum(fixed))/(r+n-1)
                    if abs(v)>=1:
                        continue
                    for i in active:
                        c[i]=v
                w=2-F(2,3)*sum(c[i]*c[j] for i,j in combinations(range(3),2))
                det=(-1)**n*(r+n-1)*(r-1)**(n-1) if n else F(1)
                for i in inactive:
                    det*=c[i]*(r*c[i]+sum(c[j] for j in range(3) if j!=i))
                assert det != 0
                counts[n,w,1 if det>0 else -1]+=2**n
    assert all(v%2==0 for v in counts.values())
    return {k:v//2 for k,v in counts.items()}

def jumps(counts):
    j=Counter()
    for (_,w,s),v in counts.items():
        j[w]+=s*v
    return dict(sorted(j.items()))

def cumulative(j):
    out={}
    total=0
    for w,v in sorted(j.items()):
        total+=v
        out[str(w)]=total
    assert total==0
    return out

def four_dimensional(j):
    result=Counter()
    for w,v in j.items():
        result[w]+=v
        result[w+2]-=v
    return dict(sorted(result.items()))

def verify():
    c=classify()
    expected={(0,F(0),1):1,(0,F(8,3),-1):3,(1,F(8,3),-1):6,
              (2,F(66,25),1):12,(3,F(2),-1):4}
    assert c==expected
    assert sum(c.values())==26
    j=jumps(c)
    assert list(j.values())==[1,-4,12,-9]
    d3=cumulative(j)
    assert list(d3.values())==[1,-3,9,0]
    j4=four_dimensional(j)
    d4=cumulative(j4)
    assert list(d4.values())==[1,-4,8,-1,3,-9,0]
    for r in (F(1,100),F(1,10),F(1,4),F(1,2),F(9,10),F(99,100)):
        cr=classify(r)
        off=F(8,3)-F(2,3)*(r/(1+r))**2
        assert jumps(cr)=={F(0):1,F(2):-4,off:12,F(8,3):-9}
        assert sum(cr.values())==26
    return {"base":"925689ae937c974a1eda279147cd4be27a86dd5d",
            "status":"exact_free_symbol_only",
            "zeros":[{"active":a,"W":str(w),"sign":s,"count":v}
                     for (a,w,s),v in sorted(c.items())],
            "three_dimensional_degree_above_threshold":d3,
            "four_dimensional_degree_above_threshold":d4,
            "narrow_phase_width":"2/75",
            "remote_root_search":{"seeds":4096,"distinct_zeros":26},
            "generic_ratio_checks":6}

if __name__=="__main__":
    print(json.dumps(verify(),indent=2))
