"""Uniformly controlled local Hamiltonian branch spectrometer.
Replay python phase_branch_records.py. Requires numpy/scipy.
"""
import json, math
import numpy as np
from scipy.linalg import expm
from itertools import product
rng=np.random.default_rng(20261229)
out={}
# Prior energy-alias counterexample on a local spin ring.
# H=Q+t sum (sigma^+_i-sigma^+_j)(sigma^-_i-sigma^-_j).
n=3; dim=2**n; t=.19
sm=np.array([[0,1],[0,0]],complex)
I=np.eye(2)
def op(a,i):
    y=np.array([[1.]])
    for j in range(n):y=np.kron(y,a if i==j else I)
    return y
a=[op(sm,i) for i in range(n)]
q=[x.conj().T@x for x in a];Q=sum(q)
edges=[t*(a[i]-a[(i+1)%n]).conj().T@(a[i]-a[(i+1)%n]) for i in range(n)]
terms=[q[i]+edges[i] for i in range(n)]
H=sum(terms)
u=expm(-1j*H)
assert np.linalg.norm(H@Q-Q@H)<1e-13
alias=[]
for k in range(0,28):
    Hk=H+2*np.pi*k*Q
    alias.append(float(np.max(np.abs(expm(-1j*Hk)-u))))
assert max(alias)<1e-12
out['integer_tick_max_residual']=max(alias)
# Clock digits (r=2) at each site. Diagonal clock generator; each term uses only its local label.
# Enumerate all 3^(nr) blocks instead of materializing the sparse entire H.
r=2; D=3**r
num_blocks=0; uniform_checks=0; max_block=0.; nonuniform_max=0.
E,V=np.linalg.eigh(H); psi=V[:,1];energy=E[1]
# coordinate first digit is most significant (alpha=sum d_j/3^(j+1))
physical_out={}
for digits in product(range(3),repeat=n*r):
    ds=np.array(digits).reshape(n,r)
    alphas=ds@(3.**-np.arange(1,r+1))
    block=sum((1+alphas[i])*terms[i] for i in range(n))
    num_blocks+=1
    if np.all(ds==ds[0]):
        uniform_checks+=1
        err=np.max(np.abs(block-(1+alphas[0])*H))
        max_block=max(max_block,float(err))
        physical_out[tuple(ds[0])]=expm(-1j*block)@psi
    else:
        nonuniform_max=max(nonuniform_max,float(np.max(np.abs(block-(1+alphas.mean())*H))))
assert uniform_checks==D and max_block<1e-14
# Direct GHZ branch evolution at each of D labels, not just generator equality.
clock_resid=0.
for ds,v in physical_out.items():
    alpha=np.dot(ds,3.**-np.arange(1,r+1))
    clock_resid=max(clock_resid,float(np.max(np.abs(v-psi*np.exp(-1j*energy*(1+alpha))))))
assert clock_resid<1e-12
out['native_local_clock_blocks']={'all':num_blocks,'uniform_GHZ':uniform_checks,'generator_residual':max_block,'evolution_residual':clock_resid,'nonuniform_counterexample':nonuniform_max}
# Exact branch code after calibration of base eigenphase. Eigenstate Q=1, energy E+2pi*k.
# Branch time amplitudes: 1/D^0.5 exp(-2pi i k m/D).
rows=[]
for r in range(1,7):
    D=3**r;m=np.arange(D)
    k=np.arange(D)
    C=np.exp(-2j*np.pi*np.outer(k,m)/D)/np.sqrt(D)
    err=float(np.max(np.abs(C@C.conj().T-np.eye(D))))
    assert err<1e-11
    # base phase calibration error eps produces Dirichlet success, independently of k
    calibration={}
    for eps in [0,.01,.1,.3,1.,np.pi]:
        v=C[D//3]*np.exp(-1j*eps*m/D)
        p=np.abs(C.conj()@v)**2
        expected=1. if eps==0 else (np.sin(eps/2)/(D*np.sin(eps/(2*D))))**2
        assert abs(p[D//3]-expected)<1e-12
        calibration[str(float(eps))]=float(p[D//3])
    # Dephase one site of each GHZ digit, losing all branch signal: identical uniform classical distribution.
    # All reduced density matrices after loss are diag 1/D (on retained logical copy basis).
    # For D<=81 materialize actual reduced matrices and compare.
    erase_resid=0.
    if D<=81:
        for state in C:
            rho=np.diag(np.abs(state)**2)
            erase_resid=max(erase_resid,float(np.max(np.abs(rho-np.eye(D)/D))))
    rows.append({'clock_qutrit_digits':r,'branches':D,'orthogonality_residual':err,'base_phase_error_success':calibration,'one_site_erase_residual':erase_resid if D<=81 else None})
out['clock_branch_census']=rows
# A second clock with irrational known rate. For golden conjugate a, the algebraic norm
# |k a-m||k a'-m|>=1 implies |k a-m|>=1/(sqrt(5)k+1/2).
alpha=(np.sqrt(5)-1)/2
dioph=[]
for K in [3,9,27,81,243,729,2187,6561]:
    k=np.arange(1,K+1);d=np.abs(k*alpha-np.rint(k*alpha))
    i=np.argmin(d)
    lower=1/(np.sqrt(5)*K+.5)
    assert min(d)>=lower-1e-12
    # Optimal one extra rate for K differences: the K+1 points on the unit circle
    # have minimum gap <=1/(K+1); rate 1/(K+1) attains it.
    opt=1/(K+1)
    rr=k*opt
    assert abs(min(np.abs(rr-np.rint(rr)))-opt)<1e-12
    dioph.append({'K':K,'golden_min_cycle_separation':float(d[i]),'worst_difference':int(k[i]),'algebraic_lower':float(lower),'finite_optimal_separation':opt})
out['two_calibrated_clocks']=dioph
print(json.dumps(out,indent=2))
