"""Exact Cartan-covariant occupation clock with heralded loss.
Independent comparator, not a physical TOE derivation. Python standard library.
Run: python analysis/toe_20261211_cartan_occupation_clock.py
"""
from itertools import product
from math import comb, prod, sqrt, fsum, isclose
from fractions import Fraction
import json

def compositions(t,q):
    if q==1:
        yield (t,)
    else:
        for x in range(t+1):
            for tail in compositions(t-x,q-1):
                yield (x,)+tail

def branches(q,m,s,t):
    N=q*m+s
    assert q>=2 and m>=0 and 1<=s and 0<=t<=N
    out={}
    for k in compositions(t,q):
        for a in range(q):
            n=tuple(m+s*(i==a) for i in range(q))
            if any(x>y for x,y in zip(k,n)):
                continue
            p=Fraction(prod(comb(y,x) for x,y in zip(k,n)),comb(N,t))
            v=tuple(y-x for x,y in zip(k,n))
            out.setdefault(k,{})[a]=(v,p)
    for a in range(q):
        assert sum(row[a][1] for row in out.values() if a in row)==1
    return out

def evaluate(q,m,s,t):
    B=branches(q,m,s,t)
    groups={}
    for k,row in B.items():
        for a,(v,p) in row.items():
            groups.setdefault(v,[]).append((k,a))
    collision=[v for v,items in groups.items() if len(items)>1]
    c=fsum(sqrt(float(row[0][1]*row[1][1])) for row in B.values() if 0 in row and 1 in row)
    genie=fsum(fsum(sqrt(float(p)) for v,p in row.values())**2 for row in B.values())/q**2
    assert isclose(genie,(1+(q-1)*c)/q,abs_tol=1e-12)
    if t<s:
        assert not collision
    if t==s:
        assert collision==[(m,)*q]
        assert len(groups[collision[0]])==q
    tv=fsum(abs(float(row.get(0,(None,0))[1]-row.get(1,(None,0))[1])) for row in B.values())/2
    ans={"q":q,"m":m,"s":s,"N":q*m+s,"t":t,"c_genie":c,"F_genie":genie,"loss_TV":tv,"collisions":len(collision)}
    if t<=s:
        # Recovery isometry maps a survivor into logical label and a syndrome.
        # At the first collision, split the common survivor equally among q
        # orthogonal matching (logical, syndrome) output coordinates.
        R={v:[(k,a,1/sqrt(len(items))) for k,a in items] for v,items in groups.items()}
        support=[(k,a) for row in R.values() for k,a,z in row]
        assert len(support)==len(set(support))
        assert all(isclose(fsum(z*z for k,a,z in row),1) for row in R.values())
        trace={}
        # Composite Kraus (loss k, recovery syndrome h) traces.
        for k,row in B.items():
            for a,(v,p) in row.items():
                for h,b,z in R[v]:
                    if a==b:
                        trace[k,h]=trace.get((k,h),0)+sqrt(float(p))*z
        fe=fsum(x*x for x in trace.values())/q**2
        if t<s:
            bound=genie
            ans["QFI_retention"]=q*c*c/(2+(q-2)*c)
        else:
            ph=comb(m+s,s)/comb(q*m+s,s)
            pl=(comb(m,s) if m>=s else 0)/comb(q*m+s,s)
            bound=genie-((sqrt(ph)+(q-1)*sqrt(pl))**2-(sqrt(ph/q)+(q-1)*sqrt(pl))**2)/q
        assert isclose(fe,bound,abs_tol=1e-12)
        ans["F_opt_entanglement"]=fe
    if t==1:
        assert isclose(tv,s/(q*m+s),abs_tol=1e-12)
        assert isclose(c,((q-2)*m+2*sqrt(m*(m+s)))/(q*m+s),abs_tol=1e-12)
    return ans

def main():
    rows=[evaluate(q,m,s,t) for q in (2,3,4) for m in (0,1,4,16) for s in (1,2,3,4) for t in range(min(s+1,q*m+s)+1)]
    examples=[evaluate(3,m,s,t) for m,s,t in [(1,2,1),(1,2,2),(4,3,1),(4,3,2),(4,3,3),(4,3,4),(64,3,2),(256,3,2),(1024,3,2)]]
    print(json.dumps({"parameter_cases":len(rows),"examples":examples,"all_checks_pass":True},indent=2))

if __name__=="__main__":
    main()
