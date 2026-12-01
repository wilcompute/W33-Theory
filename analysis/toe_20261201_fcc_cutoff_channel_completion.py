"""Quartic channel completion and the propagating-mode limit of the FCC cutoff."""
import json

import numpy as np
from scipy.linalg import null_space
from scipy.optimize import brentq

from toe_20261130_fcc_conserved_exchange import BASIS, PAIRS, matter_source, simplex_sources
from toe_20261201_fcc_continuum_vertex_pullback import filter_momentum
from toe_20261201_fcc_einstein_cubic import (
    cubic, fierz_bilinear, lie_metric, linear_gauge, quartic, triple_filter,
)
from toe_20261201_fcc_hard_scalar_exchange import ETA, ETA_INV, GRAVITY
from toe_20261201_fcc_smooth_exact_cone import U, spatial_jet


TENSORS = np.array([np.asarray(h,dtype=float) for h in BASIS])


def coordinates(h):
    return np.array([h[i,j] for i,j in PAIRS])


def eliminated_terms(k,p,q,r,xi,a,b,c):
    t = k+p
    hessian = np.array([[fierz_bilinear(t,x,y) for y in TENSORS] for x in TENSORS])
    gauge = np.column_stack([coordinates(linear_gauge(t,x)) for x in np.eye(4)])
    # A real basis also computes the bilinear action at the opposite character.
    complement = null_space(gauge.imag.T)
    assert complement.shape==(10,6)
    reduced = complement.T@hessian@complement
    assert min(np.linalg.svd(reduced,compute_uv=False))>1e-6
    source = np.array([cubic((t,q,r),(x,b,c)) for x in TENSORS])
    high = np.einsum("a,aij->ij",-complement@np.linalg.solve(reduced,complement.T@source),TENSORS)
    contact = cubic((k,p,-t),(linear_gauge(k,xi),a,high))
    shift = coordinates(lie_metric(k,xi,p,a))
    gauge_part = shift-complement@(complement.T@shift)
    xi_high = np.linalg.lstsq(gauge,gauge_part,rcond=None)[0]
    assert np.linalg.norm(gauge@xi_high-gauge_part)<1e-10
    gauge_completion = (fierz_bilinear(p,a,lie_metric(k,xi,-t,high)) -
                        fierz_bilinear(q,b,lie_metric(t,xi_high,r,c)) -
                        fierz_bilinear(r,c,lie_metric(t,xi_high,q,b)))
    return contact,gauge_completion


def quartic_case(kinematics,expected_weights):
    k,*hard = np.array(kinematics,dtype=float)
    assert np.linalg.norm(k+sum(hard))<1e-15
    assert all(filter_momentum(p)==1 for p in [k,*hard])
    rng = np.random.default_rng(638)
    fields = [h+h.T for h in rng.normal(size=(3,4,4))*.08]
    xi = rng.normal(size=4)
    remaining = quartic([k,*hard],[linear_gauge(k,xi),*fields])
    uncut = remaining
    induced,transformation = 0j,0j
    rows = []
    for i in range(3):
        j,l = (j for j in range(3) if j!=i)
        p,q,r = hard[i],hard[j],hard[l]
        a,b,c = fields[i],fields[j],fields[l]
        t = k+p
        variation = cubic((t,q,r),(lie_metric(k,xi,p,a),b,c))
        weight = triple_filter(k,p,-t)*triple_filter(t,q,r)
        np.testing.assert_allclose(weight,expected_weights[i],atol=2e-13)
        uncut += variation
        remaining += weight*variation
        detuning = t@ETA_INV@t
        if weight < 1:
            contact,change = eliminated_terms(k,p,q,r,xi,a,b,c)
            assert abs(contact+change-variation)<1e-8
            induced += (1-weight)*contact
            transformation += (1-weight)*change
        rows.append({"intermediate_covector":t.tolist(),"retained_weight":float(weight),
                     "continuum_shell_detuning":float(detuning)})
    assert abs(uncut)<1e-8 and abs(remaining)>1e-4
    assert abs(remaining+induced+transformation)<1e-8
    return {"channels":rows,"naive":float(abs(remaining)),
            "after_contact":float(abs(remaining+induced)),
            "after_contact_and_transformation":float(abs(remaining+induced+transformation))}


def lattice_energy(momentum):
    return 2*np.arcsin(np.sqrt(U*spatial_jet(np.asarray(momentum))[0])/2)


def on_shell_escape():
    a,b = np.array([.75,.08,-.08]),np.array([.75,-.08,.08])
    d = np.array([1.,0,0])
    ordinary_a = np.r_[np.sqrt(U*(a@ETA_INV[1:,1:]@a)),a]
    ordinary_b = np.r_[np.sqrt(U*(b@ETA_INV[1:,1:]@b)),b]
    assert filter_momentum(ordinary_a)==filter_momentum(ordinary_b)==1
    s = sum(lattice_energy(v) for v in [a,b])
    assert s>0
    high = brentq(lambda r:lattice_energy(r*d)+lattice_energy((1.5-r)*d)-s,1.50,1.9,xtol=1e-14)
    low = 1.5-high
    assert filter_momentum(np.r_[lattice_energy(high*d),high*d])==0
    assert filter_momentum(np.r_[lattice_energy(low*d),low*d])==1
    x = .75+np.sqrt(a@ETA_INV[1:,1:]@a)/np.sqrt(3/4)
    out = np.r_[np.sqrt(U*3/4)*x,x*d]
    total,transfer = ordinary_a+ordinary_b,ordinary_a-out
    s0,t0 = -(total@ETA_INV@total),-(transfer@ETA_INV@transfer)
    u0 = -s0-t0
    assert s0>0 and t0<0 and u0<0
    return {"incoming_spatial":[a.tolist(),b.tolist()],"outgoing_lattice_spatial_x":[high,low],
            "lattice_energy_defect":float(lattice_energy(high*d)+lattice_energy(low*d)-s),
            "continuum_high_recoil_x":float(x),
            "continuum_scalar_gravitational_exchange_factor":float(s0*u0/t0+s0*t0/u0+t0*u0/s0)}


def discarded_tensor_pole():
    p = np.array([1.3,0.,0.])
    theta = lattice_energy(p)
    assert filter_momentum(np.r_[theta,p])==0
    frame = np.linalg.cholesky(abs(ETA)).T
    inv = np.linalg.inv(frame)
    a,b = null_space((inv.T@np.r_[theta,p])[None,1:]).T
    simplices = list(simplex_sources())
    detunings = []
    for h in [-2e-4,2e-4,-1e-4,1e-4,-5e-5,5e-5]:
        k = np.r_[theta+h,p]
        kernel,gauge = GRAVITY(k,3)
        subspace = null_space(gauge.conj().T)
        reduced = subspace.conj().T@kernel@subspace
        sources = []
        for s in [np.outer(a,a)-np.outer(b,b),np.outer(a,b)+np.outer(b,a)]:
            tensor = np.zeros((4,4))
            tensor[1:,1:] = s
            sources.append(matter_source(k,inv@tensor@inv.T,simplices))
        src = np.column_stack(sources)
        assert np.linalg.norm(gauge.conj().T@src)<1e-10
        embedded = subspace.conj().T@src
        response = embedded.conj().T@np.linalg.solve(reduced,embedded)
        weights = np.linalg.eigvalsh(h*response)
        assert min(weights)>0
        detunings.append({"time_phase_displacement":h,"rescaled_residue_weights":weights.tolist()})
    np.testing.assert_allclose(detunings[-1]["rescaled_residue_weights"],
                               detunings[-2]["rescaled_residue_weights"],rtol=.005)
    # An impulse in the high tensor oscillator gives a persisting delayed response.
    n = np.arange(1,2001)
    response = np.sin(n*theta)/np.sin(theta)
    tail_rms = np.sqrt(np.mean(response[-1000:]**2))
    assert tail_rms>1
    return {"high_covector":[theta,*p],"filter_weight":0,"near_pole_response":detunings,
            "retarded_oscillator_tail_rms_steps_1001_through_2000":float(tail_rms)}


if __name__ == "__main__":
    cases = [quartic_case([[.27,.65,.05,-.02],[.26,-.52,.10,.02],
                           [-.26,.64,.09,-.04],[-.27,-.77,-.24,.04]],(0,0,1)),
             quartic_case([[.04,.45,0,0],[.03,.45,0,0],[-.08,-.40,0,0],[.01,-.50,0,0]],(1/64,1,1))]
    print(json.dumps({"status":"PASS","quartic_completions":cases,"on_shell_cutoff_escape":on_shell_escape(),
                      "discarded_physical_tensor_pole":discarded_tensor_pole()},indent=2))
