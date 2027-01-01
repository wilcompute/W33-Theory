"""Exact all-even-cycle staggered virtual coefficients, frozen-ring comparison."""
from fractions import Fraction as F
from math import comb,sqrt,cos,pi
from functools import lru_cache
from pathlib import Path
import json

def histories(m):
    full=(1<<(2*m))-1
    edges=[(i,(i+1)%(2*m)) for i in range(2*m)]
    # even sites initially occupied; edge i transports i -> i+1
    start=sum(1<<i for i in range(0,2*m,2))
    @lru_cache(None)
    def f(used):
        if used==full:return F(1)
        n=start
        for j,(u,v) in enumerate(edges):
            if (used>>j)&1:n^=(1<<u)|(1<<v)
        gap=(n&~start).bit_count()
        assert used==0 or gap>0
        ans=F(0)
        for j,(u,v) in enumerate(edges):
            if (used>>j)&1 or not((n>>u)&1)or ((n>>v)&1):continue
            ans+=f(used|(1<<j))
        return ans/gap if used else ans
    result=f(0)
    assert result==comb(2*m-2,m-1)
    # An independent integer signed CAR history recurrence.
    @lru_cache(None)
    def signed(used):
        if used==full:return F(1)
        n=start
        for j,(u,v) in enumerate(edges):
            if used>>j&1:n^=(1<<u)|(1<<v)
        gap=(n&~start).bit_count();ans=F(0)
        for j,(u,v) in enumerate(edges):
            if used>>j&1 or not(n>>u&1) or n>>v&1:continue
            # number of intervening occupied sites between u,v gives CAR sign
            lo,hi=min(u,v),max(u,v)
            sigma=(-1)**((n&((1<<hi)-(1<<(lo+1)))).bit_count())
            ans+=(-sigma)*signed(used|(1<<j))
        return -ans/gap if used else ans
    coeff=signed(0)
    assert coeff==(-1)**m*result
    # Independent legal-poset ideal count: transfer matrix [[1,1],[1,2]]
    a,b,c,d=1,0,0,1
    for _ in range(m):a,b,c,d=a+b,a+2*b,c+d,c+2*d
    lucas0,lucas1=2,1
    for _ in range(2*m):lucas0,lucas1=lucas1,lucas0+lucas1
    count=f.cache_info().currsize
    assert count==a+d==lucas0
    return dict(cycle_length=2*m,coefficient=int(coeff),history_subsets=count,even_lucas=lucas0,transfer_trace=a+d)

def energy(m,d,h,phi):
    return -sum(sqrt((d/2)**2+2*h*h+2*h*h*cos((2*pi*k+phi)/m)) for k in range(m))

def bound(m,d,h):
    C=((d/2)**2+2*h*h+sqrt((d/2)**4+4*(d/2)**2*h*h))/2
    r=h*h/C
    return 4*m*sqrt(C)*(2-sqrt(1-r*r))*r**m/(1-r**m),r

def main():
    exact=[histories(m)for m in range(2,13)]
    frozen=[]
    for m in (2,4,8,16,32,64,128):
        for h in (.1,.3,.5,1.,2.,5.):
            B,r=bound(m,1,h);base=energy(m,1,h,0)
            shift=max(abs(energy(m,1,h,2*pi*j/48)-base)for j in range(48))
            assert shift<=B+1e-11
            frozen.append(dict(cycle_length=2*m,t_over_delta=h,r=r,bound_over_delta=B,largest_sampled_shift_over_delta=shift,precision_limited=shift<1e-11))
    # Leading static coefficients verified at small cycles without cancellation
    leading=[]
    for m in (2,3,4):
        for h in (.03,.06,.10):
            C=(energy(m,1,h,0)-energy(m,1,h,pi))/4/h**(2*m)
            leading.append(dict(m=m,t_over_delta=h,coefficient=C,leading=(-1)**m*comb(2*m-2,m-1)))
    out=dict(exact_histories=exact,frozen_all_coupling_bounds=frozen,leading_controls=leading)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS even cycle histories',[(r['cycle_length'],r['coefficient'],r['history_subsets'])for r in exact])
if __name__=='__main__':main()
