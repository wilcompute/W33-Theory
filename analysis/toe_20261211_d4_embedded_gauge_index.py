#!/usr/bin/env python3
"""Finite D4 Wilson-overlap index in noncommuting SU2 gauge backgrounds.
Numerical full eigenspectrum, not a general admissibility or index theorem.
Uses the free symbol of toe_20261211_d4_global_degree_control.py.
Unit flux on each of two lattice-basis coordinate planes; index sign fixed
by gamma5 convention below. SU3/Spin10/E6 numbers are direct-sum consequences
in this root-SU2 embedding, not simulations of arbitrary exceptional fields.
"""
import numpy as np,itertools as it
from scipy.linalg import eigvalsh
from collections import Counter
B=np.array([[1,0,0,0],[-1,1,0,0],[0,-1,1,1],[0,0,-1,1]])
I=np.eye(4,dtype=int)
roots=[I[i]+s*I[j] for i,j in it.combinations(range(4),2) for s in [-1,1]]
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1]);E=np.eye(2)
g=[np.kron(X,X),np.kron(X,Y),np.kron(X,Z),np.kron(Y,E)]
g5=g[0]@g[1]@g[2]@g[3]
assert np.allclose(g5@g5,np.eye(4))
def links(L,root):
    pts=np.array(list(it.product(range(L),repeat=4)))
    a=np.rint(np.linalg.solve(B,root)).astype(int)
    assert np.array_equal(B@a,root)
    y=pts+a
    dest=np.ravel_multi_index((y%L).T,(L,)*4)
    phase=sum((pts[:,i]+a[i]/2)*a[j]-L*(y[:,i]//L)*y[:,j]
              for i,j in [(0,1),(2,3)])*2*np.pi/L**2
    return dest,phase
def kernel(L,charge=None,eps=0):
    n=L**4;dim=n if charge is not None else 2*n
    h=np.zeros((4*dim,4*dim),complex);link_data=[]
    for t,root in enumerate(roots):
        dest,phase=links(L,root)
        u=np.zeros((dim,dim),complex)
        if charge is not None:
            u[np.arange(n),dest]=np.exp(1j*charge*phase)
        else:
            V=np.cos(eps)*E+1j*np.sin(eps)*[X,Y,Z][t%3]
            U=V@np.array([np.diag([np.exp(1j*p),np.exp(-1j*p)]) for p in phase])
            link_data.append((dest,U))
            for i,j in enumerate(dest):u[2*i:2*i+2,2*j:2*j+2]=U[i]
        h+=np.kron(g5,(2*np.eye(dim)-u-u.conj().T)/12)
        h+=np.kron(g5@sum(v*ga for v,ga in zip(root,g)),(u-u.conj().T)/12)
    assert np.allclose(h,h.conj().T)
    loops=[]
    for a,b in it.combinations(range(len(link_data)),2):
        da,ua=link_data[a];db,ub=link_data[b];i=0;j=da[i];k=db[i]
        assert db[j]==da[k]
        loops.append(ua[i]@ub[j]@ua[k].conj().T@ub[i].conj().T)
    comm=max((np.linalg.norm(a@b-b@a,2) for a,b in it.combinations(loops,2)),default=0)
    return h,np.kron(g5,np.eye(dim)),comm
def index(h):
    ev=eigvalsh(h,check_finite=False)
    assert min(abs(ev))>1e-8
    return -int(np.sign(ev).sum())//2,float(min(abs(ev)))
def main():
    for L in [2,3,4]:
        for q in [0,1,-1]:
            h,m,_=kernel(L,q)
            for mu in [.5,1.,1.5,2.1]:
                idx,gap=index(h-mu*m)
                print('U1',L,q,mu,idx,gap)
                if mu==1:assert idx==(0 if q==0 else -1)
    h0,m,_=kernel(3,None,0);h,m,comm=kernel(3,None,.03)
    idx0,gap0=index(h0-m);idx,gap=index(h-m)
    delta=np.linalg.norm(h-h0,2);bound=2*(1+np.sqrt(2))*.03
    assert idx0==idx==-2 and comm>1e-4 and delta<bound<gap0
    print('SU2 index,gap,commutator,delta,bound:',idx,gap,comm,delta,bound)
    # The analytic perturbation bound follows from 12 terms, norm gamma(root)=sqrt2,
    # ||U'-U||<=eps, and denominator 12 for each oriented shift and its adjoint.
    E8=[2*(s*np.eye(8,dtype=int)[i]+t*np.eye(8,dtype=int)[j])
        for i,j in it.combinations(range(8),2) for s,t in it.product([-1,1],repeat=2)]
    E8 += [np.array(s) for s in it.product([-1,1],repeat=8) if np.prod(s)==1]
    weights=[x for x in E8 if x[0]-x[1]==2 and x[1]==x[2]]
    e6=Counter((x[3]-x[4])//2 for x in weights)
    spin=Counter((s[0]-s[1])//2 for s in it.product([-1,1],repeat=5) if np.prod(s)==1)
    assert len(weights)==27 and e6=={0:15,-1:6,1:6}
    assert spin=={0:8,-1:4,1:4}
    print('root SU2 weights',e6,spin,'embedded indices SU3 Spin10 E6:',idx,4*idx,6*idx)
    # Fermion determinant alone cannot select regulator: -average log(d^2+(W-mu)^2)
    # ~ -2 log|mu| as |mu|->infinity; additional stabilizing dynamics necessary.
    print('PASS finite-volume embedded gauge index; no dynamical mass selection claimed')
if __name__=='__main__':main()
