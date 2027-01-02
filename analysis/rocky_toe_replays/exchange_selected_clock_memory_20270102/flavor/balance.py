"""Exact rational primal/dual certificates for exponent balance, and generic apolar rank.
First-family quartic chart from Pass13203/13204; frozen prior eligible-support metadata.
Run: python balance.py. Generation (SciPy only): python balance.py --generate.
"""
from fractions import Fraction as F
from itertools import product,combinations, permutations
from collections import Counter
from pathlib import Path
import json, math, sys
DIR=Path(__file__).resolve().parent
W=(1,2,0,1,2)
def mons(d,c): return [m for m in product(range(d+1),repeat=5) if sum(m)==d and sum(a*b for a,b in zip(W,m))%3==c]
M=mons(4,2); n=len(M); U=[F(4,5)]*5
assert n==24
def support(s): return [i for i in range(n) if s>>i&1]
base=16999
additions=[(T,base|sum(1<<i for i in T))for k in (1,2,3) for T in combinations([i for i in range(n) if not base>>i&1],k)]
def ccert(s):
    """Find floating LP candidate, then reconstruct exact rational witness."""
    from scipy.optimize import linprog
    import numpy as np
    S=support(s); A=np.array([M[i]for i in S],int)
    r=linprog(np.zeros(len(S)),A_eq=A.T,b_eq=[.8]*5,bounds=(0,None),method='highs')
    if r.success:
        p=[F(float(x)).limit_denominator(10**6) for x in r.x]
        out={'s':s,'primal':[[i,str(x)]for i,x in zip(S,p)if x]}
    else:
        assert r.status==2,(s,r.message)
        r=linprog(np.zeros(5),A_ub=-A,b_ub=-np.ones(len(S)),A_eq=[np.ones(5)],b_eq=[0],bounds=[(None,None)]*5,method='highs')
        assert r.success,(s,r.message)
        w=[F(float(x)).limit_denominator(10**6)for x in r.x]; d=math.lcm(*[x.denominator for x in w]); wi=[int(x*d)for x in w]; g=math.gcd(*wi); wi=[x//g for x in wi]
        out={'s':s,'dual':wi}
    validate(out);return out
def validate(x):
    S=support(x['s'])
    if 'primal' in x:
        p={i:F(v)for i,v in x['primal']}; assert len(p)==len(x['primal']) and set(p)<=set(S) and min(p.values())>0
        assert sum(p.values())==1 and [sum(p[i]*M[i][j]for i in p)for j in range(5)]==U
        return True
    w=x['dual'];assert len(w)==5 and sum(w)==0 and all(sum(a*b for a,b in zip(M[i],w))>0 for i in S)
    return False
def sign(p):return (-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
PERMS={k:[(p,sign(p))for p in permutations(range(k))]for k in range(1,6)}
def rank_generic(s,pair):
    ix={m:i for i,m in enumerate(M)}
    A=[[ix[tuple(x+y for x,y in zip(a,b))]for b in mons(2,(2-pair)%3)]for a in mons(2,pair)]
    A=[[i if s>>i&1 else -1 for i in row]for row in A]
    # Exact generic determinant by signed matching multiplicities. Each nonzero entry is one independent coefficient.
    for k in range(min(len(A),len(A[0])),0,-1):
        for rows in combinations(range(len(A)),k):
            for cols in combinations(range(len(A[0])),k):
                poly=Counter()
                for p,sgn in PERMS[k]:
                    x=[A[rows[i]][cols[p[i]]]for i in range(k)]
                    if -1 not in x:poly[tuple(sorted(x))]+=sgn
                if any(poly.values()):return k
    return 0
def canonical(s):
    G=[]
    for q in permutations(range(5)):
        if tuple(W[i]for i in q)==W:G.append(q)
    ix={m:i for i,m in enumerate(M)}
    return min(sum(1<<ix[tuple(M[j][i]for i in q)]for j in support(s))for q in G)
def main():
    prior=json.loads((DIR/'prior_support_input.json').read_text())
    S=sorted(set([x['s']for x in prior]+[s for _,s in additions]))
    cp=DIR/'balance_certificates.json'
    if '--generate' in sys.argv:cp.write_text(json.dumps([ccert(s)for s in S],separators=(',',':'))+'\n')
    cert=json.loads(cp.read_text()); assert sorted(x['s']for x in cert)==S
    C={x['s']:validate(x)for x in cert}; assert len(C)==len(S)
    counts=Counter(); rr=Counter(); l3=Counter(); good=[]; addcounts=Counter()
    for x in prior:
        b=C[x['s']]; counts[(b,x['up'],x['down'],x['lepton'])]+=1;rr[(b,x['rr'],x['Ud'])]+=1
        if x['lepton']==3:l3[b]+=1
    for T,s in additions:
        b=C[s]
        if b:
            rank=[rank_generic(s,q)for q in (1,2)]
            addcounts[(len(T), 'balanced')]+=1
            if max(rank)<=3:
                addcounts[(len(T),'rankpass')]+=1
                can=canonical(s)
                got=next((x for x in prior if x['s']==can),None)
                good.append(dict(add=list(T),monomials=[list(M[i])for i in T],support=s,canonical=can,pair_ranks=rank,prior=got))
        addcounts[(len(T),'total')]+=1
    assert sum(C[x['s']]for x in prior)==189 and l3[True]==0
    assert all(x['prior'] is not None and x['prior']['lepton']==0 and x['prior']['Ud']==2 for x in good)
    assert [x['support']for x in good]==[8405623,12599927]
    # Optimal diagonal closest-point witness in the seven-term active face.
    fix=[(0,1,0,3,0),(0,2,0,0,2),(1,0,1,0,2)]
    p=[F(7,20),F(1,10),F(11,20)]
    m=[sum(q*a[j]for q,a in zip(p,fix))for j in range(5)];v=[x-y for x,y in zip(m,U)]
    sq=sum(x*x for x in v);w=[int(4*x)for x in v];scores=[sum(a*b for a,b in zip(M[i],w))for i in support(base)]
    assert sq==F(1,2) and w==[-1,-1,-1,1,2] and min(scores)==2
    # Projection (m-u) dot (a-m) >=0 for every support monomial, proves closest convex point.
    assert all(sum(v[j]*(M[i][j]-m[j])for j in range(5))>=0 for i in support(base))
    op=dict(base_support=base,closest_exponents=[str(x)for x in m],probabilities=[str(x)for x in p],deviation_squared=str(sq),weights=w,scores=scores,normalized_density_deviation_squared=str(sq/16))
    kv=lambda c:{','.join(map(str,k)):v for k,v in sorted(c.items(),key=lambda q:str(q[0]))}
    print(json.dumps(dict(certificate_count=len(C),prior_count=len(prior),balanced_prior=sum(C[x['s']]for x in prior),lepton_rank3_total=sum(l3.values()),balanced_lepton_rank3=l3[True],flavor_ranks=kv(counts),joint_proton_and_ud=kv(rr),minimal_additions=kv(addcounts),balanced_rankpass=good,optimal_diagonal_deviation=op),indent=2))
if __name__=='__main__':main()
