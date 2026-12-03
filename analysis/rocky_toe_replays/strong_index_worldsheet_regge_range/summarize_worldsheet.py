#!/usr/bin/env python3
import argparse,glob
import numpy as np
from scipy.stats import t
from scipy.optimize import brentq
from scipy.linalg import eigvalsh
p=argparse.ArgumentParser();p.add_argument('patterns',nargs='+');a=p.parse_args()
bs=lambda x:np.exp(-.6*x)*np.expm1(-.3*x)**2/x
peak=brentq(lambda y:2*y/np.expm1(y)-2*y-1,.01,2)/.3
def nonlinear(x):
    G=x[:3];z=G[1]/G[0];return np.array([z,-2*np.log(z) if z>0 else np.nan,G[2]/G[0]-z*z])
def est(rows):
    quad=(rows[:,0:9:3]+rows[:,1:9:3])/2
    M=rows[:,13];coeff=max(bs(.3),bs(4))
    broad=(quad[:,0]-coeff*M)/(bs(peak)-coeff)
    return np.c_[quad,rows[:,9],M,broad,quad[:,0]-quad[:,1],quad[:,1]-quad[:,2]]
def f(x):return ' '.join(f'{i:.9g}' for i in x)
for pat in a.patterns:
    print(pat,'G0 G1 G2 S M broad G0-G1 G1-G2')
    means=[];vars=[];halves=[]
    rawm=[]
    for path in sorted(glob.glob(pat)):
        d=open(path).read().splitlines()
        if not d:continue
        hdr=dict(zip(d[0].split()[::2],d[0].split()[1::2]))
        x=np.array([[float(y) for y in l.split()[2:]] for l in d[1:]])
        assert x.shape==(int(hdr['blocks']),17),path
        z=est(x);m=z.mean(0);means.append(m);vars.append(z.var(axis=0,ddof=1)/len(x));rawm.append(x.mean(0));halves.append(z[len(z)//2:].mean(0)-z[:len(z)//2].mean(0))
        print(hdr['seed'],f(m),'endpoint change',hdr['initial_changed'],'center',hdr['center_changed'],'corr G0 star modes',f(x.mean(0)[0:3]),'G0 block se',np.sqrt(vars[-1][0]))
    if len(means)<2:continue
    y=np.array(means);r=y.mean(0);n=len(y)
    print('mean',f(r))
    print('max halfwidth',f(np.maximum(t.ppf(.975,n-1)*y.std(0,ddof=1)/n**.5,1.96*np.sqrt(np.sum(vars,axis=0))/n)))
    print('second minus first half',f(np.mean(halves,0)))
    direct=np.array(rawm).mean(0)[:9].reshape((3,3))
    G=np.array([np.array([[a,b],[b,d]]) for a,d,b in direct])
    print('unsymmetrized PSD checks: lowest moment block eig',np.linalg.eigvalsh(np.block([[G[0],G[1]],[G[1],G[2]]]))[0], 'projected determinant',r[0]*r[2]-r[1]**2)
    est0=nonlinear(r);pese=[]
    for i in range(n):pese.append(n*est0-(n-1)*nonlinear(np.delete(y,i,0).mean(0)))
    print('mean z speed variance',f(est0),'independent-chain jackknife nominal halfwidth',f(t.ppf(.975,n-1)*np.std(pese,axis=0,ddof=1)/n**.5))

