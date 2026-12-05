#!/usr/bin/env python3
"""Audit static PSD witness factors in marginal-SE units (NumPy only)."""
import json,sys
import numpy as np
atol=2e-14
I,J=np.triu_indices(5)
L,U=1.15,1.65
for run,res in json.load(open(sys.argv[1])).items():
    for model,p in res['models'].items():
        speed,f=map(np.array,[p['speed'],p['factors']])
        assert np.all(speed>=0)
        assert np.max(abs(f[:,1]-speed[:,None]*f[:,0]))<atol
        band=(speed>=L)&(speed<=U)
        if model=='gap': assert not band.any()
        if model=='wide-gap': assert not ((speed>=1.10)&(speed<=1.70)).any()
        if model=='band-only': assert band.all()
        if model=='residual-gap': assert np.all(f[band,2:,:]==0.)
        if model=='residual-band-only': assert np.all(f[~band,2:,:]==0.)
        if model.startswith('single'): assert len(speed)==1
        k=np.exp(-.45*np.arange(4)[:,None]*speed)
        pred=k@np.einsum('kia,kia->ki',f[:,I,:],f[:,J,:])
        worst=np.max(abs(pred.flatten()-res['mean'])/res['SE'])
        cap=2.100159 if run=='short' else {'free':2.19119,'single':3.29674,'single-best':3.29140,
            'gap':2.18414,'wide-gap':2.20686,'band-only':2.81687,'residual-gap':2.18153,
            'residual-band-only':2.81330}[model]
        assert worst<=cap
        print(run,model,worst)
