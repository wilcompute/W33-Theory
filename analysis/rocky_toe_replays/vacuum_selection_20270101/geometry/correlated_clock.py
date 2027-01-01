"""Exact hereditary and descendant causal record projections; q-binomial wait clock."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb
from functools import lru_cache
from pathlib import Path
import json,math
import numpy as np
rng=np.random.default_rng(20270103)

def induce(P,A):return tuple(sum(1<<i for i,x in enumerate(A[:j]) if (P[y]>>x)&1) for j,y in enumerate(A))
def extend(P,A):
    p=0
    for i in A:p|=P[i]|1<<i
    return P+(p,)
def opts(n,t,nonempty=False):
    ks=range(1 if nonempty else 0,min(n,len(t)-1)+1)
    Z=sum(comb(n,k)*t[k] for k in ks)
    for k in ks:
        if t[k]:
            for A in combinations(range(n),k):
                yield A,F(t[k])/Z

def direct(N,t,orig=False):
    D={(0,):F(1)} if orig else {():F(1)}
    for n in range(1 if orig else 0,N):
        E=defaultdict(F)
        for P,w in D.items():
            for A,q in opts(n,t,orig):E[extend(P,A)]+=w*q
        D=E
    return dict(D)

def projection(N,t,mode,alpha=F(1)):
    D={((0,),1):F(1)} if mode=='OR' else {((),0):F(1)}
    for n in range(1 if mode=='OR' else 0,N):
        E=defaultdict(F)
        for (P,mask),w in D.items():
            for A,q in opts(n,t):
                if mode=='OR':p=F(any(mask>>i&1 for i in A))
                else:p=F(all(mask>>i&1 for i in A)) if A else alpha
                Q=extend(P,A)
                if p:E[Q,mask|1<<n]+=w*q*p
                if p<1:E[Q,mask]+=w*q*(1-p)
        D=E
    return D

def census():
    rows=[]
    for N in (4,5,6):
      laws=[('AND',(1,1),F(1,3)),('AND',(1,2,1),F(2,5)),('AND',(1,0,1,1),F(1,2)),
            ('OR',tuple(2**k for k in range(N)),F(1)),('OR',(3,2,0),F(1)),
            ('OR',(1,2,1),F(1))]
      for mode,t,a in laws:
        D=projection(N,t,mode,a);assert sum(D.values())==1
        by=defaultdict(lambda:defaultdict(F))
        for (P,mask),w in D.items():
            A=[i for i in range(N) if mask>>i&1];Q=induce(P,A)
            by[mask][Q]+=w
        # Condition on *entire retention history*, not merely count.
        # Any exact factorization must give the same visible law at all flag masks.
        mismatch=0;max_tv=F(0);tests=0
        for mask,O in by.items():
            m=mask.bit_count();mass=sum(O.values())
            if mode=='AND':T=(a*t[0],)+t[1:];base=direct(m,T)
            elif t[-1]==0:base=direct(m,(0,1),True)
            elif len(t)==N:base=direct(m,t,True)
            else:base=direct(m,t,True) # deliberate nongeometric negative control
            actual={P:w/mass for P,w in O.items()}
            tv=sum(abs(actual.get(P,0)-base.get(P,0)) for P in set(actual)|set(base))/2
            tests+=1
            if tv:mismatch+=1;max_tv=max(max_tv,tv)
        if mode=='AND' or (mode=='OR' and t!=(1,2,1)):assert mismatch==0
        if mode=='OR' and t==(1,2,1):assert mismatch>0
        rows.append(dict(N=N,mode=mode,t=t,alpha=str(a),full_labeled_states=len(D),retention_mask_controls=tests,
                         differing_masks=mismatch,max_conditional_total_variation=str(max_tv)))
    return rows

def ratio_controls():
    # A binomial spectator transform is separable only when t_{k+1}/t_k
    # constant on positive k (allow the one-parent boundary).
    xs=[]
    for t in ((4,3,6,12,24,48,96,192),(2,5,0,0,0,0,0,0),(1,2,1,0,0,0,0,0),(2,0,3,0,0,0,0,0)):
      for h in (0,1,2,3):
        v=[sum(comb(h,j)*t[k+j] for j in range(h+1)) for k in range(1,5)]
        base=[t[k] for k in range(1,5)]
        sep=all(v[i]*base[j]==v[j]*base[i] for i in range(4) for j in range(4))
        if t[1]>0 and all(t[k+1]*t[1]==t[k]*t[2] for k in range(1,len(t)-1)):assert sep
        xs.append(dict(t=t,hidden=h,weights=v,scale_independent=sep))
    return xs

@lru_cache(None)
def qbin(n,k,q):
    if k<0 or k>n:return F(0)
    if k==0 or k==n:return F(1)
    return qbin(n-1,k-1,q)+q**k*qbin(n-1,k,q)

def q_controls():
    rows=[]
    for q in (F(1,3),F(1,2),F(2,3),F(3,4),F(4,5),F(9,10)):
      for M in (1,2,4,8,16):
        coeff=[F(1)]+[F(0)]*30;prod=F(1)
        for m in range(1,M+1):
            qm=q**m;prod*=1-qm
            # multiply series by geometric waiting distribution
            new=[F(0)]*31
            for h in range(31):
                new[h]=(1-qm)*coeff[h]+(qm*new[h-1] if h else 0)
            coeff=new
        for h,w in enumerate(coeff):assert w==prod*q**h*qbin(M+h-1,h,q)
        mean=sum(float(q**m/(1-q**m)) for m in range(1,M+1))
        var=sum(float(q**m/(1-q**m)**2) for m in range(1,M+1))
        z=float(q)**np.arange(1,M+1)
        sims=np.sum(rng.geometric(1-z[None,:],size=(4096,M))-1,axis=1)
        batch_mean=float(np.mean(sims));assert abs(batch_mean-mean)<=max(.3,6*math.sqrt(var/len(sims)))
        rows.append(dict(q=str(q),visible_increments=M,exact_pgf_coefficients_checked=len(coeff),prob_zero_hidden=str(prod) if M<=4 else float(prod),
                         probability_le_30_hidden=float(sum(coeff)),expected_hidden=mean,variance_hidden=var,simulation_mean_hidden=batch_mean))
    return rows

if __name__=='__main__':
    out=dict(exact_projection=census(),spectator_transform=ratio_controls(),q_clock=q_controls())
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',sum(x['retention_mask_controls'] for x in out['exact_projection']),sum(x['exact_pgf_coefficients_checked'] for x in out['q_clock']))
