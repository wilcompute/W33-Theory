"""Exact joint factorization of ancestry-colored recursive-forest clocks."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import itertools as it,math,json
import numpy as np
rng=np.random.default_rng(20270104)
def full_histories(N,theta,alpha):
    h={():F(1)}
    for n in range(N):
        g=defaultdict(F)
        for H,w in h.items():
            # birth as root with color distribution
            for c,p in enumerate(alpha):
                g[H+((-1,c),)]+=w*theta*p/(n+theta)
            for i,(_,c) in enumerate(H):
                g[H+((i,c),)]+=w/(n+theta)
        h=g
    return h

def split_eval(H,theta,alpha):
    weights=[theta*a for a in alpha];counts=[0]*len(alpha);loc={};law=F(1);clocks=[F(1)]*len(alpha);cwords=[[] for _ in alpha];schedule=[]
    for n,(parent,c) in enumerate(H):
        z=counts[c];rootweight=weights[c];law*=F(z+rootweight,n+theta)
        # conditional within color: choose root with weight theta*alpha_c or each parent weight 1.
        clocks[c]*=F(rootweight if parent==-1 else 1,z+rootweight)
        if parent==-1:cwords[c].append(-1)
        else:
            assert H[parent][1]==c;cwords[c].append(loc[parent])
        loc[n]=z;counts[c]+=1;schedule.append(c)
    return law,clocks,tuple(counts),tuple(schedule),tuple(map(tuple,cwords))
def rising(a,n):
    z=F(1)
    for j in range(n):z*=a+j
    return z
def multinomial(N,R):
    z=math.factorial(N)
    for x in R:z//=math.factorial(x)
    return z
def exact():
    rows=[]
    for N,c,theta,a in [(4,2,F(1),(F(1,3),F(2,3))),(5,2,F(2),(F(1,4),F(3,4))),
                       (5,3,F(1),(F(1,3),)*3),(6,2,F(3,2),(F(1,2),)*2)]:
        D=full_histories(N,theta,a);assert sum(D.values())==1
        cnt=defaultdict(F);schedules=defaultdict(F);hist_cond={}
        for H,w in D.items():
            p,pc,R,S,HH=split_eval(H,theta,a);q=p
            for x in pc:q*=x
            assert q==w
            cnt[R]+=w;schedules[S]+=w
            hist_cond[H]=(p,pc)
        for R,p in cnt.items():
            expected=F(multinomial(N,R))*math.prod(rising(theta*x,r) for x,r in zip(a,R))/rising(theta,N)
            assert p==expected
        for S,w in schedules.items():
            R=tuple(S.count(c) for c in range(len(a)));p=math.prod(rising(theta*x,r) for x,r in zip(a,R))/rising(theta,N)
            assert p==w
        rows.append(dict(N=N,colors=c,theta=str(theta),alpha=[str(x) for x in a],micro_histories=len(D),factorization_checks=len(hist_cond),
                         interleaving_checks=len(schedules),count_vectors=len(cnt)))
    return rows
def urn():
    rows=[]
    for theta,alpha in [(1.,[.2,.8]),(2.,[.25,.75]),(1.,[1/3]*3),(3.,[.1,.2,.7])]:
      v=theta*np.array(alpha);R=np.zeros((2048,len(v)),dtype=np.int64)
      for n in range(4096):
        prob=(R+v[None,:])/(n+theta)
        cum=np.cumsum(prob,axis=1);C=np.sum(rng.random(len(R))[:,None]>cum,axis=1);R[np.arange(len(R)),np.minimum(C,len(v)-1)]+=1
        if n+1 in (32,256,4096):
            Z=R/(n+1);mean=Z.mean(0);cov=np.cov(Z,rowvar=False)
            # exact Dirichlet-multinomial fraction covariance
            a=np.array(alpha);th=(np.diag(a)-np.outer(a,a))*(n+1+theta)/((n+1)*(theta+1))
            assert np.max(abs(mean-a))<.04 and np.max(abs(cov-th))<.025
            rows.append(dict(theta=theta,alpha=alpha,N=n+1,reps=len(R),mean_fraction=mean.tolist(),cov_fraction=cov.tolist(),theory_cov_fraction=th.tolist()))
    return rows
if __name__=='__main__':
    out=dict(exact_factorization=exact(),clock_fraction=urn())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',sum(x['micro_histories'] for x in out['exact_factorization']),len(out['clock_fraction']))
