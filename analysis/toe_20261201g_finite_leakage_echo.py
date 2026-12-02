"""Finite-duration logical-plus-leakage control surrogate, NOT native 462D exchange."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np,json
from scipy.linalg import expm
from math import pi
d=9;w=np.exp(2j*pi/3);I=np.eye(d);target=np.diag([w**(j*k) for j in range(3) for k in range(3)])
local=w**2*np.kron(np.diag([1,w,w]),np.diag([1,w,w]))
def pulses(n):
    out=[]
    for j in range(3):
        S=np.roll(np.eye(3),-j,axis=0)
        if n:
            a=1/3;p=np.full(3,(1+a/(3*n))/3);p[0]=(1-2*a/(3*n))/3
            v=[S@(np.sqrt(p)*w**(k*np.arange(3))) for k in range(3)]
            for z in (v if n==1 else v+v[::-1]):
                u=np.zeros(10,complex);u[3*j:3*j+3]=z
                out.append((np.outer(u,u.conj()),2*pi))
        u=np.zeros(10);u[3*j+(-j)%3]=1
        out.append((np.outer(u,u),2*pi/3))
    return out
rng=np.random.default_rng(20261201)
v=rng.normal(size=9)+1j*rng.normal(size=9);v/=np.linalg.norm(v)
V=np.zeros((10,10),complex);V[:9,9]=v;V[9,:9]=v.conj()
D=np.diag([0.]*9+[2.3]);R=np.diag([1.]*9+[-1.])
assert np.max(abs(R@V@R+V))<1e-12
def run(n,eps,delta,refocus):
    U=np.eye(10,dtype=complex)
    for P,t in pulses(n):
        H=(1+eps)*P+D
        if refocus:
            h=t/refocus
            # Two parity kicks per interval; equivalent toggling Hamiltonians.
            a=expm(1j*h*(H+delta*V)/4)
            b=expm(1j*h*(H-delta*V)/2)
            W=np.linalg.matrix_power(a@b@a,refocus)
        else: W=expm(1j*t*(H+delta*V))
        U=W@U
    K=target.conj().T@local@U[:9,:9]
    survival=float(np.trace(K.conj().T@K).real/d)
    F=float((np.trace(K.conj().T@K).real+abs(np.trace(K))**2)/(d*(d+1)))
    return dict(n=n,epsilon=eps,coupling=delta,subdivisions=refocus,average_leakage=max(0,1-survival),infidelity=max(0,1-F),worst_leakage=float(np.linalg.norm(I-K.conj().T@K,2)),duration=sum(t for P,t in pulses(n)),ideal_parity_kicks=2*refocus*len(pulses(n)))
rows=[run(n,.01,.02,r) for n in range(3) for r in [0,1,2,4,8,16,32]]
for n in range(3):
    a=rows[7*n+5];b=rows[7*n+6]
    assert 10<a["average_leakage"]/b["average_leakage"]<25
assert all(run(n,0,0,0)["infidelity"]<1e-12 for n in range(3))
print("RESULT "+json.dumps(dict(rows=rows,scope="Ten-level finite-duration rank-one drive; static detuned leakage state and fixed coupling, ideal instantaneous parity and local controls. No native exchange/CSS implementation.")),flush=True)
