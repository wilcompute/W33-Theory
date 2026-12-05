#!/usr/bin/env python3
"""Continuous PSD spectral compatibility with independent-chain t corridors."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import json,runpy,sys
import numpy as np
from scipy import stats
from scipy.optimize import least_squares
# Load fixed, archive-trained contrast and input parser from the pilot replay.
ns=runpy.run_path(str(Path(__file__).with_name('holdout.py')))
exec_fields='a offset args ii jj load'.split()
a,offset,args,ii,jj,load=map(ns.get,exec_fields)
I=np.maximum(ii-1,0)
J=np.maximum(jj-1,0)
power=(ii==1).astype(int)+(jj==1).astype(int)
row,col=np.tril_indices(4)
v64,w64=np.polynomial.legendre.leggauss(64)
v24,w24=np.polynomial.legendre.leggauss(24)
D=np.arange(4)*.45
target_gap=[(.15,.25),(.55,.65),(.90,1.08),(1.148,1.1499),(1.6501,1.652),(1.701,1.82),(1.82,2.15),(2.3,2.5),(3.8,4.2),(7.5,8.5),(15.5,16.5)]
loc=[]
for low,high in [(1.10,1.70),(1.15,1.65)]:
    q=np.zeros(60)
    q[[0,1,5]]=[low*high,-(low+high),1]
    loc.append(q)
A=np.r_[a[None,:],np.array(loc)]
hypotheses={
    'target-gap':target_gap,
    'wider-gap':[(.15,.25),(.55,.65),(.90,1.09),(1.701,1.82),(1.82,2.15),(2.3,2.5),(3.8,4.2),(7.5,8.5),(15.5,16.5)],
    'pole-plus-gap':[(.15,.25),(.55,.65),(.90,1.09),(1.701,1.82),(1.82,2.15),(2.3,2.5),(3.8,4.2),(7.5,8.5),(15.5,16.5),(1.40,1.40)],
    'inside':[(1.152,1.25),(1.25,1.34),(1.34,1.42),(1.42,1.5),(1.5,1.648)],
    'single':[(1.3653933471061335,1.3653933471061335)]
}
def predict_matrix(x0,bands,nodes,weights):
    bands=np.array(bands)
    v=bands.mean(1)[:,None]+.5*np.diff(bands)*nodes
    kers=np.stack([np.einsum('kq,tkq,q->tk',v**q,np.exp(-D[:,None,None]*v),weights*.5)
                     for q in range(3)],axis=2)[:,:,power]
    factors=np.zeros((len(bands),4,4))
    factors[:,row,col]=x0.reshape(-1,10)
    A=np.einsum('ktq,ktq->kt',factors[:,I],factors[:,J])
    model=np.einsum('tki,ki->ti',kers,A).ravel()
    jac=(np.eye(4)[I[:,None],row[None,:]]*factors[:,J[:,None],col[None,:]]+
         np.eye(4)[J[:,None],row[None,:]]*factors[:,I[:,None],col[None,:]])
    Jout=np.einsum('tki,kij->tikj',kers,jac).reshape(60,len(x0))
    return model,Jout

def fit(Xs,name):
    bands=hypotheses[name]
    means=[x.mean(0) for x in Xs]
    n=len(means)
    scales=[x.std(0,ddof=1)/np.sqrt(len(x)) for x in Xs]
    se_a=[np.std(x@A.T,ddof=1,axis=0)/np.sqrt(len(x)) for x in Xs]
    # Half the type-I budget for 2 localizers and a quarter each for 60
    # raw means and the frozen direction.
    c=[(stats.t.ppf(1-.0125/(2*60*n),len(x)-1),
        stats.t.ppf(1-.0125/(2*n),len(x)-1),
        stats.t.ppf(1-.025/(2*2*n),len(x)-1)) for x in Xs]
    rng=np.random.default_rng(209960)
    x=rng.normal(0,.001,(len(bands),10))
    x[np.argmin(abs(np.mean(bands,axis=1)-1.4)),0]=.28
    # Pole plus continuum witness: this fixed pole carries at least 40% of the
    # earliest-lag electric spectral weight, enforced by a factor bound plus
    # an explicit actual-share verification after the solve.
    lo=np.full(x.size,-np.inf); hi=np.full(x.size,np.inf)
    if name=='pole-plus-gap':
        lo[-10]=np.sqrt(.040)
        x[-1,0]=np.sqrt(.045)
    def residual(u,jac=False,grow=True):
        m,dm=predict_matrix(u,bands,v24,w24)
        if not jac:
            r=np.concatenate([np.r_[(m-y)/(s*k[0]),(A@(m-y))/(t*np.r_[k[1],k[2],k[2]])] for y,s,t,k in zip(means,scales,se_a,c)])
            return r*(1+np.abs(r)**5) if grow else r
        r=residual(u,grow=False)
        J=np.concatenate([np.r_[dm/(s[:,None]*k[0]),(A@dm)/(t*np.r_[k[1],k[2],k[2]])[:,None]] for s,t,k in zip(scales,se_a,c)])
        return J*(1+6*np.abs(r)**5)[:,None] if grow else J
    out=least_squares(residual,x.ravel(),jac=lambda u:residual(u,True),max_nfev=1000,ftol=1e-10,bounds=(lo,hi))
    exact,_=predict_matrix(out.x,bands,v64,w64)
    cap=max(abs(residual(out.x,grow=False)))
    assert np.max(abs(exact-predict_matrix(out.x,bands,v24,w24)[0])) < 5e-14
    fraction=out.x.reshape(-1,10)[-1,0]**2/sum(out.x.reshape(-1,10)[:,0]**2) if name=='pole-plus-gap' else None
    if name=='pole-plus-gap': assert fraction>.40
    print('continuum',name,'projection count',n,'bands',bands,'Bonferroni multipliers',c,'max normalized corridor fraction',cap,'frozen contrast',exact@a-offset,'pole EE fraction',fraction,flush=True)
    return dict(bands=bands,params=out.x.tolist(),cov_margin=cap,pred=exact.tolist(),frozen=exact@a-offset,pole_ee_fraction=fraction)
if __name__=='__main__':
    allX=[]
    for tail in [44,56]:
        files=sorted((args.new/f'raw{tail}').glob('*.log'))
        if len(files)>=6: allX.append(load(files).mean(1))
    if not allX: sys.exit()
    results={}
    for X in [[x] for x in allX]+([allX] if len(allX)>1 else []):
        k=len(results)
        results[k]={name:fit(X,name) for name in hypotheses}
    print(json.dumps(results,separators=(',',':')))
