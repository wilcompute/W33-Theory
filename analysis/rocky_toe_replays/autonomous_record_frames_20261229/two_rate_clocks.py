"""Two record rates separate the Johansson floor term from proper time.
Vectorized row-by-row exact integer dynamic programming; no continuum noise fit.
"""
import json, numpy as np
rng=np.random.default_rng(20261229)
q1,q2=.04,.36
r1,r2=np.sqrt([q1,q2])
def update(dp,w):
    c=np.cumsum(w,axis=1,dtype=np.int64)
    prev=np.concatenate((np.zeros((len(w),1),dtype=np.int64),c[:,:-1]),axis=1)
    return c+np.maximum.accumulate(dp-prev,axis=1)
# Compare vector recurrence to scalar exact individual paths.
checks=0
for n,m in [(3,4),(9,17),(20,10)]:
    w=rng.geometric(.64,(n,m))-1;p=np.zeros((n+1,m+1),dtype=int);d=np.zeros((1,m),dtype=np.int64)
    for i in range(n):
        d=update(d,w[i,None,:])
        for j in range(m):p[i+1,j+1]=max(p[i,j+1],p[i+1,j])+w[i,j]
        assert np.array_equal(p[i+1,1:],d[0]);checks+=m
rows=[]; calibration=[]
for T in [128,256,512,1024]:
    ns=96
    ends={}
    for v in [0,.3,.6,.8,.94]:
        n=int(round(T*(1+v)/2));m=T-n
        ends[n]=(v,m)
    bias0=None
    a,b,c=(np.zeros((ns,T//2),dtype=np.int64) for _ in range(3))
    for i in range(1,max(ends)+1):
        U=np.log(rng.uniform(np.finfo(float).tiny,1,(ns,T//2)))
        V=np.log(rng.uniform(np.finfo(float).tiny,1,(ns,T//2)))
        a=update(a,np.floor(U/np.log(q1)).astype(np.int64))
        b=update(b,np.floor(U/np.log(q2)).astype(np.int64))
        c=update(c,np.floor(V/np.log(q2)).astype(np.int64))
        if i not in ends:continue
        v,m=ends[i];v=(i-m)/T;truth=2*np.sqrt(i*m)
        A=(1-q1)*a[:,m-1]/r1;B=(1-q2)*b[:,m-1]/r2;C=(1-q2)*c[:,m-1]/r2
        # R_q=sqrt(q)T+s. One-clock rest calibration leaves preferred term.
        iso1=A/(1+r1);iso2=B/(1+r2)
        sh=(r2*A-r1*B)/(r2-r1);si=(r2*A-r1*C)/(r2-r1)
        coord=(B-A)/(r2-r1)
        # Independent sample-index split: rest samples 0..47 fit a finite bias,
        # samples 48..95 test every speed. External known rest T is a calibration.
        if i==m:bias0=T-sh[:ns//2].mean()
        corr=sh[ns//2:]+bias0
        calibration.append(dict(T=T,v=v,proper_over_T=truth/T,rest_bias_over_T=float(bias0/T),holdout_corrected_mean=float(corr.mean()/T),holdout_corrected_rmse=float(np.sqrt(np.mean((corr-truth)**2))/T),holdout_raw_rmse=float(np.sqrt(np.mean((sh[ns//2:]-truth)**2))/T)))
        # check exact deterministic shape separation
        exact1=r1*T+truth;exact2=r2*T+truth
        assert abs((r2*exact1-r1*exact2)/(r2-r1)-truth)<1e-10
        def stats(x):return {'mean_over_T':float(x.mean()/T),'bias_over_T':float((x.mean()-truth)/T),'rmse_over_T':float(np.sqrt(np.mean((x-truth)**2))/T),'std_over_T':float(x.std()/T),'negative':int(np.sum(x<0))}
        rows.append(dict(T=T,n=i,m=m,v=v,proper_over_T=truth/T,shared_noise_corr=float(np.corrcoef(A,B)[0,1]),independent_noise_corr=float(np.corrcoef(A,C)[0,1]),one_q1=stats(iso1),one_q2=stats(iso2),two_shared=stats(sh),two_independent=stats(si),coordinate_recovered_mean=float(coord.mean()/T)))
print(json.dumps(dict(scalar_DP_checks=checks,q=[q1,q2],trials_per_case=96,cases=rows,heldout_rest_calibration=calibration),indent=2))
