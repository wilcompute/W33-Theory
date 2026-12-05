#!/usr/bin/env python3
"""Check stored continuum witness matrices and margins without rerunning fit."""
import sys,json
from pathlib import Path
import numpy as np
# Usage adds witness JSON to the three inputs shared with the analysis scripts.
archive=sys.argv.pop()
from continuous import args,load,predict_matrix,a,A,offset,v64,w64,stats
p=json.loads(Path(archive).read_text())
Xs=[load(sorted((args.new/f'raw{t}').glob('*.log'))).mean(1) for t in [44,56]]
for js,groups in enumerate([[Xs[0]],[Xs[1]],Xs]):
    n=len(groups)
    assert all(len(X)==12 for X in groups)
    for label,d in p[str(js)].items():
        bands=d['bands']
        if label in {'pole-plus-gap','wider-gap'}:
            assert all((u<1.10 or l>1.70) and u>l for l,u in bands[:9])
        if label=='target-gap':
            assert all((u<1.15 or l>1.65) and u>l for l,u in bands)
        if label=='inside':
            assert all(1.15 <= l < u <= 1.65 for l,u in bands)
        f=np.array(d['params']).reshape(-1,10)
        if label=='pole-plus-gap':
            assert bands[-1]==[1.4,1.4]
            assert f[-1,0]**2/sum(f[:,0]**2)>.4
        pred,_=predict_matrix(f.ravel(),bands,v64,w64)
        assert np.max(abs(pred-d['pred']))<2e-14
        assert abs(pred@a-offset-d['frozen'])<2e-12
        z=[]
        for X in groups:
            s=X.std(0,ddof=1)/np.sqrt(len(X))
            se=(X@A.T).std(axis=0,ddof=1)/np.sqrt(len(X))
            c=stats.t.ppf(1-.0125/(2*60*n),len(X)-1)
            ca=stats.t.ppf(1-.0125/(2*n),len(X)-1)
            cg=stats.t.ppf(1-.025/(2*2*n),len(X)-1)
            r=pred-X.mean(0)
            z.append(max(np.max(abs(r)/(c*s)),np.max(abs(A@r)/(np.r_[ca,cg,cg]*se))))
        err=max(z)
        assert abs(err-d['cov_margin'])<3e-11
        print('verified',js,label,err)
