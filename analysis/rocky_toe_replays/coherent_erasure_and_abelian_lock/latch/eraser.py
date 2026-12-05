"""Untwist the terminal record leak by measuring the emitted temporal mode coherently."""
import numpy as np
from scipy.linalg import expm, solve_sylvester, null_space, schur
from itertools import product

N=8
P=np.zeros((N,N));P[-1,-1]=1
j0=np.sqrt(np.arange(1,N)*np.arange(N-1,0,-1))/2
def hamiltonian(r):
    j=j0*r.uniform(.8,1.2,N-1)
    return np.diag(r.uniform(-.4,.4,N))+np.diag(j,1)+np.diag(j,-1)
def actual(H,k,ds):
    A=[-1j*(H+d*P)-k*P/2 for d in ds]
    # G_ij=<emission_i|emission_j>.
    return np.array([[solve_sylvester(x.conj().T,y,-k*P)[0,0] for y in A] for x in A]),A
def target(k,ds):
    return k/(k+1j*(ds[None,:]-ds[:,None]))
def mode_cols(G):
    # Columns have inner products G. Implemented as three orthogonal collected modes.
    return np.linalg.cholesky(G).conj().T
def equal_herald(C):
    G=C.conj().T@C; one=np.ones(C.shape[1])
    u=C@np.linalg.solve(G,one)
    f=u/np.linalg.norm(u)
    return f.conj()@C

def three_outcomes(C):
    # Equally spaced detunings ⇒ shift sends columns 0,1 to 1,2 isometrically.
    X,Y=C[:,:-1],C[:,1:]
    U=Y@np.linalg.pinv(X)+null_space(Y.conj().T)@null_space(X.conj().T).conj().T
    assert np.linalg.norm(U.conj().T@U-np.eye(3))<1e-10
    D,Q=schur(U,output='complex')
    assert np.max(abs(D-np.diag(np.diag(D))))<1e-9
    read=Q.conj().T@C
    z=np.diag(D)
    corrected=read/z[:,None]**np.arange(3)[None,:]
    err=np.max(abs(corrected-corrected[:,:1]))
    assert abs(np.sum(abs(corrected[:,0])**2)-1)<1e-12
    return err,abs(corrected[:,0])**2

def main():
    r=np.random.default_rng(20261205);k=1.75
    e0=e1=e2=e3=0
    for _ in range(48):
        H=hamiltonian(r)
        ds=np.array([-.27,.58,3.31])
        G,A=actual(H,k,ds)
        G0=target(k,ds)
        e0=max(e0,np.max(abs(G-G0)))
        # Shows same Gram without assuming close H or identical a(t).
        C,B=mode_cols(G),mode_cols(G0)
        # Calibrated passive map between the orthonormal coordinates.
        U=B@np.linalg.inv(C)
        e1=max(e1,np.max(abs(U.conj().T@U-np.eye(3))))
        e2=max(e2,np.max(abs(equal_herald(C)-np.ones(3)/np.sqrt(3))))
        T=k*.2*np.arange(3)
        C=mode_cols(actual(H,k,T)[0])
        eps,p=three_outcomes(C)
        e3=max(e3,eps)
    assert max(e0,e1,e2,e3)<1e-8
    print('48 clocks: Gram, temporal-subspace converter unitarity, 1/3 herald, three-port eraser residuals',e0,e1,e2,e3)
    # Compare raw arrival (measured before converting coherently), for an explicit sample.
    H=hamiltonian(np.random.default_rng(912))
    ds=np.array([0.,k,2*k]);G,A=actual(H,k,ds)
    for t in (2.,3.,4.,5.):
        q=[float(k*abs(expm(a*t)[-1,0])**2) for a in A]
        print('raw time',t,'record-dependent densities',q)
    ep,p=three_outcomes(mode_cols(G)); print('three-port state-independent probabilities',p.tolist())
    # At loss of full reservoir access a single equal-mode herald can still be used.
    print('equal one-mode amplitudes',equal_herald(mode_cols(G)))
if __name__=='__main__':main()
