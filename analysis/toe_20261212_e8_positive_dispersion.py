"""Exact positive E8 exchange stencil; standard-library integer/rational certificate."""
from fractions import Fraction as F
from math import prod, isqrt
import json

def tuples(n, total, parity):
    if n == 0:
        if total == 0: yield ()
        return
    for a in range(parity, isqrt(total)+1, 2):
        for tail in tuples(n-1,total-a*a,parity): yield (a,)+tail

def partitions(n, k, cap=None):
    if k == 0:
        if n == 0: yield ()
        return
    for a in range(min(n,n if cap is None else cap),-1,-1):
        for tail in partitions(n-a,k-1,a): yield (a,)+tail

def df(n): return prod(range(n,0,-2))
def rank(A):
    A=[list(map(F,row)) for row in A]; r=0
    for j in range(len(A[0])):
        p=next((i for i in range(r,len(A)) if A[i][j]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; a=A[r][j]; A[r]=[x/a for x in A[r]]
        for i in range(r+1,len(A)):
            a=A[i][j]; A[i]=[x-a*y for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r

def main():
    shells=[]
    for m in range(1,6):
        S=[]
        for parity in (0,1):
            for v in tuples(8,8*m,parity):
                if parity==0 and sum(v)%4: continue
                mult=128 if parity else 2**sum(x!=0 for x in v)
                oddmult=mult*(-1)**(sum(v)//2) if parity else 0
                S.append((v,mult,oddmult))
        shells.append(S)
    counts=[sum(z[1] for z in S) for S in shells]
    assert counts==[240,2160,6720,17520,30240]
    w=[16422,2254,253,21,1]
    rows=[]; bydegree={}; witness=None
    for d in range(1,8):
        patterns=[tuple(2*a for a in p) for p in partitions(d,8)]
        if d>=4: patterns += [tuple(2*a+1 for a in p) for p in partitions(d-4,8)]
        bad=0
        for p in patterns:
            odd=p[0]%2
            actual=[sum((om if odd else mult)*prod(x**a for x,a in zip(v,p)) for v,mult,om in S) for S in shells]
            radial=[F(0) if odd else F(c*(8*m)**d*prod(df(a-1) for a in p),prod(8+2*j for j in range(d))) for m,c in enumerate(counts,1)]
            delta=[a-b for a,b in zip(actual,radial)]
            value=sum(a*b for a,b in zip(w,delta))
            if d<=6: rows.append(delta); assert value==0,(p,value)
            elif value:
                bad+=1
                if witness is None: witness={'exponents':p,'weighted_doubled_coordinate_residual':str(value),'weighted_physical_residual':str(value/2**(2*d))}
        bydegree[str(2*d)]={'patterns':len(patterns),'nonradial_patterns':bad}
    assert rank(rows)==4 and rank([r[:4] for r in rows])==4
    assert witness is not None
    A=F(sum(c*m*a for c,m,a in zip(counts,range(1,6),w)),8)
    B=F(sum(c*m*m*a for c,m,a in zip(counts,range(1,6),w)),160)
    result={'shell_counts':counts,'per_vector_weights':w,'moment_checks':bydegree,'constraint_rank':rank(rows),'first_four_rank':rank([r[:4] for r in rows]),'first_anisotropy_witness':witness,'quadratic_coefficient':str(A),'quartic_coefficient_magnitude':str(B),'normalized_quartic':str(-B/A)}
    print(json.dumps(result,indent=2))
    return result

if __name__=='__main__': main()
