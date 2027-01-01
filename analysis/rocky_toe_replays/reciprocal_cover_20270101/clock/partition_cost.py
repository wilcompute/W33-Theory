"""Weighted exchange-time partition law, capped memory, and explicit asymptotics."""
from pathlib import Path
from fractions import Fraction
from collections import defaultdict
from functools import lru_cache
import math, json
P=Path(__file__).resolve().parent

@lru_cache(None)
def gaussian(n,k,q):
    if k<0 or k>n:return Fraction(0)
    if k==0 or k==n:return Fraction(1)
    return gaussian(n-1,k-1,q)+q**k*gaussian(n-1,k,q)

def joints(M,hmax,wmax,cap=None):
    d={(0,0):1}
    for m in range(1,M+1):
        e=defaultdict(int)
        for (h,w),v in d.items():
            r=min(hmax-h,(wmax-w)//m)
            if cap is not None:r=min(r,cap)
            for k in range(r+1): e[h+k,w+m*k]+=v
        d=dict(e)
    return d

def weights_by_size(M,W,cap=None):
    # independent generating-function DP without h index.
    row=[1]+[0]*W
    for m in range(1,M+1):
        old=row
        row=[sum(old[k-r*m] for r in range(min(k//m,cap) +1 if cap is not None else k//m+1)) for k in range(W+1)]
    return row

def exact():
    checks=0;coeff_checks=0;cap_checks=0
    for M in (1,2,3,5,8,12,32):
        hmax=12; wmax=M*hmax
        ud=joints(M,hmax,wmax)
        for q in [Fraction(1,5),Fraction(1,3),Fraction(1,2),Fraction(2,3),Fraction(4,5)]:
            for h in range(hmax+1):
                s=sum(n*q**w for (hh,w),n in ud.items() if hh==h)
                assert s==q**h*gaussian(M+h-1,h,q)
                checks+=1
        for cap in (1,2,3,None):
            W=36
            d=joints(M,W,W,cap)
            a=weights_by_size(M,W,cap)
            for w in range(W+1):
                assert sum(n for (h,ww),n in d.items() if ww==w)==a[w]
                coeff_checks+=1
            if cap is not None:
                for q in [Fraction(1,3),Fraction(1,2),Fraction(2,3)]:
                    # evaluate complete finite product, not truncation
                    d=joints(M,cap*M,cap*M*(M+1)//2,cap)
                    z=sum(n*q**w for (h,w),n in d.items())
                    product=math.prod((1-q**((cap+1)*m))/(1-q**m) for m in range(1,M+1))
                    assert z==product; cap_checks+=1
    W=80
    # Euler distinct=odd-part partition identity, coefficients from independent loops.
    distinct=weights_by_size(W,W,1)
    odd=[1]+[0]*W
    for m in range(1,W+1,2):
        for k in range(m,W+1):odd[k]+=odd[k-m]
    assert distinct==odd
    ordinary=weights_by_size(12,20)
    return dict(gaussian_comparisons=checks,weighted_coefficient_comparisons=coeff_checks,
                capped_product_comparisons=cap_checks,euler_distinct_odd_comparisons=len(distinct),
                ordinary_partition_coefficients_through20_forM12=ordinary,
                distinct_coefficients_through20=distinct[:21])

def stats():
    rows=[]
    lim=math.pi**2/6
    for eps in (.5,.2,.1,.05,.02,.01,.005,.002):
        N=math.ceil(45/eps)
        lz=mean=var=meanH=0.
        for m in range(1,N+1):
            x=eps*m;r=math.exp(-x);den=-math.expm1(-x)
            lz-=math.log(den)
            mean+=m*r/den
            var+=m*m*r/den**2
            meanH+=r/den
        capped=[]
        for r in (1,2,4,8):
            lzc=lz+sum(math.log(-math.expm1(-eps*(r+1)*m)) for m in range(1,N+1))
            log_success=lzc-lz
            asym=lim*r/(r+1)
            capped.append(dict(cap=r,scaled_logZ=eps*lzc,predicted_limit=asym,
                               scaled_log_overflow_free=eps*log_success,
                               predicted_log_overflow_free_limit=-lim/(r+1)))
        Hs=lz+eps*mean
        rows.append(dict(epsilon=eps,terms=N,scaled_logZ=eps*lz,scaled_meanW=eps**2*mean,
                         scaled_varW=eps**3*var,scaled_entropy=eps*Hs,meanH=meanH,
                         scaled_meanH_over_log=eps*meanH/math.log(1/eps),
                         caps=capped))
    q=rows[-1]
    assert abs(q['scaled_logZ']-lim)<.01
    assert abs(q['scaled_meanW']-lim)<.003
    assert abs(q['scaled_varW']-2*lim)<.004
    assert abs(q['scaled_entropy']-2*lim)<.01
    for c in q['caps']:
        assert abs(c['scaled_logZ']-c['predicted_limit'])<.01
        assert abs(c['scaled_log_overflow_free']-c['predicted_log_overflow_free_limit'])<.01
    return dict(basel_limit=lim,variance_entropy_limit=2*lim,rows=rows)

def tails():
    out=[]
    for q in (.2,.5,.8):
        for M in (4,10,50):
            for cap in (1,3,8):
                l=math.fsum(math.log1p(-q**((cap+1)*m)) for m in range(1,M+1))
                actual=-math.expm1(l)
                bound=q**(cap+1)*(1-q**((cap+1)*M))/(1-q**(cap+1))
                assert 0<=actual<=bound+1e-14
                out.append(dict(q=q,M=M,cap=cap,overflow=actual,union_bound=bound))
    return out

def main():
    out=dict(exact=exact(),asymptotics=stats(),overflow=tails())
    (P/'partition_cost.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(exact=out['exact'],last=out['asymptotics']['rows'][-1]),indent=2))
if __name__=='__main__':main()
