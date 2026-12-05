#!/usr/bin/env python3
"""Exact first nonzero likelihood terms for two qutrit torus CSS codes."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from fractions import Fraction
import json


def csaszar():
    return [tuple(x % 7 for x in f) for i in range(7)
            for f in [(i, i+1, i+3), (i, i+3, i+2)]]


def square():
    def coord(i, j):
        b = (i+j) % 2
        return ((i+4*j+10*b) % 13, b)
    return [tuple(coord(i+a,b) for a,b in ((0,0),(1,0),(1,1),(0,1)))
            for i in range(26)]


def css(faces):
    sides = [list(zip(f, f[1:] + f[:1])) for f in faces]
    edges = sorted(set(tuple(sorted(e)) for f in sides for e in f))
    pos = {e: j for j,e in enumerate(edges)}
    F = []
    for f in sides:
        row = [0] * len(edges)
        for u,v in f:
            row[pos[tuple(sorted((u,v)))]] = 1 if u<v else 2
        F.append(row)
    vertices = sorted({u for e in edges for u in e})
    V = [[((u==b)-(u==a)) % 3 for a,b in edges] for u in vertices]
    assert all(sorted(x for x in c if x) == [1,2] for c in zip(*F))
    assert all(sum(a*b for a,b in zip(x,y))%3==0 for x in F for y in V)
    return V,F


def basis(rows):
    rows = [r[:] for r in rows]
    n=len(rows[0])
    ans = []
    for c in range(n):
        j = next((j for j,r in enumerate(rows) if r[c]), None)
        if j is None:
            continue
        x = rows.pop(j)
        x = [a*x[c]%3 for a in x]
        rows = [[(u-r[c]*v)%3 for u,v in zip(r,x)] for r in rows]
        ans.append((c,x))
    assert all(not any(row) for row in rows)
    return ans


def leading(checks, equivalence, maxweight, distances):
    pivots = basis(equivalence)
    n=len(checks[0])
    scols=list(zip(*checks))
    qcols=[]
    for j in range(n):
        a=[int(j==i) for i in range(n)]
        for pivot,row in pivots:
            if a[pivot]:
                a=[(u-a[pivot]*v)%3 for u,v in zip(a,row)]
        qcols.append(a)
    def key(cols, support, signs):
        return bytes(sum(a*c for a,c in zip(signs,col)) % 3
                     for col in zip(*(cols[j] for j in support))) if support else bytes(len(cols[0]))
    bins=defaultdict(lambda: defaultdict(Counter))
    out=[]
    competing_top_weight_count = 0
    exact_distance_lowered = None
    for w in range(maxweight+1):
        for support in combinations(range(n),w):
            for signs in product((1,2),repeat=w):
                bins[key(scols,support,signs)][key(qcols,support,signs)][w]+=1
        failed=ambiguous=tied=0
        active_syndromes=weight_oracle_fail=0
        for b in bins.values():
            candidate=list(b.values())
            if len(candidate)>1:
                a,c=sorted(min(f) for f in candidate)[:2]
                d=a+c
                exact_distance_lowered=d if exact_distance_lowered is None else min(d,exact_distance_lowered)
            # Every probability for a weight-w pattern is (p/2)^w(1-p)^(n-w).
            # For sufficiently small p, MAP ranks class enumerators lexicographically.
            orders=[tuple(freq[k] for k in range(w+1)) for freq in candidate]
            winner=max(orders)
            if w==maxweight and any(winner[:-1]):
                # If a lower-weight class exists, all lower classes agree
                # (otherwise an earlier failure would have been found).
                competing_top_weight_count=max(
                    [competing_top_weight_count]+
                    [order[-1] for order in orders if order!=winner])

            syndrome_total=sum(freq[w] for freq in candidate)
            residue=syndrome_total-winner[-1]
            active_syndromes += syndrome_total>0
            failed+=residue
            weight_oracle_fail+=syndrome_total-max(x[-1] for x in orders)
            ambiguous+=residue>0
            tied+=residue>0 and orders.count(winner)>1
        out.append(dict(weight=w,error_patterns=comb(n,w)*2**w,
                        active_syndromes=active_syndromes, destructive_patterns=failed,
                        weight_oracle_failed_patterns=weight_oracle_fail,
                        ambiguous_syndromes=ambiguous,tied_winner_syndromes=tied))
    assert not any(o['destructive_patterns'] for o in out[:-1])
    assert out[-1]['destructive_patterns']>0
    assert exact_distance_lowered==distances
    coef=Fraction(out[-1]['destructive_patterns'],2**maxweight)
    p_cap=min(Fraction(1), Fraction(2,competing_top_weight_count+2))
    return dict(distance=distances,weights=out,leading_coefficient_per_site=str(coef),
                truncated_MAP_p_cap=str(p_cap),
                leading_coefficient_fixed_expected_faults=str(coef/n**maxweight),
                leading_coefficient_fixed_expected_faults_decimal=float(coef/n**maxweight))


def interval(sector,n,p):
    w=sector['weights'][-1]['weight']; coef=Fraction(sector['leading_coefficient_per_site'])
    assert p<=Fraction(sector['truncated_MAP_p_cap'])
    low=coef*p**w*(1-p)**(n-w)
    tail=1-sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(w+1))
    return low, low+tail


def compare(res,mode,rate):
    result={}
    for name,code in res.items():
        n=code['edges']
        p=rate if mode=='per_site' else rate/n
        L,U=interval(code['Z'],n,p)
        l,u=interval(code['X'],n,p)
        result[name]=(1-(1-L)*(1-l),1-(1-U)*(1-u))
    a,b=result['csaszar'],result['split_square']
    winner='square' if b[1]<a[0] else 'csaszar' if a[1]<b[0] else 'unresolved'
    return {**{k:list(map(float,v)) for k,v in result.items()}, 'certified_winner':winner}


def main():
    res={}
    for name,faces,dz,dx in [('csaszar',csaszar(),3,6),('split_square',square(),4,4)]:
        V,F=css(faces)
        n=len(V[0]); k=n-len(basis(V))-len(basis(F))
        assert k==2
        res[name]=dict(vertices=len(V),edges=n,faces=len(F),logical_qutrits=k,
                       Z=leading(V,F,(dz+1)//2,dz),X=leading(F,V,(dx+1)//2,dx))
    t=res['split_square']
    assert t['X']==t['Z'] # exact quotient isomorphism translates onto dual grid
    caps={m:{str(p):compare(res,m,p) for p in
               [Fraction(1,10000),Fraction(1,1000),Fraction(1,100),Fraction(1,20)]}
          for m in ('per_site','fixed_expected_faults_per_sector')}
    print(json.dumps(dict(codes=res, balanced_full_MAP_intervals=caps),indent=2))

if __name__=='__main__':
    main()
