#!/usr/bin/env python3
"""Event-ready optical four-slot certificate; NumPy, no external files."""
from pathlib import Path
from fractions import Fraction
import json, math
import numpy as np

d=3
omega=np.exp(2j*np.pi/d)
I=np.eye(d)
phi=I.reshape(-1)/np.sqrt(d)
P=np.outer(phi,phi.conj())
# Z and three quadratic chirp Fourier bases; paired measurement uses conjugate.
bases=[I.astype(complex)]+[np.array([[omega**((r*x*x+a*x)%d)/np.sqrt(d) for a in range(d)] for x in range(d)]) for r in range(d)]
C=[]
for U in bases:
    C.append(sum(np.outer(v,v.conj()) for v in [np.kron(U[:,a],U[:,a].conj()) for a in range(d)]))
mub_res=max(np.max(np.abs(abs(A.conj().T@B)**2-1/d)) for i,A in enumerate(bases) for B in bases[i+1:])
witness_res=np.max(abs(sum(C)-np.eye(d*d)-d*P))
assert mub_res<1e-12 and witness_res<1e-12

# All pass probability is J, not independent marginal multiplication.
# Random basis score 1 on match+flag, -1/3 on mismatch+flag, otherwise 0.
rng=np.random.default_rng(7314)
random_res=0.
for j in range(100):
    M=rng.normal(size=(d*d,d*d))+1j*rng.normal(size=(d*d,d*d))
    rho=M@M.conj().T;rho/=np.trace(rho)
    j0=np.trace(P@rho).real
    s=np.mean([(4*np.trace(T@rho).real-1)/3 for T in C])
    random_res=max(random_res,abs(s-j0))
assert random_res<1e-12

# Explicit input/output rail storage permutation. 3 signal modes, 3 flag modes,
# three memory signal rails + three memory flag rails + dump/vac output ports.
# We model the stored part as the physical one-photon each sector.
# Basis identification of one-photon-per-rail subspace with two-qutrit tensor.
pairs=[(i,j) for i in range(3) for j in range(3,6)]
def two_boson(u,v):
    return (np.kron(u,v)+np.kron(v,u))/np.sqrt(2)
V=np.array([two_boson(np.eye(6)[:,i],np.eye(6)[:,j]) for i,j in pairs]).T
rail_res=np.max(abs(V.conj().T@V-np.eye(9)))
# Delay/switch each memory set to corresponding disjoint output rail: unitary permutation.
S=np.eye(12)
for i in range(6): S[[i,i+6]]=S[[i+6,i]]
assert np.array_equal(S@S,np.eye(12))
# Passive input encoder obstruction: common dump mode must lie in intersection
# of all support planes; if alpha-dependent, intersection over i equals v_alpha.
u=np.eye(6)[:,:3];v=np.eye(6)[:,3:]
planes=[[np.outer(u[:,i],u[:,i])+np.outer(v[:,a],v[:,a]) for i in range(3)] for a in range(3)]
ranks=[int(np.linalg.matrix_rank(sum(np.eye(6)-p for p in plane))) for plane in planes]
all_rank=int(np.linalg.matrix_rank(sum(np.eye(6)-p for row in planes for p in row)))
assert ranks==[5]*3 and all_rank==6

def bound(dmem,f,D=3,C=3):
    s,r=divmod(dmem,D)
    return (Fraction(min(C,f*s))+Fraction(r,D)*min(f,max(0,C-f*s)))/C

baselines=[dict(d=dmem,f=f,b=float(bound(dmem,f)),exact=str(bound(dmem,f))) for dmem,f in [(3,1),(4,1),(3,2),(4,2),(3,3),(2,3),(5,2),(9,1)]]
# Illustrative component budgets, not hardware estimates. No retry or renormalization.
configs=[]
for key,memory_loop,each_switch,det,visibility,flag_ok in [
        ("target components",.98,.98,.95,.98,.99),
        ("moderate components",.95,.95,.90,.95,.98),
        ("high efficiency target",.995,.995,.98,.995,.995)]:
    # quantum held 2 intervals, flag held 2 intervals (slot2 -> 4);
    # both make two switch operations; reference delay separately conservatively 2 intervals
    sq=(memory_loop**2)*each_switch**2
    sa=(memory_loop**2)*each_switch**2
    sr=memory_loop**2
    survival=sq*sa*sr
    # isotropic depolarizing model: F=v+(1-v)/9, independent symmetric flag errors
    F=visibility+(1-visibility)/9
    joint=survival*F*flag_ok
    eta=det**3
    raw=eta*joint
    thresholds=[]
    for label,b in [('bare qutrit',1/3),('qutrit plus bit',2/3),('d5+bit',8/9)]:
        # Score range 4/3 for raw, and scaled by 1/eta for calibrated analyzer.
        # Raw test also has universal upper B (trusted uniform loss reduces score).
        n_raw=math.ceil((4/3)**2*math.log(1e6)/(2*(raw-b)**2)) if raw>b else None
        # Detector inverse correction preserves device/line loss; no fair-sampling.
        n_corr=math.ceil((4/(3*eta))**2*math.log(1e6)/(2*(joint-b)**2)) if joint>b else None
        thresholds.append(dict(model=label,bound=b,N_raw_at_mean_1e_minus_6=n_raw,N_detector_corrected_at_mean_1e_minus_6=n_corr))
    configs.append(dict(name=key,loop_transmission=memory_loop,switch_transmission=each_switch,
                        per_detector_efficiency=det,reference_survival=sr,quantum_memory_survival=sq,flag_memory_survival=sa,
                        Bell_fidelity=F,flag_correctness=flag_ok,pre_analyzer_joint=joint,
                        analyzer_efficiency=eta,raw_joint=raw,thresholds=thresholds))
# Mode-resolved delay channel: unnormalized Bell fidelity and phase drift.
mode_controls=[]
for tau, sigma in [(np.array([.97,.95,.93]),.04),(np.array([.99,.7,.8]),.15)]:
    phases=np.array([0,.11,-.23])
    K=np.diag(np.sqrt(tau)*np.exp(1j*phases))
    ket=np.kron(np.eye(3),K)@phi
    exact=np.trace(P@np.outer(ket,ket.conj())).real
    closed=abs(np.sum(np.sqrt(tau)*np.exp(1j*phases)))**2/9
    assert abs(exact-closed)<1e-12
    drift=(np.sum(tau)+2*np.exp(-sigma**2)*sum(np.sqrt(tau[i]*tau[j]) for i in range(3) for j in range(i)))/9
    noise=rng.normal(0,sigma,(20000,3))
    monte=np.mean(abs(np.exp(1j*noise)@np.sqrt(tau))**2/9)
    assert abs(monte-drift)<.003
    mode_controls.append(dict(mode_survival=tau.tolist(),static_phases=phases.tolist(),fidelity_exact=exact,
                              fidelity_closed=closed,phase_standard_deviation=sigma,drift_expected=drift,drift_monte_carlo=monte))
# calibrated setting-dependent trusted detector inverse:
eta=np.array([.65,.74,.88,.91]); calib_res=0
for i in range(100):
    M=rng.normal(size=(9,9))+1j*rng.normal(size=(9,9));rho=M@M.conj().T;rho/=np.trace(rho)
    s=np.mean([(4*np.trace(T@rho).real*e-e)/(3*e) for e,T in zip(eta,C)])
    calib_res=max(calib_res,abs(s-np.trace(P@rho).real))
assert calib_res<1e-12
# Counterexample: basis/port-selective clicks can fake near-unity postselected score
# on product |0,0>; only keep computational setting, all others suppressed.
rho00=np.diag(np.eye(9)[0]);match=[np.trace(T@rho00).real for T in C]
assert abs(match[0]-1)<1e-12 and max(abs(x-1/3) for x in match[1:])<1e-12
# One basis alone retained yields 1 postselected; all-attempt raw score only 1/4.
result=dict(MUB=dict(max_overlap_residual=float(mub_res),identity_residual=float(witness_res),
                    random_state_checks=100,random_state_residual=float(random_res),
                    setting_dependent_calibration_residual=float(calib_res)),
        rails=dict(two_photons_six_memory_modes_dimension=9,single_photon_nine_modes_dimension=9,
                   symmetric_fock_isometry_residual=float(rail_res),fixed_dump_common_plane_rank=all_rank,
                   alpha_dependent_dump_constraint_ranks=ranks),
        bounds=baselines, budgets=configs, mode_resolved_controls=mode_controls,
        cheating_control=dict(product_state_Bell_fidelity=1/3,match_probabilities=match,
                              postselected_on_Z=1,all_attempt_score=.25),
        scope="Trusted source, trusted local qutrit analyzers and causal access; untrusted memory. Detector efficiencies illustrative. No comparison to standard QED ontology, no hardware execution.")
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print('optical witness certificate PASS; rail mode isometry; 100 MUB and calibration controls')
for row in configs:
    print(row['name'], round(row['raw_joint'],6),round(row['pre_analyzer_joint'],6))
