"""Conserved sources, contact subtraction, tetrahedral covariance and exact time step."""
from pathlib import Path
import json
import numpy as np
from itertools import permutations
from toe_20261217_local_adm import T,E,f,local

def run():
    rng=np.random.default_rng(2026)
    # The reference-channel phase cancels in K,V and changes C by a common phase.
    worst=0
    for order in permutations(range(4)):
        O=T[list(order)].T@T/4
        H=np.stack([f(O@e@O.T) for e in E],axis=1)
        for _ in range(12):
            k=rng.normal(size=3)
            a,d,m,s,C,D,K,V=local(k)
            aa,dd,mm,ss,CC,DD,KK,VV=local(O@k)
            z=np.exp(1j*(T[0]@(k-O@k)))
            assert np.allclose([aa],[a*z])
            assert np.allclose(CC,z*H@C) and np.allclose(DD,z.conjugate()*O@D@H.T)
            assert np.allclose(KK,H@K@H.T) and np.allclose(VV,H@V@H.T)
            assert np.allclose(abs(a)**2/s,1/s-1)
            # Advance an arbitrary state and its sources synchronously by kick-drift-kick.
            p,h,F=rng.normal(size=(3,6))+1j*rng.normal(size=(3,6))
            j=D@p
            rho=np.vdot(C,h)/a
            dt=.125
            for it in range(32):
                p+=dt/2*(F-V@h)
                j+=dt/2*(D@F)
                h+=dt*(K@p)
                rho+=dt*np.vdot(d,j)
                p+=dt/2*(F-V@h)
                j+=dt/2*(D@F)
                worst=max(worst,np.linalg.norm(j-D@p),abs(a*rho-np.vdot(C,h)))
    assert worst<1e-10
    a,d,m,s,C,D,K,V=local(np.array([np.pi/2,0,0]))
    assert abs(a)<1e-14 and np.linalg.norm(C.conj()@K)<1e-13
    return dict(cases=288,steps=32,max_defect=worst,node_s=s)
if __name__=='__main__':
    out=run()
    print(out)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
