#!/usr/bin/env python3
"""Order-h^2 filtered variance and ultraviolet obstruction (NumPy)."""
import itertools
import json
import math
from collections import Counter
import numpy as np


def check(L,g,Delta):
    N=L**3
    grid=np.indices((L,L,L)).reshape(3,-1).T
    freq=np.linalg.norm(2*np.sin(np.pi*grid/L),axis=1)
    w=2*np.sin(np.pi/L)
    s2=freq.sum()/(3*N)
    d=np.exp(-2*g*g*s2)
    assert Delta>3.2*w
    # If three photons have energy <=3.2*w, each energy <=1.2*w.
    near=grid[(freq>1e-13)&(freq<=1.2*w)]
    assert len(near)==6
    near=np.where(near>L//2,near-L,near)
    modes=[]
    for k in near:
        kz=2*np.sin(np.pi*k/L)
        _,_,vh=np.linalg.svd(kz[None,:],full_matrices=True)
        for pol,e in enumerate(vh[1:]):
            b=np.cross(kz,e)[2]/np.sqrt(2*w)
            modes.append((tuple(k), pol, b))
    weights=[]
    for ids in itertools.combinations_with_replacement(range(len(modes)),3):
        md=[modes[i] for i in ids]
        if tuple(np.sum([m[0] for m in md],axis=0))!=(1,0,0):
            continue
        multi=math.prod(math.factorial(n) for n in Counter(ids).values())
        amp=(2*g)**4*d*w*math.prod(m[2] for m in md)/(N*np.sqrt(multi))
        if abs(amp)>0:
            weights.append(([[int(x) for x in m[0]] for m in md],3*w*amp**2))
    v_comp=math.fsum(2*val/w**4 for _,val in weights)
    v_exact=(9/8)*(2*g)**8*d*d*w*w/N**2
    np.testing.assert_allclose(v_comp,v_exact,rtol=1e-13,atol=0)
    assert len(weights)==2
    ratio=(v_exact/w**8)
    uv_lower=4*g*g*Delta*(1+np.exp(-8*g*g*s2))/(w*w)
    return dict(L=L,omega=w,damping=d,filtered_variance_h2_coefficient=v_exact,
                coefficient_over_omega8=ratio,unfiltered_coefficient_lower_bound=uv_lower,
                triplets=[k for k,_ in weights])


if __name__=='__main__':
    g=.37
    Delta=4.
    out=[check(L,g,Delta) for L in [8,12,16,24,32,48,64]]
    assert out[0]["filtered_variance_h2_coefficient"]/out[-1]["filtered_variance_h2_coefficient"]>1e7
    assert out[-1]["unfiltered_coefficient_lower_bound"]/out[0]["unfiltered_coefficient_lower_bound"]>50
    print(json.dumps(dict(g=g,Delta=Delta,results=out),indent=2))
