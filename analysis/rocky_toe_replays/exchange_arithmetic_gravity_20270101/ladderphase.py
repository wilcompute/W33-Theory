"""Exact finite-N minimization of parallel entangled-carrier family ladder."""
from fractions import Fraction as F
from math import ceil,floor,comb
import json,itertools

def shapes(n):
    for c in range(n//3+1):
        for b in range(c,(n-c)//2+1):yield (n-b-c,b,c)
def objective(p,b):
    return sum(v*v+b*i*v for i,v in enumerate(p))
def marginal_ground(N,b):
    if b<0:
        q,r=divmod(N,3);return [tuple(q+int(i<r) for i in range(3))]
    costs=sorted((2*k+1+b*i,i,k) for i in range(3) for k in range(N))
    z=costs[N-1][0];base=[sum(c<z and i==j for c,i,k in costs) for j in range(3)]
    tied=[i for c,i,k in costs if c==z]
    p=[]
    for inds in itertools.combinations(tied,N-sum(base)):
        a=tuple(base[i]+inds.count(i) for i in range(3))
        if a[0]>=a[1]>=a[2]:p.append(a)
    return sorted(set(p))
def solve(N,x):
    b=x*(N-1)-2
    if b<0:
        q,r=divmod(N,3);return [tuple(q+int(i<r) for i in range(3))]
    return marginal_ground(N,b)
def strict_count(b,scale):
    return max(0,ceil(b/scale))
def nonstrict_count(b,scale):
    return max(0,floor(b/scale)+1)
def family_bound(N,x,p):
    b=x*(N-1)-2;a,k,c=p
    vals=[]
    if c==0 and k>0 and a-k>=2:
        for q in [(a-1,k+1,0),(a+1,k-1,0)]:
            df=objective(q,b)-objective(p,b)
            assert df>=0; vals.append(df)
        assert sum(vals)==4 and any(z>0 for z in vals)
        return min(v for v in vals if v>0)/F(N*(N-1))
    return None

def main():
    checks=0;strict_checks=0
    for N in range(2,61):
        for x in [F(k,20) for k in range(0,51)]+[F(2*N,N-1),F(2,3),F(2)]:
            b=x*(N-1)-2;g=solve(N,x)
            val=min(objective(p,b) for p in shapes(N))
            truth=[p for p in shapes(N) if objective(p,b)==val]
            assert sorted(truth)==g,(N,x,b,g,truth)
            checks+=1
            if b>0:
                # Excluding third family: count costs in first two lists
                # strictly below / at first cost of family 2.
                nb=strict_count(b,1)+strict_count(b,2)
                ne=nonstrict_count(b,1)+nonstrict_count(b,2)
                assert all(p[2]==0 for p in g)==(nb>=N)
                assert any(p[2]==0 for p in g)==(ne>=N)
                # Strict one-family threshold.
                assert all(p[1]==0 for p in g)==(b>2*N-2)
                strict_checks+=1
    rows=[]
    for N in (10,20,60,100,256,1000,10000):
        # Critical b is on integer grid (third marginal intersects first two).
        # first b with nonstrict capacity >=N; exact tie at b=threshold.
        bc=next(F(j) for j in range(2*N) if nonstrict_count(F(j),1)+nonstrict_count(F(j),2)>=N)
        assert nonstrict_count(bc-F(1,100),1)+nonstrict_count(bc-F(1,100),2)<N
        below=F(bc+2,N-1)
        upper=F(2*N,N-1)
        pars=[]
        for x in (F(3,4),F(1),F(10,9),F(3,2),F(255*2,257)):
            g=solve(N,x);p=g[0];q=family_bound(N,x,p)
            pars.append(dict(x=str(x),occupations=list(p),ground_shape_count=len(g),gap_upper=(float(q) if q is not None else None),extensive_gap_upper=(float(N*q) if q is not None else None)))
        rows.append(dict(N=N,lower_critical_price=str(below),upper_critical_price=str(upper),lower=float(below),upper=float(upper),tests=pars))
    return dict(exact_shape_checks=checks,strict_threshold_checks=strict_checks,rows=rows)
if __name__=='__main__':print(json.dumps(main(),indent=2))
