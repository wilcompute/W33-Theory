"""Finite-arity hidden-clan controls: count-only dynamics exact from CSG subset law."""
import numpy as np,math,json
from fractions import Fraction as F
from pathlib import Path
rng=np.random.default_rng(20270105)

def Z(h,t):
    # Supports scalar or array integer h, stable for low finite arity.
    x=np.asarray(h,dtype=float);r=np.zeros_like(x)+float(t[0]);a=np.ones_like(x)
    for k,w in enumerate(t[1:],1):
        a*=np.maximum(x-k+1,0)/k
        r+=float(w)*a
    return r
def Z_exact(n,t):return sum(math.comb(n,k)*t[k] for k in range(min(n,len(t)-1)+1))

def monotone():
    rows=[]
    for t in ((1,1),(1,1,1),(2,1,3,1),(1,2,0,3),(F(1,2),F(2,3),F(1,100))):
        c=F(t[0],t[1]);tests=0
        for n in range(1,65):
            zn=Z_exact(n,t)
            for h in range(n):
                assert Z_exact(h,t)*(n+c)<=zn*(h+c)
                assert abs(float(Z_exact(h,t))-float(Z(h,t)))<1e-7
                tests+=1
        rows.append(dict(t=[str(x) for x in t],ghost=str(c),comparisons=tests))
    return rows

def descendants():
    rows=[]
    # initial two vertices: one chosen seed and one outside seed's future.
    # hidden-complement count H; next birth hidden iff every chosen parent hidden.
    for t in ((1,1),(1,1,1),(1,1,1,1),(1,1,.005),(1,1,.0001)):
      h=np.ones(256,dtype=np.int64);last=np.zeros(len(h),dtype=np.int64)
      for n in range(2,65536):
        p=Z(h,t)/Z(n,t);assert np.min(p)>=0 and np.max(p)<=1+1e-12
        u=rng.random(len(h))<p;h+=u;last[u]=n+1
        if n+1 in (64,1024,16384,65536):
            rows.append(dict(t=list(t),N=n+1,reps=len(h),mean_hidden=float(np.mean(h)),median_hidden=float(np.median(h)),
                             max_hidden=int(max(h)),mean_fraction=float(np.mean(h)/(n+1)),
                             fraction_last_hidden_below_half_cutoff=float(np.mean(last<=(n+1)/2))))
      print(t,rows[-1],flush=True)
    return rows
def mixed_colors():
    rows=[]
    # two observed root events, different ancestry colors, then t=(1,1,epsilon)
    # Each pure type has birth prob Z_pure with split empty-root weight half.
    for eps in (0.,.005,.1,1.):
        t=(1,1,eps) if eps else (1,1)
        rt=(.5,)+t[1:]
        r=np.ones(256,dtype=np.int64);b=r.copy()
        for n in range(2,65536):
            u=rng.random(len(r));pr=Z(r,rt)/Z(n,t);pb=Z(b,rt)/Z(n,t)
            assert np.max(pr+pb)<=1+1e-12
            r+=(u<pr);b+=((u>=pr)&(u<pr+pb))
            if n+1 in (64,1024,16384,65536):
                mixed=1-(r+b)/(n+1)
                rows.append(dict(epsilon=eps,N=n+1,reps=len(r),mean_red_pure=float(r.mean()),mean_blue_pure=float(b.mean()),
                                 mean_mixed_fraction=float(mixed.mean()),fraction_no_merge=float(np.mean(mixed==0))))
        if eps==0:assert np.all(r+b==65536)
        print(eps,rows[-1],flush=True)
    return rows

if __name__=='__main__':
    out=dict(supermartingale_integer_checks=monotone(),descendant_hidden=descendants(),mixed_color=mixed_colors())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',sum(x['comparisons'] for x in out['supermartingale_integer_checks']))
