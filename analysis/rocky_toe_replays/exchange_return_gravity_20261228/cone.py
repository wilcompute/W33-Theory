"""A reversible exchange lift, gauge loops, and a rotating horizon test."""
import numpy as np
from scipy.linalg import expm
from horizon import X,Y,bracket
import json


def walk():
    # Edge Hilbert space, self loops and two neighbors per site.
    n=19
    p=.24
    A=np.zeros((3*n,n))
    S=np.zeros((3*n,3*n))
    for j in range(n):
        for m in (-1,0,1):
            e=3*j+m+1
            A[e,j]=np.sqrt(p if m else 1-2*p)
            S[3*((j+m)%n)-m+1,e]=1
    I=np.eye(len(A))
    U=S@(2*A@A.T-I)
    P=A.T@S@A
    assert np.allclose(U.T@U,I)
    l,V=np.linalg.eigh(P)
    residual=0.
    for x,f in zip(l[:-1],V.T[:-1]):
        z=np.exp(1j*np.arccos(x))
        v=A@f-z*S@A@f
        residual=max(residual,float(np.linalg.norm(U@v-z*v)))
    assert residual<1e-12
    return dict(residual=residual,low_k_speed=float(np.sqrt(2*p)))


def loops():
    data=[]
    for e in [.2,.1,.05,.025]:
        A=expm(e*X)
        B=expm(e*Y)
        W=A@B@A.conj().T@B.conj().T
        c=2*(3-np.trace(W).real)/e**4
        data.append([e,float(c)])
    assert abs(c-np.linalg.norm(bracket(X,Y))**2)<.01
    return data


def kerr(r,theta,a=.8):
    # Doran coordinates, M=1. A triangular spatial coframe and radial shift.
    B=r*r+a*a
    s=np.sin(theta)
    R=r*r+a*a*np.cos(theta)**2
    E=np.array([[np.sqrt(R/B),0,-np.sqrt(2*r/R)*a*s*s],
                [0,np.sqrt(R),0],[0,0,np.sqrt(B)*s]])
    shift=np.array([np.sqrt(2*r*B)/R,0.,0.])
    H=E.T@E
    g=np.zeros((4,4))
    g[1:,1:]=H
    g[0,1:]=g[1:,0]=H@shift
    g[0,0]=shift@H@shift-1
    # Exact frozen-cell symbol of equal pair weights along inverse-frame columns
    D=np.linalg.inv(E)@np.linalg.inv(E).T
    inv=np.linalg.inv(g)
    assert np.allclose(inv[1:,1:],D-np.outer(shift,shift))
    assert np.isclose(inv[1,1],(B-2*r)/R)
    assert np.isclose(np.linalg.det(g),-(R*s)**2)
    # Acoustic Hamiltonian frequencies: omega=-shift.k +/- sqrt(k.D.k)
    speed=np.sqrt(D[0,0])-shift[0]
    # A static symmetric transport alone cannot yield this inverse metric.
    return dict(r=r,theta=theta,normal=float(inv[1,1]),outgoing=float(speed),
                radial_azimuthal=float(H[0,2]))


if __name__=='__main__':
    rows=[kerr(r,t) for t in [.5,1.3] for r in [1.5,1.6,1.7]]
    assert all(abs(x['outgoing'])<1e-12 for x in rows if x['r']==1.6)
    print(json.dumps(dict(walk=walk(),loops=loops(),kerr=rows),indent=2))
