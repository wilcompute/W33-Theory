"""Exact integer NPT witnesses and entanglement-breaking threshold for occupation loss."""
from itertools import product
from math import comb,prod
from toe_20261211_occupation_collision_duality import comps

def count(n,v):
    return prod(comb(x,y) if 0<=y<=x else 0 for x,y in zip(n,v))

def main():
    cases=witnesses=0
    for q,m,s in product((2,3,4),(0,1,3),(1,2,3)):
        N=q*m+s
        n0=[m+s]+[m]*(q-1); n1=[m,m+s]+[m]*(q-2)
        for t in range(N+1):
            common=[k for k in comps(t,q) if max(k)<=m]
            assert bool(common)==(t<=N-s)
            for k in common:
                v0=[x-y for x,y in zip(n0,k)]
                v1=[x-y for x,y in zip(n1,k)]
                # Negative 2x2 principal determinant of partially transposed Choi matrix.
                assert count(n0,v0)*count(n1,v1)>count(n0,v1)*count(n1,v0)
                witnesses+=1
            cases+=1
    return dict(cases=cases,exact_NPT_witnesses=witnesses,threshold="entanglement breaking iff t>N-s")

if __name__=='__main__':
    import json
    print(json.dumps(main(),indent=2))
