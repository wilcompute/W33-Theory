"""Replay two distinct strict-local ticks with conservation and a matched IR slope."""
import json
import numpy as np
from itertools import product

eps=.5
I=np.eye(2)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
a=eps/2
b=(1-a*a)**.5
As=[a*pauli[j]+b*pauli[(j+1)%3] for j in range(3)]
Bs=[a*pauli[j]-b*pauli[(j+1)%3] for j in range(3)]
for A,B in zip(As,Bs):
    assert np.allclose(A@A,I) and np.allclose(B@B,I)
def step(k,A,B):
    c,s=np.cos(k),np.sin(k)
    return (c*I-1j*s*A)@(c*I-1j*s*B)
def dirac(k):
    U=I
    for j in range(3):
        U=U@step(k[j],As[j],Bs[j])
    return U
def maxwell(k):
    g=np.expm1(1j*np.array(k))
    x,y,z=g
    C=np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
    Ct=C.conj().T
    I=np.eye(3)
    M=np.block([[I-eps**2*Ct@C,eps*Ct],[-eps*C,I]])
    G=np.block([[I,-eps/2*Ct],[-eps/2*C,I]])
    gauss=np.block([[g.conj()[None,:],np.zeros((1,3))],
                    [np.zeros((1,3)),g[None,:]]])
    assert np.linalg.norm(gauss@M-gauss)<1e-12
    assert np.linalg.norm(M.conj().T@G@M-G)<1e-12
    assert np.linalg.eigvalsh(G)[0] >= 1-eps*np.sqrt(3)-1e-12
    return g

for k in product(np.linspace(-np.pi,np.pi,11),repeat=3):
    U=dirac(k)
    assert np.linalg.norm(U.conj().T@U-I)<1e-12
    F=(I-U).conj().T@(I-U)
    assert np.linalg.norm(U.conj().T@F@U-F)<1e-12
    maxwell(k)

def phases(k):
    U=dirac(k)
    thetaD=np.abs(np.angle(np.linalg.eigvals(U)[0]))
    g=maxwell(k)
    thetaM=2*np.arcsin(eps*np.linalg.norm(g)/2)
    return thetaD,thetaM
E=[]
for q in (1e-4,1e-3,1e-2,.1,.5,1):
    for v in (np.array((1,0,0)),np.array((1,1,1))/np.sqrt(3)):
        d,m=phases(q*v)
        E.append([q,v.astype(float).tolist(),d/q,m/q])
assert abs(E[0][2]-eps)<1e-6 and abs(E[1][2]-eps)<1e-4
s=1e-4
dsmall,msmall=phases((s,s,s))
dcurv=(eps**2-6*a*b)/np.sqrt(3)
assert abs((dsmall-eps*np.sqrt(3)*s)/s**2-dcurv)<.001
assert abs((msmall-eps*np.sqrt(3)*s)/s**2)<.001
a0,b0=phases((.4,.4,.4))
assert abs(a0-b0)>1e-3
print(json.dumps(dict(eps=eps,point_grid=11**3,
    rigorous_shadow_metric_floor=1-eps*np.sqrt(3),
    slope_records=E,dirac_diagonal_second_order_coefficient=dcurv,diagonal_phase_at_k_point4=[a0,b0]),indent=2))
