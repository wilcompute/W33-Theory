"""Full 3-mode CAR with a finite spin link, particle/hole paired detuning."""
import numpy as np
from pathlib import Path
import json,math

def hop(s,i,j):
    if not(s>>j&1) or s>>i&1:return None
    sign=(-1)**((s&((1<<j)-1)).bit_count());s^=1<<j
    sign*=(-1)**((s&((1<<i)-1)).bit_count())
    return s|(1<<i),sign

def build(S,E,n,t,delta=1.):
    # modes 0=low,1=empty +Δ,2=occupied −Δ
    # E−Eref=n_low−n_ref. Both branches share the SAME physical link.
    states=[s for s in range(8)if s.bit_count()==n+1 and abs(E+(s&1)-n)<=S]
    ref=4|n;idx={s:j for j,s in enumerate(states)}
    H=np.zeros((len(states),len(states)))
    for j,s in enumerate(states):
        H[j,j]=delta*((s>>1&1)+1-(s>>2&1))
        m=E+(s&1)-n
        for k in (1,2):
            for a,b in ((0,k),(k,0)):
                h=hop(s,a,b)
                if h is None:continue
                dst,sign=h
                if dst not in idx:continue
                mp=E+(dst&1)-n
                amp=math.sqrt(max(0,1-(((m+mp)/2)/(S+.5))**2))
                H[idx[dst],j]-=t*sign*amp
    assert np.max(abs(H-H.T))<1e-14
    return H,idx[ref]

def main():
    rows=[];max_sym=0.;max_quad=0.
    for S in (.5,1,2,4,16,64):
        vals=[-S+j for j in range(int(2*S)+1)]
        for E in vals:
            for n in (0,1):
                for t in (.01,.04,.1,.2):
                    H,i=build(S,E,n,t)
                    partner,_=build(S,-E,1-n,t)
                    ev=np.linalg.eigvalsh(H);ep=np.linalg.eigvalsh(partner)
                    err=float(max(abs(ev-ep)));max_sym=max(max_sym,err);assert err<1e-12
                    m=E+(1-2*n)*.5
                    e2=-(1-(m/(S+.5))**2)
                    # first-hop norm and energy shell verify coefficient exactly
                    u=H[:,i]/t;assert abs(u@u+e2)<1e-12
                    qerr=abs(ev[0]/t**2-e2);max_quad=max(max_quad,qerr)
                    if t<=.04:assert qerr<.005
                    if E in (-S,0,S):
                        rows.append(dict(spin=S,E=E,occupation=n,t_over_delta=t,full_dim=len(ev),exact_ground_over_delta=float(ev[0]),second_order_coefficient=e2,quadratic_error=qerr,particle_hole_spectrum_error=err))
    # Exact leading mixed E*n term vanishes relative to cone on broad weak-rotor E window.
    scales=[]
    for epsilon in (.03,.01,.003,.001):
        for N in (5,7,9):
            S=max(.5,.00586/(4*N)*epsilon**(3-N))
            ell=math.sqrt(epsilon*(S+.5))
            # compare linear term t² E/S² to photon scale t³/S
            scales.append(dict(path_length=N,t_over_J=epsilon,spin_scaling=S,electric_window_scale=ell,linear_coupling_over_photon_scale=1/ell))
    out=dict(scope='One-link exact quantum CAR; higher-order multi-link mixed terms and dynamical common cone unresolved.',max_particle_hole_spectral_residual=max_sym,max_perturbative_error=max_quad,controls=rows,scaling=scales)
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS paired Gauss-link particle-hole proof',max_sym,'quadratic norm tests exact')
if __name__=='__main__':main()
