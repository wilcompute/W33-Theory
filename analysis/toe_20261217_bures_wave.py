"""Two-qubit tangent metric, Ward constraints, and lattice helicity test."""
from pathlib import Path
import numpy as np
from scipy.linalg import null_space
import json
from itertools import combinations_with_replacement
tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
p=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
basis=[]
for a,b in combinations_with_replacement(range(3),2):
    E=np.zeros((3,3))
    E[a,b]=E[b,a]=1
    basis.append(E/np.linalg.norm(E))
basis=np.array(basis)
fields=np.array([sum(e[i,j]*np.kron(p[i],p[j]) for i in range(3) for j in range(3))/4 for e in basis])
assert np.allclose(fields.reshape(6,16)@fields.reshape(6,16).conj().T,np.eye(6)/4)
def kernel(k):
    f=np.exp(1j*(tetra@k))
    d=tetra.T@f/4
    s=np.vdot(d,d).real
    assert np.isclose(s,1-abs(f.mean())**2)
    C=np.column_stack([np.trace(basis,axis1=1,axis2=2),basis@d.conj()]).T
    F=null_space(C)
    assert F.shape==(6,2)
    return s,F,C
def helicity(v,r):
    k=v*r
    s,F,C=kernel(k)
    x,y,z=v
    G=1j*np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    L=np.einsum('aij,bij->ab',basis,G@basis-basis@G)
    w,U=np.linalg.eigh(F.conj().T@L@F)
    return w,F@U
def sphere(r,N):
    psi=[]
    gap=3.
    for t in np.linspace(0,np.pi,N+1):
        row=[]
        for phi in np.arange(2*N)*np.pi/N:
            v=np.array([np.sin(t)*np.cos(phi),np.sin(t)*np.sin(phi),np.cos(t)])
            w,P=helicity(v,r)
            gap=min(gap,min(abs(w)))
            row.append(P)
        psi.append(row)
    f=np.array(psi)
    def link(a,b):
        v=(a.conj()*b).sum(axis=2)
        return v/abs(v)
    T=link(f[:-1],f[1:])
    V=link(f,np.roll(f,-1,axis=1))
    flux=np.angle(T*V[1:]*np.roll(T,-1,axis=1).conj()*V[:-1].conj())
    ch=flux.sum((0,1))/(2*np.pi)
    assert np.allclose(np.sort(ch),[-4,4])
    return dict(radius=r,N=N,min_helicity=gap,chern=ch.tolist(),max_flux=abs(flux).max())
def run():
    rng=np.random.default_rng(318)
    for _ in range(256):
        k=rng.normal(size=3)
        s,F,C=kernel(k)
        assert np.linalg.norm(C@F)<1e-12
        h=F@(rng.normal(size=2)+1j*rng.normal(size=2))
        # A trace or a longitudinal source has zero TT projection
        assert np.linalg.norm(F.conj().T@C.conj().T)<1e-12
        # At the maximally mixed state the local marginals carry no linear signal
        rho=np.einsum('a,aij->ij',h.real,fields).reshape(2,2,2,2)
        assert np.allclose(np.trace(rho,axis1=1,axis2=3),0)
        assert np.allclose(np.vdot(rho,rho),np.linalg.norm(h.real)**2/4)
    return [sphere(r,n) for r in (.03,.4,1.) for n in (12,24)]
if __name__=='__main__':
    rows=run()
    print(rows[-1])
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
