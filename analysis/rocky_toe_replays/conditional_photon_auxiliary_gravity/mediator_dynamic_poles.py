"""Conservative dynamical extension of the two static Regge auxiliary chains."""
import numpy as np
for n in (4,16,64,768):
    i=n//4
    x=np.arange(n+1,dtype=float)
    th=np.pi/(2*n+1)
    u=np.sin(th*x); u/=np.linalg.norm(u)
    K_u=2*u[1:]-u[:-1]-np.r_[u[2:],u[-1]]
    ew=4*np.sin(th/2)**2
    assert np.max(abs(K_u-ew*u[1:]))<1e-14
    r=(i*u[i]+(1-i)*u[i+1])**2
    th=np.pi/n
    b=np.sin(th*x); b/=np.linalg.norm(b)
    K_b=2*b[1:-1]-b[:-2]-b[2:]
    eb=4*np.sin(th/2)**2
    assert np.max(abs(K_b-eb*b[1:-1]))<1e-14
    s=n*(b[i+1]-b[i])**2
    assert r>0 and s>0
    print("N",n,"walk gap/residue",ew,r,"bridge gap/residue",eb,s)
