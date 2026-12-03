#!/usr/bin/env python3
"""Compare paired estimates and work-normalized uncertainty using outer-chain blocks."""
import argparse,glob
import numpy as np
from scipy.stats import t
p=argparse.ArgumentParser();p.add_argument('patterns',nargs='+');a=p.parse_args()
np.set_printoptions(precision=7,suppress=True)
for pat in a.patterns:
    print(pat)
    data={};raw={};cost={};width={}
    for f in sorted(glob.glob(pat)):
      ss=open(f).read().splitlines()
      if not ss:continue
      h=dict(zip(ss[0].split()[::2],ss[0].split()[1::2]))
      n=int(h['blocks']);seed=int(h['seed'])
      x=np.array([[float(y) for y in l.split()[1:2]+l.split()[3:]] for l in ss[1:]])
      for k in set(x[:,1].astype(int)):
        z=x[x[:,1]==k,2:];assert z.shape[0]==n and z.shape[1] in (9,12),f
        r=(z[:,0::3]+z[:,1::3])/2
        data.setdefault(k,{})[seed]=r
        raw.setdefault(k,{})[seed]=z
        if k==0 or f'cpuK{k}' in h or k==int(h['K']):
            c=float(h['time_outer'])+(float(h.get(f'cpuK{k}',h['time_half'])) if k else 0.)
            cost.setdefault(k,[]).append(c/int(h['draws']))
      print(seed,'outer',h['time_outer'],'half',h['time_half'],'half_changed',h['change_half'])
    def part(k):
      z=np.stack(list(data[k].values()))
      assert z.ndim==3
      return z
    if len(data)==0:continue
    base=part(1).var(axis=1,ddof=1).mean(0)
    base0=part(0).var(axis=1,ddof=1).mean(0)
    for k in sorted(data):
      z=part(k);ns,nb,_=z.shape;means=z.mean(1);val=means.mean(0)
      D=np.mean(np.stack(list(raw[k].values())),axis=(0,1))
      G=np.array([[[a,b],[b,d]] for a,d,b in D[:9].reshape(3,3)])
      ev=np.linalg.eigvalsh(np.block([[G[0],G[1]],[G[1],G[2]]]))
      blk=z.var(axis=1,ddof=1).mean(0)
      ci0=(t.ppf(.975,ns-1)*means.std(0,ddof=1)/ns**.5)
      ci1=(1.96*np.sqrt(blk/(ns*nb)))
      print('K',k,'mean',val,'max_ci',np.maximum(ci0,ci1),'hankel_min',ev[0],'ratios_block_var_to_K1',blk/base,'to_symmetric',blk/base0)
      if k in cost:
        c=np.mean(cost[k]);print('K',k,'CPU sec per outer',c,'work mix vs symmetric',blk*c/(base0*np.mean(cost[0])))
      if k:
        z1=part(1)
        delta=z-z1
        vals=delta.mean(1)
        print('paired shift vs K1',vals.mean(0),'paired halfwidth',np.maximum(t.ppf(.975,ns-1)*vals.std(0,ddof=1)/ns**.5,1.96*np.sqrt(delta.var(1,ddof=1).mean(0)/(ns*nb))))
      a0,a1,a2=val[:3]
      if val.shape[0]>3:
        print('direct D / G0',val[3]/val[0],'indirect',(val[2]-val[1]+.25*val[0])/val[0])
        nl0=lambda x:x[3]/x[0]
        p0=np.stack([ns*nl0(val)-(ns-1)*nl0(np.delete(means,i,axis=0).mean(0)) for i in range(ns)])
        print('direct ratio jackknife halfwidth',t.ppf(.975,ns-1)*p0.std(ddof=1)/ns**.5)
      if a0>0 and a1>0:
        def nl(x):
          z=x[1]/x[0]
          return np.array([-2*np.log(z) if z>0 else np.nan,x[2]/x[0]-z*z])
        zx=nl(val);pseud=np.stack([ns*zx-(ns-1)*nl(np.delete(means,i,axis=0).mean(0)) for i in range(ns)])
        print('speed, concentration variance',zx,'jackknife halfwidth',t.ppf(.975,ns-1)*pseud.std(0,ddof=1)/ns**.5)

