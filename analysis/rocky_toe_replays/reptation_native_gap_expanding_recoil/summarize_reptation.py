#!/usr/bin/env python3
"""Covariant rank-two axial estimator and independent-chain / blocked uncertainty."""
import argparse
import numpy as np
from scipy.optimize import brentq
from scipy.stats import t
p=argparse.ArgumentParser();p.add_argument('files',nargs='+');a=p.parse_args()
s=.3; b=lambda x: np.exp(-2*s*x)*np.expm1(-s*x)**2/x
peak=brentq(lambda y:2*y/np.expm1(y)-2*y-1,.01,2)/s
def est(rows):
    fy,fz,xy,my,mz,S,U,D,c2,c3,c4 = rows.T
    F=(fy+fz)/2;M=(my+mz)/2
    assert np.max(abs(F-(c2-2*c3+c4)/est.q))<5e-9
    def bound(lo,hi):
      out=max(b(lo),b(hi))
      return (F-out*M)/(b(peak)-out)
    return np.array([S,U,D,M,F,bound(.3,4),bound(.6,3.25),fy-fz,xy]).T
def format(row):return ' '.join(f'{x:.8g}' for x in row)
for path in a.files:
   print(path,'S U D M F lower_broad lower_narrow Fdiagdiff Foffdiag')
   heads=[]; chains=[]
   for line in open(path):
       w=line.split()
       if not w:continue
       if w[0]=='L':
         heads.append(dict(zip(w[::2],w[1::2])));chains.append([])
       elif w[0]=='B':
         chains[-1].append([float(v) for v in w[-11:]])
       else: raise ValueError(line)
   vals=[];blockvar=[]
   for h,c in zip(heads,chains):
       est.q=float(h['q'])
       if not c: continue
       z=est(np.array(c));vals.append(z.mean(0));blockvar.append(z.var(0,ddof=1)/len(z))
       print('seed', h['seed'],'mean', format(z.mean(0)), 'block_se',format(z.std(0,ddof=1)/len(z)**.5))
   if len(vals)>1:
      z=np.array(vals); print('independent_mean',format(z.mean(0)))
      ci=t.ppf(.975,len(vals)-1)*z.std(0,ddof=1)/len(vals)**.5
      pooled=1.96*np.sqrt(np.sum(blockvar,axis=0))/len(vals)
      print('independent_chain_nominal_95_halfwidth',format(ci))
      print('pooled_block_nominal_95_halfwidth',format(pooled))
      print('larger_of_nominal_95_halfwidths',format(np.maximum(ci,pooled)))
      print('cap_b_peak_times_M',b(peak)*z.mean(0)[3])

