"""Two-clock cut susceptibility; no full 3D finite-link diagonalization."""
import json
from math import ceil, cos, pi, sin, sqrt
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.optimize import brentq

def ground(eta,R,c=1):
    k=np.arange(-R,R+1)
    t=1/eta**2
    d=2*t+.5*(eta*k)**2
    off=np.full(d.size-1,-t*c)
    E,V=eigh_tridiagonal(d,off,select='i',select_range=(0,2),lapack_driver='stebz')
    v=V[:,0]
    if v.sum()<0:v=-v
    C=float(v[1:]@v[:-1])
    Hv=d*v
    Hv[:-1]+=off*v[1:]; Hv[1:]+=off*v[:-1]
    res=sqrt(float(np.linalg.norm(Hv-E[0]*v)**2+t*t*c*c*(v[0]**2+v[-1]**2)))
    # Kinetic is positive even for c in (0,1]; Schur lower bound.
    b=.5*(eta*(R+1))**2
    if b>E[1]:
        lo=E[1]-(t*c)**2/(b-E[1])
        if lo>E[0]:
            coh_err=2*sqrt(2)*res/(lo-E[0])
            return E,C,coh_err
    return E,C,None

def limit(eta):
    # Large cutoff chosen for easy quantitative Schur separation.
    R=max(30,ceil(6*eta**(-3)))
    E,C,err=ground(eta,R)
    assert err is not None and err<3e-8
    G=float(E[1]-E[0])
    return dict(delta_over_g=eta,cutoff=R,electric_ratio=C,neutral_gap=G,
                normalized_combined_ratio=2*C/G**2,coherence_residual_estimate=err)

def finite(eta,K):
    delta=2*pi/K
    R=(K+5)//6-1
    E,C,_=ground(eta,R)
    th=delta
    F,c,_=ground(eta,R,cos(th/2))
    # Concavity gives rigorous symbolic bounds around the normalized ratio;
    # evaluating levels here uses doubles and is not an interval procedure.
    prefactor=(sin(th/4)/(th/4))**2
    normalized_gap=4*(F[0]-E[0])/(delta/eta)**2
    assert prefactor*c-3e-9<=normalized_gap<=prefactor*C+3e-9
    return dict(delta_over_g=eta,K=K,g=delta/eta,electric_ratio=normalized_gap,
                lower_hellmann_feynman=prefactor*c,upper_hellmann_feynman=prefactor*C)

def full_matrix_check(K,eta,n):
    R=(K+5)//6-1; d=2/eta**2; t=.5/eta**2
    states=[(a,(a+r)%K) for a in range(K) for r in range(-R,R+1)]
    index={v:j for j,v in enumerate(states)}
    A=np.zeros((len(index),len(index)))
    F=np.zeros((len(index),2*R+1),complex)
    for (a,b),j in index.items():
        r=((b-a+K//2)%K-K//2)
        A[j,j]=d+.5*(r*eta)**2
        F[j,r+R]=np.exp(2j*pi*n*(a+r/2)/K)/sqrt(K)
        for da,db in ((1,0),(-1,0),(0,1),(0,-1)):
            y=index.get(((a+da)%K,(b+db)%K))
            if y is not None:
                A[y,j]-=t
    H=F.conj().T@A@F
    assert np.linalg.norm(A@F-F@H)<3e-14
    out=ground(eta,R,cos(pi*n/K))[0]
    assert np.max(abs(np.linalg.eigvalsh(H)[:3]-out))<2e-12

if __name__=='__main__':
    for K in (9,18):
        for n in (-2,-1,0,1,2):full_matrix_check(K,.8,n)
    flow=[limit(eta) for eta in (.08,.12,.18,.25,.35,.5,.75,1.,1.25,1.5,2.,3.,4.,8.)]
    threshold={}
    for v in (.99,.95,.9,.5,.1):
        eta=float(brentq(lambda x:limit(x)['electric_ratio']-v,.08,4))
        threshold[str(v)]=eta
    z=float(brentq(lambda x:limit(x)['normalized_combined_ratio']-1,1,1.25))
    print(json.dumps(dict(simultaneous=flow,numerical_thresholds=threshold,false_positive=limit(z),
                          finite=[finite(x,K) for x in (.5,1.,2.) for K in (18,36,72,144,288)]),indent=2))
