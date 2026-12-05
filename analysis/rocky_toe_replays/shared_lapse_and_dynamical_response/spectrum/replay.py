"""Exact sector identities and finite-depth Gaussian insertion falsifier."""
import json
import numpy as np
from itertools import product
from scipy.optimize import brentq

def delta(k,eta): return eta*np.sum(1-np.cos(k))

def lehmann(k,z,M,eta):
    d=delta(k,eta)
    return .5/(z-M-d)+.5/(z+M-d)

def check_add_remove():
    N=8; M=5.; eta=.01
    # Real-space exact one-excitation reduction of the interacting atom array.
    S=np.roll(np.eye(N),1,axis=0)
    lap=np.eye(N)-(S+S.T)/2
    H=np.kron(lap,np.eye(N**2))+np.kron(np.eye(N),np.kron(lap,np.eye(N)))+np.kron(np.eye(N**2),lap)
    x=np.arange(N**3); r=np.array(np.unravel_index(x,(N,)*3)).T
    for m in [(0,0,0),(1,2,3),(4,0,4),(4,4,4)]:
        k=2*np.pi*np.array(m)/N
        v=np.exp(1j*r@k)/np.sqrt(N**3)
        d=delta(k,eta)
        assert np.linalg.norm(H@v-d/eta*v)<1e-14
        for z in [1j,.2+.3j,2+.2j]:
            gp=.5/(z-M-d)+.5/(z+M-d)
            assert abs(gp-(z-d)/((z-d)**2-M**2))<1e-14
        assert abs(lehmann(k,d,M,eta))<1e-14
    return dict(M=M,eta=eta,guaranteed_many_body_gap=min(9*M/17,M-6*eta),dispersion_test_volume=N**3)

def params(k,N=32,M=5.,eta=.01,u=.2):
    r=.25+.5*np.sum(1-np.cos(k)); d=delta(k,eta); s=u*np.linalg.norm(np.sin(k))
    T=r*np.eye(N)+np.eye(N,k=-1)
    K=s*s*np.eye(N)+T@T.T
    return s,d,T,K

def rank_check(k):
    s,d,T,K=params(k)
    # Only valid where d>0, used in patches about a nonzero Wilson corner.
    return s*(25/d-d)*np.linalg.solve(K,np.eye(len(T))[0])[0]

def resolve(m):
    k0=np.pi*np.array(m)
    rays=np.vstack([np.eye(3),np.array([[1.,1,1],[-1.,2,3]])])
    rays/=np.linalg.norm(rays,axis=1)[:,None]
    out=[]
    for v in rays:
        d=brentq(lambda t:rank_check(k0+t*v)-1,0,.3,xtol=5e-16)
        k=k0+d*v;s,h,T,K=params(k);N=len(T)
        A=np.linalg.solve(K,np.eye(N)[0]); B=T.T@A/s; C=-5*A[0]/h
        eig=np.r_[A,B,C];eig/=np.linalg.norm(eig)
        e0=np.eye(N)[0]
        H=np.block([[s*np.eye(N)+h*np.outer(e0,e0),T,5*e0[:,None]],
                    [T.T,-s*np.eye(N),np.zeros((N,1))],
                    [5*e0[None,:],np.zeros((1,N)),np.array([[h]])]])
        assert np.linalg.norm(H@eig)<5e-13 and abs(np.linalg.eigvalsh(H)[np.argmin(abs(np.linalg.eigvalsh(H)))])<1e-12
        dd=(rank_check(k0+(d+1e-6)*v)-rank_check(k0+(d-1e-6)*v))/2e-6
        assert dd>2 and eig[N]**2>.32
        out.append(dict(ray=v.tolist(),radius=d,near_B1_residue=eig[N]**2,far_BN_residue=eig[2*N-1]**2,
                        regulator_derivative=dd,zero_matrix_residual=float(np.linalg.norm(H@eig))))
    return dict(corner=m,raw_green_zero_shift=delta(k0,.01),zero_energy_pocket=out)

if __name__=='__main__':
    print(json.dumps(dict(interacting=check_add_remove(),
                          gaussian_insertion=[resolve(m) for m in product(range(2),repeat=3) if any(m)]),indent=2))
