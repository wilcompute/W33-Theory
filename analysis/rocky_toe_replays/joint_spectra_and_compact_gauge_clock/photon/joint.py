#!/usr/bin/env python3
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
from scipy.optimize import least_squares, minimize
from pathlib import Path
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('input',type=Path)
parser.add_argument('--saved',type=Path,help='output to write fitted PSD factors')
args=parser.parse_args()
I,J=np.triu_indices(5)
t=np.arange(4)*.45
R=np.eye(5)
R[2:,1]=[-.44,-.46,-.39]
R[2:,0]=[-.0014,.009,.0028]

def data(deep):
    path=args.input/('deep' if deep else '.')
    Z=np.array([np.loadtxt(p,skiprows=1,usecols=range(2,62)).reshape(-1,4,15) for p in sorted(path.glob('L6_s*.txt'))])
    assert len(Z)==4
    M=np.zeros((*Z.shape[:-1],5,5))
    M[...,I,J]=M[...,J,I]=Z
    M=R@M@R.T
    X=M[...,I,J].reshape(4,Z.shape[1],60)
    g=5 if deep else 4
    Xc=X.mean(1)
    G=X.reshape(4,-1,g,60).mean(2)
    S=np.stack([np.cov(Xc.T)/4,np.cov(G.reshape(-1,60).T)/(4*G.shape[1])])
    return X.mean((0,1)),S,Xc,G

def fit(y,S,speed,opt,seed=0,hyp=""):
    # Normalize by marginal SE, then use separately pooled within-chain
    # covariance with diagonal shrinkage or componentwise corridors.
    ds=np.sqrt(np.diag(S))
    e,U=np.linalg.eigh(S / ds[:,None] / ds[None,:])
    W=(U*np.maximum(e,.30)**-.5)@U.T/ds if opt=='cov' else np.diag(1/ds)
    k=len(speed)
    K=np.exp(-t[:,None]*speed)
    A=np.zeros((k,5,4))
    A[:,0,0]=1; A[:,1,0]=speed
    # Variables 1:4 are already in the residual basis.
    A[:,2:,1:]=np.eye(3)
    inside=(speed>=1.15)&(speed<=1.65)
    if hyp=="residual-band-only": A[~inside,2:,:]=0
    if hyp=="residual-gap": A[inside,2:,:]=0
    # Parameterize each atom as A L L^T A^T, with a nonredundant lower-triangular factor.
    row,col=np.tril_indices(4)
    rng=np.random.default_rng(seed)
    x=rng.normal(0,.003,(k,10))
    mid=np.argmin(abs(speed-1.4))
    x[mid,0]=.27
    x[mid,[1,3,6]]=-A[mid,2:,0]*.27
    def evaluate(x,jac=False):
        B=np.zeros((k,4,4))
        B[:,row,col]=x.reshape(k,10)
        f=A@B
        model=(K@np.einsum('kia,kia->ki',f[:,I,:],f[:,J,:])).reshape(-1)
        r=(model-y)/ds
        if jac=='linear': return r
        if jac:
            d=(A[:,I[:,None],row[None,:]]*f[:,J[:,None],col[None,:]]+A[:,J[:,None],row[None,:]]*f[:,I[:,None],col[None,:]])
            jacob=np.einsum('tk,kim->tikm',K,d).reshape(60,k*10)
            if opt=='cov':
                return W@jacob
            dr=jacob/ds[:,None]
            if jac=='raw': return dr
            return dr*(1+6*np.abs(r)**5)[:,None]
        return W@(model-y) if opt=='cov' else r*(1+np.abs(r)**5)
    ls=least_squares(evaluate,x.flatten(),jac=lambda x:evaluate(x,True),max_nfev=650,ftol=1e-9)
    best=ls.x
    if opt=="max":
        r0=evaluate(best,'linear')
        def c(val):
            r=evaluate(val[:-1],'linear')
            return np.r_[val[-1]-r,val[-1]+r]
        def dc(val):
            J=evaluate(val[:-1],'raw')
            return np.c_[np.r_[-J,J],np.ones(120)]
        ref=minimize(lambda x:x[-1],np.r_[best,max(abs(r0))],jac=lambda x:np.r_[np.zeros(len(x)-1),1.],
                     method='SLSQP',constraints={'type':'ineq','fun':c,'jac':dc},
                     options={'maxiter':450,'ftol':1e-9})
        if max(abs(evaluate(ref.x[:-1],'linear')))<max(abs(r0)): best=ref.x[:-1]
    B=np.zeros((k,4,4)); B[:,row,col]=best.reshape(k,10); f=A@B
    model=(K@np.einsum('kia,kia->ki',f[:,I,:],f[:,J,:])).reshape(-1)
    # Deliberate zero-support/forced-band hypotheses concern the independent residuals, not merely electric weight.
    power=np.sum(f*f,axis=2)
    band=(speed>=1.15)&(speed<=1.65)
    ratio=np.divide(power[band].sum(0),power.sum(0),out=np.full(5,np.nan),where=power.sum(0)>0)
    err=(model-y)/ds
    return max(abs(err)),np.sqrt(np.mean(err**2)),ls.cost,ratio,f,model
results={}
for deep in [False,True]:
    y,S,Xc,G=data(deep)
    ds2=np.maximum(S[0].diagonal(),S[1].diagonal())
    cov=S[1]+np.diag(ds2-S[1].diagonal())
    print('deep',deep,'chains',len(Xc),'grouped blocks',G.shape[:2],flush=True)
    for name,speed in {
        'free':[.20,.6,1,1.35,1.5,1.75,2.4,4,8,16],
        'gap':[.20,.6,1,1.1499,1.6501,1.75,2.4,4,8,16],
        'band-only':[1.15,1.25,1.4,1.5,1.65],
        'single':[1.4],
        'single-best':[1.3653933471061335 if deep else 1.4],
        'wide-gap':[.20,.6,.99,1.0999,1.7001,1.75,2.4,4,8,16],
        'residual-band-only':[.20,.6,1,1.15,1.35,1.5,1.65,1.9,2.4,4,8,16],
        'residual-gap':[.20,.6,1,1.1499,1.35,1.5,1.6501,1.75,2.4,4,8,16],
    }.items():
        speed=np.array(speed)
        for opt in ['max','cov']:
            worst,rms,cost,ratio,f,model=fit(y,cov,speed,opt,hyp=name)
            print(name,opt,'max',worst,'rms',rms,'band',ratio,flush=True)
            results[f'{deep}_{name}_{opt}_speed']=speed
            results[f'{deep}_{name}_{opt}_factors']=f
            results[f'{deep}_{name}_{opt}_prediction']=model
    print('diagonal positivity lower floor',max(0.,float(np.max((-y/np.sqrt(ds2)).reshape(4,15)[:,I==J]))),flush=True)
    results[f'{deep}_mean']=y
    results[f'{deep}_SE']=np.sqrt(ds2)
    results[f'{deep}_cov']=cov
if args.saved: np.savez(args.saved,**results)
