#!/usr/bin/env python3
"""Replay blocked estimates for all three ordered loop correlators."""
import glob,sys
import numpy as np
from scipy.linalg import eigh
beta=.44
T=np.array([.9,1.35,1.8,2.25])
def show(L,files):
    z=np.array([np.loadtxt(p,skiprows=1,usecols=range(2,26)).reshape(-1,4,6) for p in files])
    n,nb,_,_=z.shape
    a=z.mean(axis=(0,1))
    def se(fun):
        f=fun(z)
        chain=f.mean(1).std(axis=0,ddof=1)/np.sqrt(n)
        groups=5
        nw=(nb//groups)*groups
        f=f[:,:nw].reshape(n,nw//groups,groups,*f.shape[2:]).mean(2)
        blocked=f.reshape(-1,*f.shape[2:]).std(axis=0,ddof=1)/np.sqrt(n*nw//groups)
        return np.maximum(chain,blocked)
    raw=se(lambda d:d)
    def matrix(v):
        a,b,c,d,e,f=v
        return np.array([[a,b,c],[b,d,e],[c,e,f]])
    def contrast(v):return v[...,5]-2*beta*v[...,4]+beta**2*v[...,3]
    def cross(v):return v[...,2]-beta*v[...,1]
    ae=se(contrast);be=se(cross)
    print('L',L,'chains',n,'blocks/chain',nb,'files',','.join(files))
    for j,t in enumerate(T):
        print('lag',t,'Gram',a[j], 'conservative SE',raw[j])
        print(' fixed subtraction contrast G_RR %.9f +- %.9f G_ER %.9f +- %.9f'%(contrast(a[j]),ae[j],cross(a[j]),be[j]))
        print(' Gram eigenvalues',np.linalg.eigvalsh(matrix(a[j])))
    def slopes(v):return (v[...,:-1,0]-v[...,1:,0])/.45
    for j in range(len(T)-1):
        e=-np.log(a[j+1,0]/a[j,0])/.45
        G1,G2=matrix(a[j]),matrix(a[j+1])
        res=[]
        for k in (2,3):
            try: eigs=eigh(G2[:k,:k],G1[:k,:k],eigvals_only=True);res.append(-np.log(eigs[-1])/.45)
            except np.linalg.LinAlgError:res.append(np.nan)
        print(' local speed E, E+B, E+B+Bd',e,*res)
    print(' EB, slope EE secants (check secants bracketed by EB endpoints):',a[:,1],slopes(a),'SE secants',se(slopes))
np.set_printoptions(precision=8,suppress=True)
for l in (2,4):
    p=sorted(glob.glob(f'L{l}_s*.txt'))
    q=[x for x in p if open(x).readline().startswith('L')]
    if len(q)>1:show(l,q)
