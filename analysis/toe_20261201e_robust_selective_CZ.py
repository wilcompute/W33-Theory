"""Robust ternary CZ from positive selective phase pulses and a tight-frame correction."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2';os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
w=np.exp(2j*np.pi/3);theta=2*np.pi/3;I=np.eye(3,dtype=complex)
p0=np.diag([1.,0,0]);L=np.diag([1,w,w]);F=w**np.outer(np.arange(3),np.arange(3))/np.sqrt(3)
def P(v):return np.outer(v,v.conj())
def phase(p,t):return I+np.expm1(1j*t)*p
# Three 2pi identity pulses: theta P0 + 2pi sum P_j proportional to I.
v=np.array([[np.sqrt(7/27),np.sqrt(10/27)*w**j,np.sqrt(10/27)*w**(2*j)] for j in range(3)])
ps=[P(x) for x in v];T=theta*p0+2*np.pi*sum(ps)
assert np.linalg.norm(T-(20*np.pi/9)*I)<1e-12
def block(e,robust):
    U=phase(p0,theta*(1+e))
    if robust:
        for p in ps:U=phase(p,2*np.pi*(1+e))@U
    return U
# exact ternary phase identity jk=j²+k²+2+[j+k=0]
target=np.diag([w**(j*k) for j in range(3) for k in range(3)])
def cz(e,robust):
    G=np.zeros((9,9),complex);B=block(e,robust)
    for j in range(3):
        S=np.roll(I,-j,axis=0);G[3*j:3*j+3,3*j:3*j+3]=S@B@S.conj().T
    return w**2*np.kron(L,L)@G
def metrics(U):
    D=target.conj().T@U;a=np.angle(np.trace(D))
    return dict(error=float(np.linalg.norm(D*np.exp(-1j*a)-np.eye(9),2)),infidelity=float(1-(abs(np.trace(D))**2+9)/90))
rows=[]
for e in [0.,1e-5,3e-5,1e-4,3e-4,.001,.003,.01,.03]:
    b=metrics(cz(e,False));r=metrics(cz(e,True))
    row=dict(fractional_phase_error=e,bare=b,robust=r);rows.append(row);print(json.dumps(row),flush=True)
assert rows[3]['robust']['error']<rows[3]['bare']['error']/100
# Exact minimum support after arbitrary row/column phase corrections for p=3,5,7.
census=[]
for p in [3,5,7]:
    best=-1;cnt=0;example=None
    from itertools import product
    for b0 in product(range(p),repeat=p-1):
        b=np.array((0,)+b0);a=[];z=0
        for j in range(p):
            c=np.bincount((j*np.arange(p)-b)%p,minlength=p);a.append(int(np.argmax(c)));z+=int(max(c))
        if z>best:best=z;cnt=0;example=dict(row=a,col=b.tolist())
        if z==best:cnt+=1
    census.append(dict(p=p,minimum_selective_phases=p*p-best,max_zero_entries=best,normalized_column_vectors=cnt,example=example))
    print(json.dumps(census[-1]),flush=True)
out=dict(rows=rows,tight_frame_residual=float(np.linalg.norm(T-(20*np.pi/9)*I)),bare_pulses=3,robust_pulses=12,census=census,scope='Exact logical selective-phase model, common multiplicative error in conditional angles; ideal local basis changes and local phase corrections. Not a simulation of exchange amplitude/phase noise or a fault-tolerance theorem. Twelve pulses versus three; frame correction removes first-order common error up to global phase.')
(root/'data/toe_20261201e_robust_selective_CZ.json').write_text(json.dumps(out,indent=2)+'\n')
