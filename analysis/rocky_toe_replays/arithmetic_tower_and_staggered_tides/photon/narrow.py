#!/usr/bin/env python3
"""Fixed narrow-band real-world statistical analysis, independent chains only."""
import argparse
from pathlib import Path
import numpy as np
from scipy import stats
from scipy.optimize import brentq

P=argparse.ArgumentParser()
P.add_argument("raw",type=Path)
P.add_argument("--earlier",type=Path,help="Earlier independent 500-warmup tail-5.6 blocks; diagnostic only")
args=P.parse_args()
alpha=.05
a,b=1.15,1.65
idx=[0,1,5]
labels=["EE","EB","BB"]
coef=np.array([a*b,-(a+b),1.])
assert np.allclose(coef,[1.8975,-2.8,1.],rtol=0,atol=1e-14)
h=(b-a)**2/4

def read(root,news):
    paths=sorted(root.glob("*.log"))
    if news: assert [int(p.stem) for p in paths]==list(range(75610,75622))
    raw=[]
    for f in paths:
        line=f.open().readline().split()
        meta={k:float(v) for k,v in zip(line[::2],line[1::2])}
        assert meta["L"]==6 and meta["seed"]==int(f.stem) and meta["T"]==14.1 and meta["width"]==.65
        if news: assert (meta["warm"],meta["draws"],meta["blocks"])==(1650,1320,12)
        block=np.loadtxt(f,skiprows=1,usecols=range(1,62))
        assert np.array_equal(block[:,0],np.arange(len(block)))
        assert block.shape==(int(meta["blocks"]),61) and np.isfinite(block).all()
        raw.append(block[:,1:].reshape(-1,4,15))
    assert len(raw)==12
    return np.stack(raw)

def screen(X,ab=(a,b),lag=0):
    a,b=ab; h=(b-a)**2/4
    x=X[:,lag,idx]
    D=x@np.array([a*b,-(a+b),1.])
    k=stats.t.ppf(1-alpha,len(D)-1)
    ee=x[:,0]
    def upper(f):
        v=D+h*f*ee
        return v.mean()+k*v.std(ddof=1)/np.sqrt(len(v))
    # Reverse-triangle inequality gives a positive lower bound for the
    # derivative of the upper confidence curve everywhere.
    assert ee.mean()>k*ee.std(ddof=1)/np.sqrt(len(ee))
    frac=0. if upper(0.)>=0. else (brentq(upper,0.,1.) if upper(1.)>0. else 1.)
    p=stats.ttest_1samp(D,0.,alternative="less").pvalue
    return D,frac,p,upper(0.)

raw=read(args.raw,True)
X=raw.mean(1)
D,frac,p,up=screen(X)
print("PRIMARY", [a,b], "earliest lag scaling",.90, "chains",len(X), "level",alpha)
print("moments", dict(zip(labels,X[:,0,idx].mean(0))), "D by chain", np.round(D,9))
print("D mean",D.mean(),"SE",D.std(ddof=1)/np.sqrt(len(D)),"one-sided p",p,"95% upper",up,"lower fraction",frac)
print("positive D systematic offset that would erase result",max(0.,-up))
print("diagnostic exact sign p for zero median",stats.binomtest(np.count_nonzero(D<0),len(D),.5,alternative="greater").pvalue)
print("DIAGNOSTIC LAGS / BAND ONLY, NO SELECTION")
for lag in range(1,4):
    d,f,p1,u=screen(X,lag=lag)
    print("lag",lag,"D",d.mean(),"p",p1,"upper",u)
wideab=(1.10,1.70)
d,f,p1,u=screen(X,wideab)
print("wide control",wideab,"D",d.mean(),"p",p1,"upper",u,"unadjusted fraction",f)
early=raw[:,:6,0,idx].mean(1)@coef
late=raw[:,6:,0,idx].mean(1)@coef
paired=late-early
pairedCI=stats.t.interval(.95,len(paired)-1,loc=paired.mean(),scale=stats.sem(paired))
print("early / late",early.mean(),late.mean(),"paired late-early",paired.mean(), "95% t interval",pairedCI)
print("hot / cold mean",D[::2].mean(),D[1::2].mean(),"hot/cold Welch p",stats.ttest_ind(D[::2],D[1::2],equal_var=False).pvalue)
XX=[]
for i in range(len(X)):
    y=np.delete(X,i,axis=0)
    _,lo,_,_=screen(y)
    XX.append(lo)
print("leave-one-out lower fraction range", min(XX),max(XX))
if args.earlier:
    old=read(args.earlier,False).mean(1)
    earlier,_,_,_=screen(old)
    print("500-warmup earlier mean",earlier.mean(),"new-old", D.mean()-earlier.mean(),"Welch p",stats.ttest_ind(D,earlier,equal_var=False).pvalue)
    # Optional EE-only polynomial localizer in z=exp(-.45*v); same sign
    # condition, but empirical variance can be worse. Train covariance only
    # on earlier independent data, with the primary test untouched.
    lo,hi=np.exp(-.45*np.array([b,a]))
    he=(hi-lo)**2/4
    def two_directions(x):
        vc=x[:,0,idx]@coef/h
        ve=x[:,:3,0]@np.array([lo*hi,-(lo+hi),1.])/he
        return np.array([vc,ve])
    S=np.cov(two_directions(old))
    c=np.clip((S[1,1]-S[0,1])/(S[0,0]+S[1,1]-2*S[0,1]),0.,1.)
    v=two_directions(X)[1]
    print("EE-only exploratory normalized localizer",v.mean(),"SE",stats.sem(v),"archive-trained minimum-variance commutator weight",c)
