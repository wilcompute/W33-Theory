"""Exact zero-energy elimination plus first-order, symmetry-preserving Hubbard test."""
from itertools import product
import json
from math import acos, pi, sin, cos, sqrt
import numpy as np
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
eta=.25
M=1.25
v=1.6
r=1.0
b=np.array([-sqrt(eta),sqrt(1-eta)])
B=np.outer(b,b)
F=np.diag([0.,1.])
C=np.kron(1j*S[1],np.eye(2))
eye=np.eye(4)
def d(k,shift=0):
    x,y,z=k
    return np.array([v*sin(x),v*sin(y),shift-cos(z)+r*(2-cos(x)-cos(y))])
def H(k,shift=0):
    return np.kron(M*S[2],B)+np.kron(np.einsum('a,aij->ij',d(k,shift),S),F)
def top(k,shift):
    w,u=np.linalg.eigh(H(k,shift))
    return w,u[:,:2]
def grid_average(n):
    rho=np.zeros((2,2),complex);max_sym=0.
    ks=(np.arange(n)+.5)*2*pi/n-pi
    for k in product(ks,repeat=3):
        w,u=top(k,0)
        uf=u[[1,3],:]
        rho+=uf@uf.conj().T
        h=H(k)
        max_sym=max(max_sym,np.max(abs(C@h.conj()@C.conj().T+h)))
    rho/=n**3
    sigma=np.eye(2)/2-rho
    assert abs(np.trace(rho)-1)<1e-12 and abs(sigma[0,1])<1e-12 and max_sym<1e-12
    return float(sigma[0,0].real),float(max_sym)
def chern(center,shift,rad=.14,n=8):
    # Six outward-oriented faces of a cube; determinant links use the full
    # rank-two occupied bundle. Coincident edge samples are reused.
    vs=np.linspace(-rad,rad,n+1); cache={}
    def frame(q):
        k=tuple(np.round(q,13))
        if k not in cache: cache[k]=top(k,shift)[1]
        return cache[k]
    def link(a,b):
        z=np.linalg.det(a.conj().T@b)
        return z/abs(z)
    total=0.
    for axis in range(3):
        j=(axis+1)%3;l=(axis+2)%3
        for side in (-1,1):
            for a,c in product(range(n),repeat=2):
                square=[]
                for x,y in ((a,c),(a+1,c),(a+1,c+1),(a,c+1)):
                    q=np.array(center,float)
                    q[axis]+=side*rad;q[j]+=vs[x];q[l]+=vs[y]
                    square.append(frame(q))
                total+=side*np.angle(np.prod([link(square[i],square[(i+1)%4]) for i in range(4)]))
    return float(total/(2*pi))
def scan(U,sigma):
    h=U*sigma; z0=acos(h)
    nodes=[]
    for s in (-1,1):
        q=np.array([0.,0.,s*z0])
        W=np.linalg.eigvalsh(H(q,h));l=1e-5
        speeds=[float(np.linalg.eigvalsh(H(q+l*a,h))[2]/l) for a in np.eye(3)]
        ch=chern(q,h)
        assert max(abs(W[1]),abs(W[2]))<1e-12 and abs(abs(ch)-1)<1e-10
        assert np.max(abs(np.array(speeds)-[eta*v,eta*v,eta*abs(sin(z0))]))<6e-6
        nodes.append(dict(kz=float(q[2]),speeds=speeds,chern=round(ch),heavy=float(W[-1])))
    assert sum(n['chern'] for n in nodes)==0
    return dict(hubbard_U=U,hf_fast_z=h,nodes=nodes,pole_slow_residue=1-eta)
def folded_gap(w):
    # At reduced k_z=π/2, original valleys ±π/2. A period-two σz
    # perturbation on the fast rail couples the two opposite charges.
    a=H([0,0,pi/2]);b=H([0,0,-pi/2]);q=w*np.kron(S[2],F)
    spec=np.linalg.eigvalsh(np.block([[a,q],[q,b]]))
    g=float(spec[4]-spec[3])
    assert abs(g-2*min(abs(np.linalg.eigvalsh(M*B+w*F)[0]),abs(np.linalg.eigvalsh(M*B-w*F)[0])))<1e-12
    return g
if __name__=='__main__':
    av={str(n):grid_average(n) for n in (16,24,32)}
    s=av['32'][0]
    print(json.dumps(dict(grid=av,tests=[scan(U,s) for U in (0.,.1,.25)],
                          paired_folded_point_gaps={str(w):folded_gap(w) for w in (.001,.01)}),
                     indent=2))
