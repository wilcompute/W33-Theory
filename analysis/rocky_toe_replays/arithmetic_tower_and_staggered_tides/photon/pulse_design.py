#!/usr/bin/env python3
"""Compute a narrow resonant-pulse comparator for previously compatible models."""
from pathlib import Path
import sys
import json
import math
import numpy as np
from scipy.integrate import quad
archive=json.loads(Path(sys.argv[1]).read_text())["2"]
center=1.4
names=["target-gap","inside","pole-plus-gap"]
for name in names:
    w=archive[name]
    assert w["cov_margin"]<1
    bands=w["bands"]
    factor=np.array(w["params"]).reshape(-1,10)
    mass=factor[:,0]**2
    mass=mass/mass.sum()
    atomweight=sum(p for (a,b),p in zip(bands,mass) if a==b==center)
    maxrho=max(p/(b-a) for (a,b),p in zip(bands,mass) if b>a)
    separation=min((max(a-center,center-b,0.) for (a,b),p in zip(bands,mass) if p>0),default=0.)
    print(name,"corridor",w["cov_margin"],"detuning lower",separation,"peak density",maxrho,"target-line weight",atomweight,flush=True)
    for T,m in [(t,1) for t in [16.,32.,64.,128.,256.]]+[(128.,2),(128.,6)]:
        # Convolution of m normalized equal boxes has the same total support T.
        # Parseval: the full-line kernel area is 2π*m/T times the Irwin–Hall
        # density of a sum of 2m unit uniforms, evaluated at its center m.
        density=(sum((-1)**j*math.comb(2*m,j)*(m-j)**(2*m-1) for j in range(m+1))
                 / math.factorial(2*m-1))
        area=2*math.pi*m*density/T
        ret=err=0.
        for (a,b),p in zip(bands,mass):
            def pulse(x):
                return np.sinc(T*(x-center)/(2*m*math.pi))**(2*m)
            if a==b:
                ret+=p*pulse(a)
            else:
                v,dv=quad(pulse,a,b,epsabs=2e-12)
                ret+=p*v/(b-a); err+=p*dv/(b-a)
        # For disjoint bands, Parseval bounds the continuum by area*rho_max.
        assert all(b<=c for (_,b),(c,_) in zip(sorted([x for x in bands if x[0]<x[1]]),sorted([x for x in bands if x[0]<x[1]])[1:]))
        upper=min(1.,atomweight+area*maxrho)
        if separation>0:
            upper=min(upper,(2*m/(T*separation))**(2*m))
        assert atomweight-2e-13<=ret<=upper+2e-13
        print("T",T,"boxes",m,"resonant pulse response",ret,"integration estimate",err,"analytic lower/upper",atomweight,upper)
