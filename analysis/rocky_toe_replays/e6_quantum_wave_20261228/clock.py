"""Modular orbit, finite relational exchange, and hierarchy control."""
import numpy as np
import json
from gravity import weights

K=np.asarray(weights()[:,:4],float)
n=np.rint(K[:,1]/1.5).astype(int)
assert np.allclose(K[:,1],1.5*n)
assert np.bincount(n+1).tolist()==[6,15,6]
L=9
out=[]
for beta in [1.,2*np.pi,7.]:
    rho=np.exp(-beta*(n+1))
    rho/=rho.sum()
    H=-np.log(rho)
    ds=2*np.pi/(beta*L)
    U=np.exp(-1j*ds*(H-H[n==0][0]))
    # Link Hamiltonian sum of squares, periodic history with L exchange records.
    psi=np.ones(len(n))/np.sqrt(len(n))
    history=np.array([U**j*psi for j in range(L)])/np.sqrt(L)
    residual=np.linalg.norm(np.roll(history,-1,axis=0)-history*U)
    assert residual<1e-12
    assert np.allclose(U,np.exp(-2j*np.pi*n/L))
    overlaps=abs(history@history[0].conj())*L
    assert np.allclose(overlaps,(15+12*np.cos(2*np.pi*np.arange(L)/L))/27)
    out.append(dict(beta=float(beta),ratio=float(np.exp(-beta)),step=ds,
                    residual=float(residual),min_overlap=float(min(overlaps))))
print(json.dumps(out,indent=2))
