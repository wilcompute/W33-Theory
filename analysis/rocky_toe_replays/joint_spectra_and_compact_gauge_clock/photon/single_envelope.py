#!/usr/bin/env python3
"""Continuum-speed necessary conditions for any all-probe one-line fit."""
import numpy as np
import sys
from scipy.optimize import brentq
z=np.load(sys.argv[1])
i,j=np.triu_indices(5)
for deep in (False,True):
    y=z[f'{deep}_mean'].reshape(4,15)
    s=z[f'{deep}_SE'].reshape(4,15)
    def check(k):
        lo,hi=y-k*s,y+k*s
        rmin,rmax=0.,1.
        def constrain(a,b,power):
            # a * r**power <= b.
            nonlocal rmin,rmax
            if a==0:
                if b<0: rmax=-1.
            elif a>0:
                if b<0: rmax=-1.
                else: rmax=min(rmax,(b/a)**(1/power))
            elif b/a>0:
                rmin=max(rmin,(b/a)**(1/power))
        for v in range(15):
            for l in range(1,4):
                for e in range(l):
                    constrain(lo[e,v],hi[l,v],l-e)
                    constrain(-hi[e,v],-lo[l,v],l-e)
        vmin,vmax=0.,np.inf
        def vs(a,b,power):
            # a * v**power <= b with v>=0.
            nonlocal vmin,vmax
            if a==0:
                if b<0: vmax=-1.
            elif a>0:
                if b<0: vmax=-1.
                else: vmax=min(vmax,(b/a)**(1/power))
            elif b/a>0:
                vmin=max(vmin,(b/a)**(1/power))
        col=lambda a,b:int(np.flatnonzero((i==a)&(j==b))[0])
        for t in range(4):
            for e,b,power in [((0,0),(0,1),1),((0,0),(1,1),2),((0,1),(1,1),1)]+[((0,x),(1,x),1) for x in range(2,5)]:
                e,b=col(*e),col(*b)
                vs(lo[t,e],hi[t,b],power)
                vs(-hi[t,e],-lo[t,b],power)
        rmin=max(rmin,np.exp(-.45*vmax))
        rmax=min(rmax,np.exp(-.45*vmin))
        return rmin,rmax
    def f(k):
        a,b=check(k)
        return b-a
    k=brentq(f,0,20)
    a,b=check(k)
    print('deep',deep,'necessary single-envelope floor',k,'allowed r interval',a,b,'limiting speed',-np.log((a+b)/2)/.45)
