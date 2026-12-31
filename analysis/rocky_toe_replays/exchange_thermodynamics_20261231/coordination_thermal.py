#!/usr/bin/env python3
"""Exact vacancy content multiplicities, annealed candidate entropy and fixed-temperature obstruction."""
import math,json
from pathlib import Path
from collections import Counter
import numpy as np
from scipy.special import logsumexp,gammaln
from scipy.stats import binom
from scipy.linalg import eigh
from itertools import product
def parts(n,d,top=None):
    if n==0:yield ();return
    if d==0:return
    if top is None:top=n
    for a in range(min(n,top),max(0,(n+d-1)//d-1),-1):
        for p in parts(n-a,d-1,a):yield (a,)+p
def dims(p,d):
    # hook-length for symmetric group, Weyl dimension for GL(d)
    den=1
    for i,l in enumerate(p):
        for j in range(l):den*=l-j+sum(q>j for q in p[i+1:])
    f=math.factorial(sum(p))//den
    p=p+(0,)*(d-len(p))
    num=den=1
    for i in range(d):
        for j in range(i+1,d):num*=p[i]-p[j]+j-i;den*=j-i
    assert num%den==0
    return f,num//den
def dimS(p):
    den=1
    for i,l in enumerate(p):
        for j in range(l):den*=l-j+sum(q>j for q in p[i+1:])
    return math.factorial(sum(p))//den
def spec(m,d):
    out=Counter()
    for p in parts(m-1,d):
        _,g=dims(p,d)
        for i in range(len(p)+1):
            if i and i<len(p) and p[i]==p[i-1]:continue
            q=list(p)+([0] if i==len(p) else [])
            a=q[i]-i;q[i]+=1;out[a]+=g*dimS(tuple(q))
    dim=m*d**(m-1)
    assert sum(out.values())==dim
    assert sum(k*v for k,v in out.items())==0
    assert sum(k*k*v for k,v in out.items())==(m-1)*dim
    assert min(out)==-min(d,m-1) and max(out)==m-1
    return out
def lognorm(s,d,m,beta):
    vals=[math.log(c)-beta*k/d for k,c in s.items()]
    z=logsumexp(vals)-math.log(m)-(m-1)*math.log(d)
    assert -1e-10<=z<=beta+1e-10
    return float(z)
# finite dimension exact spectrum, independent dense checks
spectra={}
for d in (2,3,4):
    for m in range(1,51 if d<=3 else 22):
        s=spec(m,d);spectra[d,m]=s
        if m*d**(m-1)<=500:
            states=[]
            for hole in range(m):
                for a in product(range(d),repeat=m-1):
                    z=list(a);z.insert(hole,d);states.append(tuple(z))
            ix={z:i for i,z in enumerate(states)}
            h=np.zeros((len(states),len(states)))
            for i,z in enumerate(states):
                j=z.index(d)
                for k in range(m):
                    if k==j:continue
                    v=list(z);v[j],v[k]=v[k],v[j];h[i,ix[tuple(v)]]=1
            e=eigh(h,eigvals_only=True)
            assert np.max(abs(e-np.array(sorted(k for k,v in s.items() for _ in range(v)))))<1e-10
def prob(M,d,beta,c):
    m=np.arange(1,M+1)
    lz=np.array([lognorm(spectra[d,int(k)],d,int(k),beta) for k in m])
    p=1/(1+math.exp(beta*c))
    # spectators d^(M-m) retained; selector active inside chosen subset m
    ref=binom.pmf(m-1,M-1,p) # exact size biased binomial
    a=np.log(ref)+lz;a-=logsumexp(a);w=np.exp(a)
    assert np.all(w+1e-14>=math.exp(-beta)*ref)
    assert np.all(w<=math.exp(beta)*ref+1e-14)
    return dict(M=M,d=d,beta=beta,c=c,mean=float(w@m),mode=int(m[np.argmax(w)]),peak_probability=float(max(w)),prob_m_d_plus_1=float(w[d]) if M>d else 0,reference_mean=1+(M-1)*p,free_energy_quantum_factor=float(logsumexp(np.log(ref)+lz)))
rows=[]
for d in [2,3]:
    for M in [8,16,32,50]:
        for beta in [1,3,10,30,80]:
            rows.append(prob(M,d,beta,.2))
# scaling cost required for finite size-biased binomial: c=(log M+s)/beta
# analytic bound tails holds even where full content enumeration prohibitive.
scaling=[]
for M in [50,1000,1000000]:
    beta=3.;s=0.7;c=(math.log(M)+s)/beta;p=1/(1+math.exp(beta*c))
    scaling.append(dict(M=M,beta=beta,c=c,reference_mean=1+(M-1)*p,markov_tail_bound_at_20=min(1,math.exp(beta)*binom.sf(18,M-1,p))))
# thermal lower bound on true mean for fixed c via concentration, not weak pointwise mean estimate
large=[]
for M in [100,1000,10000]:
    beta=3.;c=.2;p=1/(1+math.exp(beta*c));lo=math.ceil(1+(M-1)*p/2)
    q=(lo-2)/(M-1)
    KL=q*math.log(q/p)+(1-q)*math.log((1-q)/(1-p))
    log_upper=min(0.,beta-(M-1)*KL)
    large.append(dict(M=M,ref_mean=1+(M-1)*p,lower_threshold=lo,log10_prob_below_bound=log_upper/math.log(10)))
out=dict(exact_spectrum_count=len(spectra),thermal=rows,scaled_cost=scaling,large_bound=large)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
