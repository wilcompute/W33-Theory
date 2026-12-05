#!/usr/bin/env python3
"""Exact second-order joint X/Z and repeated noisy readout with no perfect terminal syndrome."""
import itertools, json
from collections import defaultdict
from fractions import Fraction
from leading_noise import css, csaszar, square, basis

def packed(vec):
    return tuple(sum(1<<i for i,x in enumerate(vec) if x==a) for a in (1,2))

def add(u,v):
    a,b=u
    c,d=v
    return ((a&~(c|d)) | (c&~(a|b)) | (b&d),
            (b&~(c|d)) | (d&~(a|b)) | (a&c))

def quotient(rows,n):
    B=basis(rows)
    out=[]
    for j in range(n):
        x=[int(i==j) for i in range(n)]
        for k,r in B:
            z=x[k]
            if z: x=[(u-z*v)%3 for u,v in zip(x,r)]
        out.append(packed(x))
    return out

def calc(faces, rounds, pattern):
    V,F=css(faces)
    n=len(V[0]); m=len(V)+len(F)
    C=quotient(V,n); D=quotient(F,n)
    groups=[]
    symbols=(tuple(itertools.product(range(3),repeat=2))[1:]
              if pattern=="uniform8" else ((1,1),(1,2),(2,1),(2,2)))
    w=8 if pattern=="uniform8" else 4
    # Convert probabilities p/w (data) or p/2 (measurement) to integer numerator.
    for t in range(rounds):
        for j in range(n):
            block=[]
            for a,b in symbols:
                sx=[row[j]*b%3 for row in V]+[row[j]*a%3 for row in F]
                obs=([0]*m*t)+sx*(rounds-t)
                def scale(p,v): return ((0,0) if not v else p if v==1 else p[::-1])
                block.append((packed(obs),scale(C[j],a),scale(D[j],b),1,True))
            groups.append(block)
    for t in range(rounds):
        for j in range(m):
            groups.append([(((1<<(m*t+j),0) if d==1 else (0,1<<(m*t+j))),
                            (0,0),(0,0),w//2,False) for d in (1,2)])
    zero=((0,0),(0,0)); bins={}
    # A unique weight-one class for each observation; no perfect terminal closure.
    eligible={ (0,0): zero }
    for g in groups:
        for s,a,b,_,_ in g:
            assert eligible.setdefault(s,(a,b))==(a,b)
    # Second-order masses; histogram per exact syndrome and outgoing coset.
    # Lower-order coset wins if present; otherwise choose highest mass.
    out=[0,0,0]
    silent=[0,0,0]; cache={}
    Vf,Ff=[[packed(r) for r in rows] for rows in (V,F)]
    def dot(u,v):
        a,b=u; c,d=v
        return ((a&c).bit_count()+(b&d).bit_count()-(a&d).bit_count()-(b&c).bit_count())%3
    def terminal(q):
        if q not in cache:
            x,z=q; cache[q]=tuple(dot(r,z) for r in Vf)+tuple(dot(r,x) for r in Ff)
        return cache[q]
    def record(q,winner,k,c):
        if q!=winner:
            out[k]+=c
            silent[k]+=c*(terminal(q)==terminal(winner))
    assert len(groups)==rounds*(n+m)
    for g,h in itertools.combinations(groups,2):
        for (s1,a1,b1,c1,d1),(s2,a2,b2,c2,d2) in itertools.product(g,h):
            s=add(s1,s2); Q=(add(a1,a2),add(b1,b2)); c=c1*c2
            k=int(d1)+int(d2)
            old=eligible.get(s)
            if old is not None:
                record(Q,old,k,c)
            else:
                B=bins.setdefault(s,{})
                v=B.setdefault(Q,[0,0,0])
                v[k]+=c
    ties=lo=hi=0
    for B in bins.values():
        if len(B)==1: continue
        mass=max(map(sum,B.values()))
        tied=[q for q,v in B.items() if sum(v)==mass]
        ties+=len(tied)>1
        win=min(tied)
        if len(tied)>1:
            def sc(q):
                t=terminal(q)
                return sum(sum(v) for a,v in B.items() if a!=q and terminal(a)==t)
            ss=[sc(q) for q in tied]
            lo+=min(ss)-sc(win); hi+=max(ss)-sc(win)
        for q,v in B.items():
            for k,c in enumerate(v):record(q,win,k,c)
    return {"edges":n,"checks":m,"locations":len(groups),"tie_syndromes_without_lower_weight":ties,
            "fail_mass_by_data_event_count_chosen_tie_rule":out,
            "nonzero_residual_syndrome_mass":[a-b for a,b in zip(out,silent)],
            "silent_logical_mass":silent,
            "silent_tie_range":[str(Fraction(sum(silent)+d,w*w)) for d in (lo,hi)],
            "coefficient":str(Fraction(sum(out),w*w)),
            "coefficient_at_fixed_expected_location_faults":str(Fraction(sum(out),w*w*len(groups)**2))}

if __name__=="__main__":
    results={}
    for rounds in (1,2,3):
        for name,faces in (("Csaszar",csaszar()),("square",square())):
            for pattern in ("uniform8","paired_only"):
                results[f"{rounds}/{name}/{pattern}"]=calc(faces,rounds,pattern)
    print(json.dumps(results,indent=2))
