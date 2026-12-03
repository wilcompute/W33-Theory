#!/usr/bin/env python3
"""Charge-wise spatial-to-time weak invariants of the modified native kernel."""
import numpy as np
from scipy.linalg import eigvals, solve
import wilson_wall_reference as w

w.R=2.
w.flatdata.cache_clear()

def seam_data(q, axis):
    d, dp, dm, *rest=w.flatdata(q)
    if axis==2: return d,dp,dm
    # At zero other angles, move the axial insertion to the seam only.
    dn=d+dp+dm
    P=np.zeros_like(d); M=np.zeros_like(d)
    a,b=w.ed[w.vol[axis]]
    for x,y in w.xy:
        if (x,y)[axis] != w.N-1: continue
        xx,yy=((x+1)%w.N,y) if axis==0 else (x,(y+1)%w.N)
        i=2*(w.b_lut[x,y]*len(w.boundary)+w.bi[a])
        j=2*(w.b_lut[xx,yy]*len(w.boundary)+w.bi[b])
        P[i:i+2,j:j+2]=d[i:i+2,j:j+2]
        M[j:j+2,i:i+2]=d[j:j+2,i:i+2]
    return dn-P-M,P,M

def wind(B,P,M):
    idx=np.flatnonzero(np.max(np.abs(P)+np.abs(M),axis=0)>1e-12)
    n=len(idx); I=np.eye(n); O=np.zeros_like(I); t=np.exp(.789j)
    R=solve(B+t*P+t.conjugate()*M,np.c_[P[:,idx],M[:,idx]])[idx,:]
    A,C=np.split(R,2,axis=1); B=I-t*A-t.conjugate()*C
    alpha,beta=eigvals(np.block([[-B,-C],[I,O]]),np.block([[A,O],[O,I]]),homogeneous_eigvals=True)
    aa,bb=np.abs(alpha),np.abs(beta)
    assert np.min(aa+bb)>1e-12
    wn=int(np.count_nonzero(aa<bb)-n)
    margin=np.min(np.abs(aa-bb)/(aa+bb))
    return wn,float(margin)
for q in w.qs:
    result=[wind(*seam_data(q,i)) for i in range(3)]
    print(q,result,flush=True)
