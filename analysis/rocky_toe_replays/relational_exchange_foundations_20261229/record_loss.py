"""Common-before-broadcast vs independent-after-broadcast record loss.
Replays causal-order statistic and exact binomial Bayes classification comparator.
"""
import numpy as np, json, math
from scipy.stats import binom
rng=np.random.default_rng(20261229)
# Pairwise directed statistic at independent p=1/2:
# S=|A observed|-2|A∩B observed|. A has n marks, either all shared or one unique.
def bayes(n,r):
    # X=Bin(2nr,.5)-nr; Y=Bin(r(2n-1),.5)-r(n-1).
    N0=2*n*r;N1=(2*n-1)*r
    # Truncated tails <1e-27 via 12 standard deviations.
    lo=int(max(-n*r,min(-12*np.sqrt(N0)/2,r/2-12*np.sqrt(N1)/2)))-2
    hi=int(min(n*r,max(12*np.sqrt(N0)/2,r/2+12*np.sqrt(N1)/2)))+2
    x=np.arange(lo,hi+1)
    a=binom.pmf(x+n*r,N0,.5);b=binom.pmf(x+(n-1)*r,N1,.5)
    assert abs(a.sum()-1)<1e-9 and abs(b.sum()-1)<1e-9
    return float(np.minimum(a,b).sum()/2)
errors=[{'past_size':n,'copies':r,'pair_statistic_bayes_error':bayes(n,r),'common_mark_witness_failure':2.**-r} for n in [10,100,500,2000] for r in [1,4,16,64,256,1024,4096]]
# Random 1+1 causal diamonds; inclusive causal past. Time ordered by sorted t.
# Every event has its own distinct orthogonal classical label.
m=96; trials=128; result=[]
for r in [1,2,4,8,16]:
    total=0;exact=0;reverse=0;false=0;miss=0; independent_exact=0;ind_false=0;ind_miss=0;ind_reverse=0
    for _ in range(trials):
        t=np.sort(rng.uniform(0,1,m));x=rng.uniform(-.5,.5,m)
        dt=t[:,None]-t[None,:]
        P=(dt>=np.abs(x[:,None]-x[None,:]))
        truth=P.T.copy(); np.fill_diagonal(truth,False) # a≺b
        # prebroadcast global erasure shared by all recipients
        keep=rng.random(m)>2.**-r
        A=(P&keep).astype(np.int16)
        C=A@A.T; sizes=C.diagonal()
        verdict=(C==sizes[:,None])&(sizes[:,None]<sizes[None,:])
        assert not np.any(verdict&truth.T)
        exact+=int(np.array_equal(verdict,truth));reverse+=int(np.count_nonzero(verdict&truth.T))
        false+=int(np.count_nonzero(verdict&~truth));miss+=int(np.count_nonzero(truth&~verdict))
        if keep.all():assert np.array_equal(verdict,truth)
        # independent capture of each mark-copy at each destination; pairwise statistic
        B=(np.repeat(P,r,axis=1)&(rng.random((m,m*r))<.5)).astype(np.int16)
        C=B.astype(np.int32)@B.astype(np.int32).T;sizes=C.diagonal()
        # Threshold r/4 distinguishes the expected shift r/2 for one unique mark.
        # To avoid reverse claims use size ordering as extra orientation check.
        verdict2=((sizes[:,None]-2*C)<r/4)&(sizes[:,None]<sizes[None,:])
        independent_exact+=int(np.array_equal(verdict2,truth));ind_false+=int(np.count_nonzero(verdict2&~truth));ind_miss+=int(np.count_nonzero(truth&~verdict2));ind_reverse+=int(np.count_nonzero(verdict2&truth.T))
        total+=m*(m-1)
    result.append(dict(copies=r,worlds=trials,common_exact_worlds=exact,common_false_rate=false/total,common_miss_rate=miss/total,common_reversed=reverse,independent_exact_worlds=independent_exact,independent_false_rate=ind_false/total,independent_miss_rate=ind_miss/total,independent_reversed=ind_reverse,sufficient_all_mark_probability=(1-2.**-r)**m))
print(json.dumps({'pair_statistic':errors,'random_1_plus_1':result,'worst_case_500_events_r20_all_survive':(1-2.**-20)**500},indent=2))
