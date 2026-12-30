#!/usr/bin/env python3
"""Compact electrically polarizable heavy neutral oscillator, finite-volume Schur control."""
import numpy as np
import scipy.linalg as la
import json
def heavy_compact():
    # Non-removable compact polarization coupling after exact oscillator translation.
    # Single square: E=m times boundary, C p = 2 p_normalized.
    eps=1.4;K=1.8;r=.8;M=10;N=15
    m=np.arange(-M,M+1);d=len(m)
    S=np.diag(np.ones(d-1),-1);I=np.eye(d);J=np.eye(N)
    rows=[]
    for Om in [3.,6.,12.,24.,48.,96.,192.]:
        g=r*Om;OmL=np.sqrt(Om*Om+g*g/eps);c=g/(eps*OmL*OmL)
        eff=eps+g*g/Om**2
        a=np.diag(np.sqrt(np.arange(1,N)),1)
        p=-1j*np.sqrt(OmL/2)*(a-a.T)
        T=la.expm(1j*2*c*p)
        alpha=np.exp(-c*c*OmL) # ||curl row||²=4
        H=np.kron(2*np.diag(m*m)/eff,J)+np.kron(I,OmL*np.diag(np.arange(N)))
        H=H+K*(np.eye(d*N)-(np.kron(S,T)+np.kron(S.T,T.conj().T))/2)
        P=H[::N,::N]
        P0=2*np.diag(m*m)/eff+K*(I-alpha*(S+S.T)/2)
        perr=float(np.linalg.norm(P-P0))
        Q=np.arange(d*N)%N!=0
        b=K*np.sqrt(1-alpha*alpha)
        norm=float(la.svdvals(H[Q,:][:,~Q])[0])
        assert perr<1e-11 and norm<=b+1e-11
        e=la.eigvalsh(H);f=la.eigvalsh(P0)
        rowsk=[]
        for k in range(4):
            if f[k]>=OmL-1e-9:continue
            bound=b*b/(OmL-f[k]);err=float(f[k]-e[k])
            assert err>=-1e-10 and err<=bound+1e-10
            rowsk.append(dict(index=k,energy=float(e[k]),projected=float(f[k]),error=err,bound=float(bound)))
        rows.append(dict(Omega=Om,Omega_L=float(OmL),g=g,epsilon_eff=eff,alpha=float(alpha),P_residual=perr,actual_offdiag_norm=norm,offdiag_bound=float(b),levels=rowsk))
    return rows


if __name__=='__main__': print(json.dumps(heavy_compact(),indent=2))
