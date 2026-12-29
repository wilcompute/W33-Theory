"""Exact 1+1 Poisson causal link record process, Foata map, and Hultman bridge.
Run python causal_link_stirling.py.  scipy/numpy.
"""
import numpy as np, math, json, itertools
from scipy.special import exp1
from scipy.stats import poisson
rng=np.random.default_rng(20261229)
def genus(p):
    r=len(p);m=2*r; w=list(p)+list(range(-r,0)); par=list(range(m))
    def find(x):
        while par[x]!=x:par[x]=par[par[x]];x=par[x]
        return x
    def join(x,y):par[find(x)]=find(y)
    for t in range(r):
        s=w.index(-w[t]);join(t,(s+1)%m);join((t+1)%m,s)
    v=len({find(i) for i in range(m)})
    assert (r+1-v)%2==0
    return (r+1-v)//2
census=[];checks=0;polygon_checks=0
for n in range(3,10):
    counts=[0]*(n+1); seen=set()
    for p in itertools.permutations(range(1,n+1)):
        # Foata-type map: split permutation at record minima, then each block is a cycle.
        lows=[];lo=n+1
        for i,v in enumerate(p):
            if v<lo:lows.append(i);lo=v
        cuts=lows+[n]; q=[0]*n
        for i,j in zip(cuts,cuts[1:]):
            block=p[i:j]
            for a,b in zip(block,block[1:]+block[:1]):q[a-1]=b
        # Reverse by writing cycles with minimum first and sorting descending.
        seen.add(tuple(q))
        counts[len(lows)]+=1;checks+=1
    assert len(seen)==math.factorial(n)
    r=n-2;hist=[0]*(r//2+1)
    for p in itertools.permutations(range(1,r+1)):
        hist[genus(p)]+=1;polygon_checks+=1
    for g,k in enumerate(hist):
        v=n-1-2*g
        assert 2*counts[v]==k*n*(n-1)
    par=sum(counts[v] for v in range(n+1) if (n-v)%2==1)
    assert par*2==math.factorial(n)
    lam=sum(k/(64**g) for g,k in enumerate(hist))/math.factorial(r)
    via_links=sum(counts[v]*8.**(v-n+1) for v in range(n+1) if (n-v)%2==1)/par
    assert abs(lam-via_links)<1e-15
    census.append(dict(n=n,conditional_link_counts=counts,anchored_genus_counts=hist,lambda_mean=lam))
# Exact efficient frontier sampling: for Poisson points intensity a in the unit square,
# current record height v, next occupied vertical strip has exp(rate a v) width,
# record height uniform in [0,v]. All nonrecord points can be integrated out.
def frontier(a,ns):
    u=np.zeros(ns);v=np.ones(ns);alive=np.ones(ns,bool);cnt=np.zeros(ns,int)
    near=np.zeros(ns,int);hist=np.zeros((ns,10),int);n_s_out=np.zeros(ns,int);radii=[];zsum=0
    while alive.any():
        i=np.flatnonzero(alive)
        u[i]+=rng.exponential(size=len(i))/(a*v[i]);alive[i]=u[i]<=1
        i=np.flatnonzero(alive)
        v[i]*=rng.random(len(i));cnt[i]+=1
        eta=.5*np.log(u[i]/v[i]);z=a*u[i]*v[i]
        xi=2*eta/np.log(a)
        near[i]+=np.abs(eta)<=1
        k=np.floor((np.clip(xi,-1,1-1e-14)+1)*5).astype(int)
        hist[i,k]+=1
        zsum+=z.sum();n_s_out[i]+=(np.abs(xi)>1)
    nz=cnt>0
    return dict(a=a,trials=ns,mean=float(cnt.mean()),variance=float(cnt.var()),theory_mean=float(np.log(a)+np.euler_gamma+exp1(a)),
                cap_4_pass=float(np.mean(cnt<=4)),cap_16_pass=float(np.mean(cnt<=16)),
                uniform_link_fixed_rapidity_probability=float(np.mean(near[nz]/cnt[nz])),
                scaled_rapidity_hist=np.mean(hist[nz]/cnt[nz,None],axis=0).tolist(),
                outside_scaled_range=float(np.mean(n_s_out[nz]/cnt[nz])),intensity_mean_z=float(zsum/cnt.sum()))
rows=[frontier(a,16384) for a in [10,100,1e4,1e8,1e16,1e32]]
for x in rows:
    assert abs(x['mean']-x['theory_mean'])<5*np.sqrt(x['variance']/x['trials'])+.02
# Cross-check actual Poisson point clouds against frontier sampler at manageable size.
raw=[]
for a in [10,100,1000]:
    cc=[]
    for _ in range(4096):
        N=rng.poisson(a);p=rng.random((N,2));y=p[np.argsort(p[:,0]),1] if N else []
        lo=1.;c=0
        for w in y:
            if w<lo:c+=1;lo=w
        cc.append(c)
    m=np.mean(cc);theory=np.log(a)+np.euler_gamma+exp1(a)
    assert abs(m-theory)<5*np.std(cc)/np.sqrt(len(cc))+.02
    raw.append(dict(a=a,trials=len(cc),mean=float(m),variance=float(np.var(cc)),expected=theory))
print(json.dumps(dict(permutation_checks=checks,polygon_checks=polygon_checks,census=census,frontier=rows,raw_point_clouds=raw),indent=2))
