"""Config-dependent physical cubic dimer gaps in the joint nilpotent parent.
The differential is nonunitarily dressed; the generated Hamiltonian is Hermitian.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm
from itertools import product
from filled_flux_complex import gauge_d, DEG, X,Z,I

def twisted_target(x,y):
    # A 3x3 periodic physical hopping torus with two compact Z3 winding fluxes.
    # Shift 5I makes all target eigenvalues positive; mirror −A keeps trace zero.
    states=list(product(range(3),repeat=2));idx={v:i for i,v in enumerate(states)}
    A=5*np.eye(9,dtype=complex)
    for v in states:
        for axis,flux in enumerate((x,y)):
            w=list(v);w[axis]=(w[axis]+1)%3;w=tuple(w)
            amp=np.exp(2j*np.pi*flux/3) if v[axis]==2 else 1
            A[idx[v],idx[w]]+=amp;A[idx[w],idx[v]]+=np.conjugate(amp)
    eig=np.linalg.eigvalsh(A)
    return eig[0]

def dimer_gap(a,t):
    M=np.array([[0,t,0],[t,0,1.],[0,1.,t*a]])
    return np.linalg.eigvalsh(M)[1]

def check(t,g,theta):
    target=np.array([twisted_target(x,y)for x,y in product(range(3),repeat=2)]).reshape(3,3)
    gaps=np.array([dimer_gap(a,t) for a in target.flatten()]).reshape(3,3)
    # First three cell indices are sites, next3 edges anchored at site j, final face at site0
    anc=[0,1,2,0,1,2,0]
    r=np.array([np.sqrt(2*gaps[anc[i],anc[j]]) for i,j in product(range(7),repeat=2)for _ in range(2)])
    R=np.diag(r); Ri=np.diag(1/r);N=len(r)
    U=expm(1j*theta*X);V=expm(1j*theta*Z);d=gauge_d(U,V,g)
    D=np.block([[d,-d@d@Ri],[R,-R@d@Ri]])
    resid=float(np.linalg.norm(D@D));assert resid<1e-8
    Q=np.block([[np.zeros((N,N)),np.zeros((N,N))],[R,np.zeros((N,N))]])
    S=np.block([[np.eye(N),d@Ri],[np.zeros((N,N)),np.eye(N)]])
    Si=np.block([[np.eye(N),-d@Ri],[np.zeros((N,N)),np.eye(N)]])
    sim=float(np.linalg.norm(S@Q@Si-D));assert sim<1e-9
    H=(D.conj().T@D+D@D.conj().T)/2
    hm=np.diag(np.r_[r*r/2,r*r/2])
    Hcomm=float(np.linalg.norm(H@hm-hm@H,2));assert Hcomm>1e-9
    p=np.array([(DEG[i]+DEG[j])%2 for i,j in product(range(7),repeat=2)for _ in range(2)])
    p=np.r_[p,1-p]
    even=np.linalg.eigvalsh(H[np.ix_(p==0,p==0)])
    odd=np.linalg.eigvalsh(H[np.ix_(p==1,p==1)])
    assert min(even)>0
    perr=float(np.max(abs(even-odd)));assert perr<1e-8
    # Exact total-energy-preserving reciprocal transfer into different conditional mass levels.
    # Start in even matter form at anchor (0,0), first color; excite with fixed t=0.03 physical duration.
    state=np.zeros(2*N,complex);state[0]=1
    W=expm(-.03j*H);psi=W@state
    E1=float(np.vdot(psi,H@psi).real)
    E0=float(np.vdot(state,H@state).real);assert abs(E1-E0)<1e-8
    initial=float(hm[0,0]);final=float(np.vdot(psi,hm@psi).real)
    prob=abs(psi)**2
    # State maximizing instantaneous conditional energy current.
    current=1j*(H@hm-hm@H)
    val,v=np.linalg.eigh(current)
    s=v[:,val>=val[-1]-max(1e-14,abs(val[-1])*1e-9)];s1=W@s
    m0=float(np.trace(s.conj().T@hm@s).real/s.shape[1]);m1=float(np.trace(s1.conj().T@hm@s1).real/s.shape[1])
    assert abs(float(val[-1])-Hcomm)<1e-8
    total0=float(np.trace(s.conj().T@H@s).real/s.shape[1]);total1=float(np.trace(s1.conj().T@H@s1).real/s.shape[1])
    assert abs(total1-total0)<1e-8
    return dict(t=t,g=g,theta=theta,conditional_target=target.tolist(),conditional_dimer_gaps=gaps.tolist(),
      minimum_positive_total=float(even[0]),maximum_positive_total=float(even[-1]),nilpotence=resid,
      similarity_residual=sim,parity_pairing_error=perr,conditional_energy_commutator=Hcomm,
      conditional_energy_initial=initial,conditional_energy_final=final,total_energy_error=abs(E1-E0),
      probability_different_conditional_gap=float(sum(prob[np.abs(np.diag(hm)-initial)>1e-10])),
      max_current_state_energy_change=m1-m0,max_current_state_initial_conditional_energy=m0,max_current_state_total_energy_error=abs(total1-total0),degree_one_transport_norm_ratio=float(np.linalg.norm(R@d@Ri,2)/np.linalg.norm(d,2)))

def main():
    rows=[check(t,g,theta)for t in (.08,.035,.015)for g in (.0002,.002)for theta in (.0,.8)]
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(cases=rows,
      scope='Supplied twisted hopping target and physically paired dimer branch, finite exact joint positive cochain parent; no full many-body reciprocal fermion gauge field or continuum prediction.'),indent=2)+'\n')
    print(len(rows),'cases; sample',rows[-1])
if __name__=='__main__':main()
