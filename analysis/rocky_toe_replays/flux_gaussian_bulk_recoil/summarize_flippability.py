#!/usr/bin/env python3
"""Summarize plane-symmetry-projected broad-window bounds across independent seeds."""
import argparse, math
import numpy as np
from scipy.optimize import brentq
from scipy.stats import t
p=argparse.ArgumentParser();p.add_argument('runs',nargs='+');a=p.parse_args()
s=.3; b=lambda x: math.exp(-2*s*x)*math.expm1(-s*x)**2/x
peak=brentq(lambda y:2*y/math.expm1(y)-2*y-1,.01,2)/s
for name in a.runs:
    raw=[]
    for line in open(name):
        w=line.split()
        if not w:continue
        def get(k,n):return list(map(float,w[w.index(k)+1:w.index(k)+1+n]))
        diag=np.asarray(get('F',3)[:2]);off=get('F',3)[2]
        M=np.asarray(get('M',3)[:2])
        def adj(lo,hi):
            B0=max(b(lo),b(hi));Bp=b(peak)
            return (diag.mean()-B0*M.mean())/(Bp-B0)
        raw.append([get('E/V',1)[0],get('ESS/N',1)[0],get('long_anc',1)[0],get('win_anc_ESS',1)[0],get('win_maxshare',1)[0],M.mean(),diag.mean(),adj(.3,4.),adj(.6,3.25),np.linalg.eigvalsh([[diag[0],off],[off,diag[1]]])[0]])
    if not raw:continue
    z=np.asarray(raw)
    print(name, 'E/V ESS/N total_anc window_anc_ESS window_max_share M F bound_.3_4 bound_.6_3.25 raw_F_min_eig')
    print(np.round(z,6))
    if len(z)>1:
        print('mean',np.round(z.mean(0),6))
        print('naive independent-run 95% halfwidth',np.round(t.ppf(.975,len(z)-1)*z.std(0,ddof=1)/len(z)**.5,6))

