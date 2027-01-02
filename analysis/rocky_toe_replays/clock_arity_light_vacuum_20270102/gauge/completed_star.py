"""Exact fourth-order coordination completion, alternating paired native gaps."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from math import comb
import itertools as it,json,random

def control(b,n,completed,seed):
    rng=random.Random(seed);z=6;d=3;plus=d+n-b
    # central orbital then each first leaf (+,-), then 5 distinct stubs per first leaf.
    a=1;first=[];second=[]
    for i in range(z):first.append((a,a+1));a+=2
    for i in range(z):
        q=[]
        for j in range(z-1):q.append((a,a+1));a+=2
        second.append(q)
    f0=sum(1<<i for i in rng.sample(range(z),plus))
    # reference flux bit1 outward; each first mediator has divergence zero
    for i in range(z):
        # outward to center is 1-f0_i; choose 3 minus that for stubs
        p=d-(1-(f0>>i&1))
        for j in rng.sample(range(z-1),p):f0|=1<<(z+i*(z-1)+j)
    orbitals=[x for x in first]+[x for q in second for x in q]
    ref=n+sum(1<<x[1]for x in orbitals)
    dp,dm=(16,12)if b==0 else (12,16)
    gplus={x[0]:dp for x in first};gminus={x[1]:dm for x in first}
    for x in second:
        for u,v in x:gplus[u]=dm;gminus[v]=dp
    def gap(s):return sum(w*(s>>i&1)for i,w in gplus.items())+sum(w*(1-(s>>i&1))for i,w in gminus.items())
    hops=[]
    # (u,v,k) physical oriented link u→v, charge raising E if destination u
    for i,(p,m) in enumerate(first):hops.extend(((0,p,i),(0,m,i)))
    for i,(p,m) in enumerate(first):
        for j,(q,r) in enumerate(second[i]):
            if completed or j==0:hops.extend(((p,q,z+i*(z-1)+j),(m,r,z+i*(z-1)+j)))
    def V(st):
        s,f=st;out={}
        for u,v,k in hops:
            a,b=(u,v)if not(f>>k&1)else(v,u)
            if not(s>>b&1) or s>>a&1:continue
            sign=(-1)**((s&((1<<b)-1)).bit_count());dst=s^(1<<b)
            sign*=(-1)**((dst&((1<<a)-1)).bit_count());dst^=1<<a
            st2=(dst,f^(1<<k));out[st2]=out.get(st2,0)-sign
        return out
    g=(ref,f0);one=V(g);assert len(one)==(3+b if n==0 else 4-b)
    u={s:F(w,gap(s[0]))for s,w in one.items()}
    e2=-sum(F(w*w,gap(s[0]))for s,w in one.items());v=defaultdict(F)
    for s,w in u.items():
        for t,x in V(s).items():v[t]+=w*x
    v.pop(g)
    e4=-sum(w*w/gap(s[0])for s,w in v.items()if w)+sum(w*w for w in u.values())*(-e2)
    assert e2==-F(1,4)
    if completed:assert e4==-F(3,1792)
    return e2,e4,len(one),len(v)

def main():
    rows=[]
    for b,n,c in it.product((0,1),(0,1),(True,False)):
        vals=[control(b,n,c,i)for i in range(100)]
        rows.append(dict(b=b,n=n,completed_coordination=c,tested_flux_patterns=len(vals),E2=str(vals[0][0]),distinct_E4=sorted(set(str(v[1])for v in vals)),twohop_counts=sorted(set(v[3]for v in vals))))
    # Heavy prior exact coefficients; use zero total charge, linear term drops.
    h0,h1,hm=F(33,672280),F(1,16807),-F(879,9411920)
    heavy=(h0+h1-2*hm)/2
    A=F(28);w=F(12,7)
    def mixed(k):
        delta=F(4*k)
        ca=w*(1/(delta*A*A)+1/(delta*A*(delta+A)));cb=-w/(A*A*(delta+A))
        return k*ca+(6-k)*cb
    mixed_charge=mixed(4)-mixed(3);mu=heavy+mixed_charge;ring=F(33,470596)
    out=dict(scope='Exact fourth-order local light coordination completion on tree of mediator orbitals; heavy/mixed from prior independent native coefficient identities.',controls=rows,heavy_charge_cost=str(heavy),mixed_charge_cost=str(mixed_charge),combined_charge_cost=str(mu),charge_cost_over_heavy_ring=str(mu/ring),coarse_path5_leading_hop='-2/(12*16)^2 t^5/J^4',coarse_speed_to_ring_per_epsilon=float(10*F(2,(12*16)**2)/ring))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS coordination completion',[(r['completed_coordination'],r['b'],r['n'],r['distinct_E4'])for r in rows],mu/ring)
if __name__=='__main__':main()
