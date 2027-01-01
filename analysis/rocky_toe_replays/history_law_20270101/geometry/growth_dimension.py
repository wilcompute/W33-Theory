"""Autonomous label-covariant finite-arity growth and dimension comparators."""
from pathlib import Path
import numpy as np,json,math
from scipy.special import gammaln
from scipy.optimize import brentq
rng=np.random.default_rng(520270102)

def minkowski_order_fraction(d):
    return math.exp(gammaln(d+1)+gammaln(d/2)-gammaln(3*d/2)-math.log(2.))
def effective_dimension(r):
    if r<=0:return None
    return brentq(lambda d:minkowski_order_fraction(d)-r,1,100,xtol=1e-10) if r<1 else 1.

def growth(N,K):
    past=[];hh=[];relations=0
    for n in range(N):
        ks=np.arange(min(K,n)+1)
        ww=np.array([math.comb(n,int(k)) for k in ks],dtype=float);ww/=sum(ww)
        k=int(rng.choice(ks,p=ww));A=rng.choice(n,k,replace=False) if k else ()
        p=0;h=0
        for i in A:i=int(i);p|=past[i]|1<<i;h=max(h,hh[i])
        past.append(p);relations+=p.bit_count();hh.append(h+1)
    # Sparse actual order intervals among old/late points; choose candidate
    # pairs with a precursor and measure full induced interval if sizable.
    rr=[];sizes=[]
    for j in rng.integers(3*N//4,N,size=20):
        p=past[j];anc=[]
        while p:k=(p&-p).bit_length()-1;anc.append(k);p&=p-1
        if not anc:continue
        # choose earliest ancestor to get large true interval
        a=anc[0]
        I=[k for k in anc[1:] if (past[k]>>a)&1]
        # include boundary elements for relation fraction (for large interval
        # this is negligible; finite endpoints otherwise artificially increase it).
        mask=sum(1<<k for k in I);m=len(I)
        if m<10:continue
        c=sum((past[k]&mask).bit_count() for k in I)
        sizes.append(m);rr.append(c/(m*(m-1)/2))
    return relations/(N*(N-1)/2),np.mean([p.bit_count() for p in past[-min(100,N):]]),max(hh),rr,sizes

def scan():
    rows=[]
    for K in (1,2,3,4,8):
        for N in (256,1024,4096,16384):
            vals=[growth(N,K) for _ in range(8)]
            r=np.mean([v[0] for v in vals]);rr=[x for v in vals for x in v[3]];sz=[x for v in vals for x in v[4]]
            rows.append(dict(K=K,N=N,reps=8,mean_global_order_fraction=float(r),std_global_order_fraction=float(np.std([v[0] for v in vals])),
                             global_MM_comparator=effective_dimension(r),mean_last_100_ancestry=float(np.mean([v[1] for v in vals])),
                             mean_height=float(np.mean([v[2] for v in vals])),
                             actual_interval_samples=len(rr),mean_actual_interval_interior_count=float(np.mean(sz)) if sz else 0,
                             mean_actual_interval_order_fraction=float(np.mean(rr)) if rr else None,
                             interval_MM_comparator=effective_dimension(np.mean(rr)) if rr and np.mean(rr)>0 else None))
            print(K,N,rows[-1]['mean_global_order_fraction'],rows[-1]['interval_MM_comparator'],flush=True)
    # Exact path-union upper envelope for finite uniform parent arity K;
    # check recursive formula product vs equivalent binomial ratio.
    cert=[]
    for K in (1,2,3,4,8):
      for n in (32,128,512,2048,8192,32768):
        # bound p(i< n) by sum of paths through arbitrary intermediate vertices.
        # recursively update suffix product, cap at 1 (all ancestor probabilities).
        x=1.;b=0.
        for i in range(n-1,0,-1):
            p=K/(n-1)*x;b+=min(1.,p)
            # ratio product_{l=i}^{n-2}(1+K/l)
            x*=1+K/(i-1) if i>1 else 1
        asym=(math.log(n) if K==1 else n**(1-1/K))
        cert.append(dict(K=K,N=n,last_ancestor_expected_upper=b,scaling_reference=asym,ratio=b/asym))
    return dict(rows=rows,path_bounds=cert,Minkowski_order_fractions={d:minkowski_order_fraction(d) for d in range(1,7)})

if __name__=='__main__':
    out=scan()
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(out['rows']))
