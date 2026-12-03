"""Certify FCC three-wave kinematics and test a conserved vertex deformation."""
import json
from math import pi, sqrt

from mpmath import iv
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import brentq

from toe_20261201_fcc_continuum_vertex_pullback import (
    cutoff, filter_momentum, patched_vertex,
)
from toe_20261201_fcc_cutoff_channel_completion import lattice_energy, on_shell_escape
from toe_20261201_fcc_hard_scalar_exchange import ETA_INV, GRAVITY, hard_exchange, vertex
from toe_20261201_fcc_smooth_exact_cone import B, EDGE_ARRAY, U, bare_scalar_vertex


def monotonicity_certificate():
    # Endpoint strips use the analytic flat-logistic estimate in the note.
    # Use interval endpoints formed only from rational interval operations.
    minimum = float("inf")
    one = iv.mpf(1)
    width = iv.mpf(7)/5
    count = 2000
    for index in range(20,1980):
        t = iv.mpf([index,index+1])/count
        x = 1+width*t
        gate = 1/(1+iv.exp(1/(1-t)-1/t))
        slope = -gate*(1-gate)*(1/(1-t)**2+1/t**2)/width
        base = 4*iv.sin(x/2)**2
        derivative = 2*x*gate+2*iv.sin(x)*(one-gate)+slope*(x*x-base)
        minimum = min(minimum,float(derivative.a))
    assert minimum>.8
    return {"interval_count":1960, "interior_derivative_lower_bound":minimum,
            "transition_endpoint_strip_width_in_normalized_coordinate":.01}


def wrap(p):
    return (p+pi)%(2*pi)-pi


def on_shell(p):
    return np.r_[lattice_energy(p), p]


def bare_source(p, q):
    total = p+q
    return -np.exp(1j*EDGE_ARRAY@total)*(bare_scalar_vertex(p,total)[0]+
                                         bare_scalar_vertex(q,total)[0])/8


def support(p, inner, outer):
    return cutoff(p[0],.28,.45)*np.prod([cutoff(x,inner,outer) for x in B@p[1:]])


def deformed_vertex(p, q):
    p,q = wrap(p),wrap(q)
    total = wrap(p+q)
    original = patched_vertex(p,q)
    weight = (1-support(total,.8,.84))*np.prod([support(k,1.,1.06) for k in (p,q,total)])
    if weight == 0:
        return original
    weight *= cutoff(np.linalg.norm(np.cross(p[1:],q[1:])),.001,.03)
    _,gauge = GRAVITY(total,3)
    removed = original-gauge@np.linalg.lstsq(gauge,original,rcond=None)[0]
    return original-weight*removed


def pole_screen(total):
    kernel,gauge = GRAVITY(total,3)
    basis = null_space(gauge.conj().T)
    values,vectors = np.linalg.eigh(basis.conj().T@kernel@basis)
    order = np.argsort(np.abs(values))
    assert np.max(np.abs(values[order[:2]]))<1e-10 and abs(values[order[2]])>1e-6
    screen = basis@vectors[:,order[:2]]
    dt = np.array([1e-6,0.,0.,0.])
    derivative = (GRAVITY(total+dt,3)[0]-GRAVITY(total-dt,3)[0])/(2*dt[0])
    slope = screen.conj().T@derivative@screen
    assert min(np.linalg.eigvalsh(slope))>0
    return screen, slope, gauge


def pole_observation(p, q):
    screen,slope,gauge = pole_screen(p+q)
    rows = {}
    for name, source in [("bare_length",bare_source(p,q)), ("ward_lift",vertex(p,q)),
                         ("patched",patched_vertex(p,q)), ("deformed",deformed_vertex(p,q))]:
        embedded = screen.conj().T@source
        residue = np.vdot(embedded,np.linalg.solve(slope,embedded)).real
        rows[name] = {"source_ward_norm":float(np.linalg.norm(gauge.conj().T@source)),
                      "orthogonal_slice_pole_weight":float(residue)}
    assert rows["bare_length"]["source_ward_norm"]>1e-6
    assert max(rows[name]["source_ward_norm"] for name in ("ward_lift","patched","deformed"))<1e-10
    assert rows["deformed"]["orthogonal_slice_pole_weight"]<1e-22
    return rows


def cubic_controls():
    direction = np.array([1.,.37,-.29])
    direction /= np.max(np.abs(B@direction))
    rows = []
    for length in [.75,.9,.98]:
        p,q = [on_shell(fraction*length*direction) for fraction in (.42,.58)]
        assert filter_momentum(p)==filter_momentum(q)==1
        assert abs(p[0]+q[0]-lattice_energy(p[1:]+q[1:]))<1e-15
        results = pole_observation(p,q)
        weight = filter_momentum(p+q)
        assert results["ward_lift"]["orthogonal_slice_pole_weight"]>1e-10
        np.testing.assert_allclose(results["patched"]["orthogonal_slice_pole_weight"],
                                   (1-weight)**2*results["ward_lift"]["orthogonal_slice_pole_weight"],
                                   rtol=1e-9,atol=1e-24)
        rows.append({"max_bond_angle":length, "filter_weight":weight, "sources":results})
    p = np.array([.052,.38,.11,-.08])
    q = np.array([.041,.34,.11,-.075])
    _,gauge = GRAVITY(p+q,3)
    difference = deformed_vertex(p,q)-patched_vertex(p,q)
    assert np.linalg.norm(difference)>1e-6
    assert np.linalg.norm(gauge.conj().T@difference)<1e-11
    np.testing.assert_allclose(deformed_vertex(-p,-q),deformed_vertex(p,q).conj(),atol=1e-12)
    return {"on_shell_cases":rows,"off_shell_deformation_norm":float(np.linalg.norm(difference)),
            "off_shell_divergence_change":float(np.linalg.norm(gauge.conj().T@difference))}


def elastic_exchange():
    # Perturb the axial escape so all three channel characters admit the
    # ordinary divided-difference evaluation of the supplied Ward vertex.
    incoming = [on_shell(np.array(p)) for p in ((.75,.08,-.08),(.752,-.076,.086))]
    total = sum(incoming)

    def outgoing(x):
        p = np.array([x,.013,.005])
        return on_shell(p),on_shell(total[1:]-p)

    root = brentq(lambda x: sum(k[0] for k in outgoing(x))-total[0],1.50,1.90)
    high,low = outgoing(root)
    assert [filter_momentum(p) for p in (*incoming,high,low)]==[1.,1.,0.,1.]
    momenta = [*incoming,-high,-low]
    conservation = np.linalg.norm(sum(momenta))
    assert conservation<1e-12
    scores = {}
    for name,source in (("patched",patched_vertex),("deformed",deformed_vertex)):
        amplitude,ward = hard_exchange(momenta,source=source)
        pivot,pivot_ward = hard_exchange(momenta,gauge_name="edge_pivot",source=source)
        assert abs(amplitude-pivot)<1e-7 and abs(amplitude)>1e-4
        scores[name] = {"exchange_real_imag":[float(amplitude.real),float(amplitude.imag)],
                        "gauge_slice_difference":float(abs(amplitude-pivot)),
                        "max_ward_residual":max(ward,pivot_ward)}
    return {"all_incoming_covectors":[p.tolist() for p in momenta],
            "four_momentum_residual":float(conservation),"models":scores}


def two_scalar_cut():
    # Restrict the longitudinal fraction away from scalar zero modes.
    k = .98*np.array([1.,.37,-.29])/1.29
    edge = on_shell(k)
    screen,slope,_ = pole_screen(edge)
    metric_frame = np.linalg.cholesky(ETA_INV[1:,1:]).T
    axis = metric_frame@k
    length = np.linalg.norm(axis)
    tangent = np.linalg.solve(metric_frame,null_space(axis[None,:]))
    points,weights = np.polynomial.legendre.leggauss(8)
    prefactor = .15*length/(np.linalg.det(metric_frame)*(2*pi)**2)
    rows = []
    for detuning in [0.,1e-7,1e-6]:
        k4 = edge+np.array([detuning,0.,0.,0.])
        _,gauge = GRAVITY(k4,3)
        screen_at_phase = screen-gauge@np.linalg.lstsq(gauge,screen,rcond=None)[0]
        patched, deformed = 0., 0.
        for t,w in zip(.5+.15*points,weights):
            a,b = t*length,(1-t)*length
            radius_sq = brentq(lambda r:sqrt(U)*(sqrt(a*a+r)+sqrt(b*b+r))-k4[0],
                               0,1e-3,xtol=1e-16) if detuning else 0.
            ell,rr = sqrt(a*a+radius_sq),sqrt(b*b+radius_sq)
            jacobian = 1/(sqrt(U)*(1/ell+1/rr))
            angular_nodes = 8 if detuning else 1
            for phi in np.arange(angular_nodes)*(2*pi/angular_nodes):
                linear = t*k+sqrt(radius_sq)*(tangent@np.array([np.cos(phi),np.sin(phi)]))
                p,q = on_shell(linear),on_shell(k-linear)
                assert np.linalg.norm(p+q-k4)<1e-12 and filter_momentum(p)==filter_momentum(q)==1
                mass = prefactor*w*jacobian/angular_nodes
                bare = screen_at_phase.conj().T@patched_vertex(p,q)
                changed = screen_at_phase.conj().T@deformed_vertex(p,q)
                patched += mass*np.vdot(bare,np.linalg.solve(slope,bare)).real
                deformed += mass*np.vdot(changed,np.linalg.solve(slope,changed)).real
        assert patched>1e-10 and deformed<1e-22
        rows.append({"phase_detuning":detuning,"patched":patched,"deformed":deformed})
    assert abs(rows[-1]["patched"]/rows[0]["patched"]-1)<.01
    return {"longitudinal_fraction_interval":[.35,.65],
            "pole_weighted_two_scalar_density_right_limit_and_controls":rows}


if __name__=="__main__":
    print(json.dumps({"status":"PASS", "bond_monotonicity":monotonicity_certificate(),
                      "cubic":cubic_controls(), "axial_escape":on_shell_escape(),
                      "elastic_exchange":elastic_exchange(), "two_scalar_cut":two_scalar_cut()},indent=2))
