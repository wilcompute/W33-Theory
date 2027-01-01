"""Exact central-rank theta law for causal stabilizer combs, with rational bounds."""
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
import json
from causal_pascal import causal_rows

def power(q,e):
    assert isinstance(e,int)
    return F(q**e) if e>=0 else F(1,q**(-e))

def product_bound(q,k):
    # prod_{i>=1}(1-r^i)>=1-r/(1-r) by union bound.
    r=F(1,q**k)
    return ((1-r)/(1-2*r))**2

def coeff(q,h):
    # B_epsilon = q^(epsilon/2) A_epsilon
    return power(q,-h*h+(h+1)//2)*(1+F(1,q))**h

def constants(q,m=16,H=6):
    t=F(1,q**4)
    @lru_cache(None)
    def Z(z,h,l):
        if z==h==l==0:return F(1)
        return ((t**(h+2*l)*Z(z-1,h,l) if z else 0)+
                (t**l*Z(z,h-1,l) if h else 0)+(Z(z,h,l-1)if l else 0))
    low=[F(0),F(0)];hi=[F(0),F(0)];zrows=[]
    err=F(1,q**(2*m))*product_bound(q,2)
    for h in range(H+1):
        zh=Z(m,h,m);a=coeff(q,h)
        assert 1<=zh<=product_bound(q,4)
        low[h%2]+=a*zh;hi[h%2]+=a*(zh+err)
        zrows.append(dict(h=h,weighted_word_sum=float(zh),certified_tail_bound=float(err)))
    tail=coeff(q,H+1)/(1-(1+F(1,q))*power(q,-2*(H+1)))*product_bound(q,4)
    hi=[x+tail for x in hi]
    return low,hi,zrows,float(tail)

def bounds_p(q,lo,hi,s,jmax=8,signed=False):
    weights=[]
    for j in range(-jmax,jmax+1):
        e=(s+j)%2
        num=-4*j*j+(5 if signed else 3)*j-e+s
        assert num%2==0
        f=power(q,num//2)
        weights.append((j,lo[e]*f,hi[e]*f))
    denlo=sum(r[1]for r in weights);denhi=sum(r[2]for r in weights)
    # j outside block: exponent bounded by -2j²+3|j|+1, use geometric tail.
    k=jmax+1
    denhi+=2*max(hi)*power(q,-2*k*k+3*k+1)/(1-power(q,-4*k+1))
    return [dict(j=j,lower=float(a/denhi),upper=float(b/denlo),width=float(b/denlo-a/denhi))for j,a,b in weights]

def main():
    out={}
    for q in (3,5,7):
        lo,hi,zrows,tail=constants(q)
        assert all(a<=b for a,b in zip(lo,hi))
        parity={}
        for s in (0,1):
            support=bounds_p(q,lo,hi,s)
            signed=bounds_p(q,lo,hi,s,signed=True)
            n=30+s;row=causal_rows(q,n)[-1];st=sum(row);ps=[row[k]*q**k for k in range(len(row))];pt=sum(ps)
            for tbl,arr,T in [(support,row,st),(signed,ps,pt)]:
                for a in tbl:
                    measured=float(F(arr[n+a['j']],T))
                    assert a['lower']-1e-12 <= measured <= a['upper']+1e-12
                    a['depth_control']=measured
            parity[str(s)]={'support':support,'signed':signed}
        # Signed rank rounding law is reflected unsigned law at opposite parity.
        for s in (0,1):
            A={x['j']:x for x in parity[str(s)]['signed']};B={x['j']:x for x in parity[str(1-s)]['support']}
            for j,a in A.items():
                if 1-j not in B:continue
                b=B[1-j]
                assert max(a['lower'],b['lower'])<=min(a['upper'],b['upper'])+1e-14
        out[str(q)]={'finite_word_controls':zrows,'h_tail_upper':tail,
          'parity_constants_B':[{ 'lower':float(lo[e]),'upper':float(hi[e]),'width':float(hi[e]-lo[e])}for e in (0,1)],
          'B_ratio_range':[float(lo[1]/hi[0]),float(hi[1]/lo[0])],
          'limiting_distributions':parity}
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
    print('q3 parity constants',out['3']['parity_constants_B'])
    for s in (0,1):
        print('q3 parity',s,[(r['j'],r['lower'],r['width'])for r in out['3']['limiting_distributions'][str(s)]['support'] if -2<=r['j']<=2])
if __name__=='__main__':main()
