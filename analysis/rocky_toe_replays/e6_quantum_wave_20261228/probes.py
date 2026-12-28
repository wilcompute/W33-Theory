"""Check the common cone assumption against dephasing of the 27-state carrier."""
import numpy as np
import json
from gravity import weights

K=np.asarray(weights()[:,:4],float)
d=len(K)
psi=np.ones(d)/np.sqrt(d)
P=np.outer(psi,psi)
rows=[]
for r in (1.,.95,.75,.5,.1):
    # SLD quantum Fisher metric / 4
    rho=r*P+(1-r)*np.eye(d)/d
    val,U=np.linalg.eigh(rho)
    delta=val[:,None]+val[None,:]
    A=[]
    for k in K.T:
        J=1j*(k[:,None]-k[None,:])*rho
        A.append(U.T@J@U)
    W=np.divide(.5,delta,out=np.zeros_like(delta),where=delta>1e-12)
    g=np.einsum('aij,bij,ij->ab',np.conj(A),A,W).real
    c=d*r*r/(2+(d-2)*r)
    assert np.allclose(g,c*np.eye(4))
    rows.append(dict(coherence=r,metric=c,fixed_clock_speed=float(np.sqrt((2-c)/c)),
                     normalized_reflection_speed=1.))
print(json.dumps(rows,indent=2))
