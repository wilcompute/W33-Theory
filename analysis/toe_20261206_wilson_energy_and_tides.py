"""Gauge-invariant Wilson energy currents and metric-response ambiguity."""
import json

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import null_space
import sympy as sp

from toe_20261130_fcc_shared_graviton_cone import (
    TIME_SQUARED, edge_map_exact, matter_source, metric, numerics,
    simplex_sources, transfer_symbol,
)
from toe_20261206_wilson_gauge_moving_cuts import plaquette


def sum_matrices(terms, indices):
    return sum(terms[name].matrix for name in indices)


def commutator(a,b):
    return a@b-b@a


def energy_currents(terms,initial,charge):
    h = sum_matrices(terms,terms)
    electric = sum_matrices(terms,[f"electric{i}" for i in range(4)])
    densities = []
    for i in range(4):
        incident = [f"{name}{edge}" for name in ["electric","hop"] for edge in [i,(i-1)%4]]
        densities.append(terms[f"onsite{i}"].matrix+sum_matrices(terms,incident)/2
                         +terms["plaquette"].matrix/4)
    np.testing.assert_allclose(sum(densities),h,atol=2e-15)
    flow = np.asarray([[1j*commutator(a,b) for b in densities] for a in densities])
    for i,hx in enumerate(densities):
        np.testing.assert_allclose(sum(flow[:,i]),1j*commutator(h,hx),atol=2e-15)
    assert np.max(abs(flow+flow.swapaxes(0,1)))<1e-14
    region = densities[0]+densities[1]
    current = flow[2:,:2].sum(axis=(0,1))
    np.testing.assert_allclose(current,1j*commutator(h,region),atol=2e-15)
    assert np.max(abs(commutator(electric,np.diag(charge))))==0
    energy_only_current = float(np.linalg.norm(commutator(electric,region)))
    assert energy_only_current>.1

    eigenvalues,basis = np.linalg.eigh(h)
    amplitudes = basis.conj().T@initial

    def state(t):
        return basis@(amplitudes*np.exp(-1j*t*eigenvalues))

    duration = 1.02
    nodes,weights = leggauss(20)
    integrated = 0.
    for node,weight in zip(nodes,weights):
        v = state(duration*(1+node)/2)
        integrated += weight*np.vdot(v,current@v).real*duration/2
    final = state(duration)
    observed = float((np.vdot(final,region@final)-np.vdot(initial,region@initial)).real)
    np.testing.assert_allclose(integrated,observed,atol=1e-12)

    # A local lattice divergence changes the resolved energy density but
    # leaves the Hamiltonian and its zero-momentum Ward identity untouched.
    flow_variants = []
    signs = [1,1,-1,-1]
    for improvement in [0.,.5]:
        improved = [old+improvement*(terms[f"electric{i}"].matrix-
                                     terms[f"electric{(i-1)%4}"].matrix)
                    for i,old in enumerate(densities)]
        np.testing.assert_allclose(sum(improved),h,atol=2e-15)
        density = sum(coefficient*d for coefficient,d in zip(signs,improved))
        amplitudes = basis.conj().T@density@basis[:,0]
        f_sum = ((eigenvalues-eigenvalues[0])*abs(amplitudes)**2).sum()
        double_comm = commutator(density,commutator(h,density))
        check = np.vdot(basis[:,0],double_comm@basis[:,0]).real/2
        np.testing.assert_allclose(f_sum,check,atol=1e-12)
        flow_variants.append({"local_divergence_strength":improvement,
                              "finite_momentum_energy_f_sum":float(f_sum)})
    assert abs(flow_variants[0]["finite_momentum_energy_f_sum"]-
               flow_variants[1]["finite_momentum_energy_f_sum"])>.01
    initial_energy = np.vdot(initial,h@initial).real
    np.testing.assert_allclose(np.vdot(final,h@final).real,initial_energy,atol=1e-12)
    gate_order = [f"onsite{i}" for i in range(4)]+[f"electric{i}" for i in range(4)]
    gate_order += ["hop0","hop2","hop1","hop3","plaquette"]
    eigens = {name:np.linalg.eigh(term.matrix) for name,term in terms.items()}
    split_drifts = []
    for steps in [3,6,12]:
        for method,sequence,dt in [
            ("ordered",gate_order,duration/steps),
            ("symmetric",gate_order+gate_order[::-1],duration/(2*steps)),
        ]:
            v = initial.copy()
            for _ in range(steps):
                for name in sequence:
                    eig,vec = eigens[name]
                    v = vec@(np.exp(-1j*dt*eig)*(vec.conj().T@v))
            split_drifts.append({"steps":steps,"method":method,
                                 "expectation_change":float(np.vdot(v,h@v).real-initial_energy)})
    return {"integrated_regional_energy_current":float(integrated),
            "direct_regional_energy_change":observed,
            "electric_energy_commutator_frobenius_norm":energy_only_current,
            "energy_density_choices":flow_variants,
            "static_hamiltonian_energy_drift_under_gate_splitting":split_drifts}


def pressures_and_curvature(terms):
    h = sum_matrices(terms,terms)
    electro_x = sum_matrices(terms,["electric0","electric2"])
    electro_y = sum_matrices(terms,["electric1","electric3"])
    hop_x = sum_matrices(terms,["hop0","hop2"])
    hop_y = sum_matrices(terms,["hop1","hop3"])
    onsite = sum_matrices(terms,[f"onsite{i}" for i in range(4)])
    magnetic = terms["plaquette"].matrix
    energy,states = np.linalg.eigh(h)
    assert min(np.diff(energy[:3]))>1e-4
    levels = [0,1]
    rho = energy[1]-energy[0]

    def difference(matrix):
        return float(np.diff([np.vdot(states[:,k],matrix@states[:,k]).real for k in levels])[0])

    assemble = numerics()
    time_squared = float(TIME_SQUARED)
    frame = np.zeros((4,4))
    frame[0,0] = np.sqrt(time_squared)
    frame[1:,1:] = np.linalg.cholesky(np.asarray(metric(TIME_SQUARED)[1:,1:],float)).T
    inv = np.linalg.inv(frame)
    z,transform = edge_map_exact()
    edge_map = sp.lambdify(z,transform,"numpy")
    simplices = list(simplex_sources())

    def tidal(stress, k):
        # Supply a static plane modulation to the earlier normalized FCC
        # response. No unsupported local time-dependent stress is attached.
        cartesian_p = np.array([0.,0.,0.,k])
        p = frame.T@cartesian_p
        assert np.linalg.norm(stress@cartesian_p)<1e-13
        j = matter_source(p,inv@stress@inv.T,simplices)
        kernel,gauge = assemble(p,3)
        assert np.linalg.norm(gauge.conj().T@j)<1e-12
        quotient = null_space(gauge.conj().T)
        field = -quotient@np.linalg.solve(quotient.conj().T@kernel@quotient,quotient.conj().T@j)
        h00_lab = (edge_map(*np.exp(1j*p))[0]@field)/time_squared
        lambda_spatial = transfer_symbol(p[1:],3)/time_squared
        return 2*lambda_spatial*h00_lab.real

    choices = []
    for extra in [0.,1.]:
        def metric_h(ex,ey):
            return (np.exp(-ex)*hop_x+np.exp(-ey)*hop_y+
                    np.exp(ex-ey+extra*(ex+ey))*electro_x+
                    np.exp(ey-ex+extra*(ex+ey))*electro_y+
                    np.exp(-ex-ey)*magnetic+onsite)

        np.testing.assert_allclose(metric_h(0,0),h,atol=1e-15)
        derivative = [-hop_x+electro_x-electro_y+extra*(electro_x+electro_y)-magnetic,
                      -hop_y+electro_y-electro_x+extra*(electro_x+electro_y)-magnetic]
        pressure = -np.array([difference(d) for d in derivative])
        for axis in [0,1]:
            dr = np.eye(2)[axis]*1e-5
            plus = np.diff(np.linalg.eigvalsh(metric_h(*dr))[:2])[0]
            minus = np.diff(np.linalg.eigvalsh(metric_h(*(-dr)))[:2])[0]
            np.testing.assert_allclose(-(plus-minus)/(2e-5),pressure[axis],atol=2e-9)
        source = np.diag([rho,*pressure,0.])
        target = rho+sum(pressure)
        sourced = [tidal(source,k) for k in [.03,.015]]
        extrapolated = (4*sourced[1]-sourced[0])/3
        np.testing.assert_allclose(extrapolated,target,atol=2e-8)
        choices.append({"extra_electric_area_coupling":extra,
                        "energy_gap":float(rho),"pressures_x_y":pressure.tolist(),
                        "active_tidal_source":float(target),
                        "fcc_tidal_inferred_source_after_extrapolation":float(extrapolated)})
    expected = -2*difference(electro_x+electro_y)
    np.testing.assert_allclose(choices[1]["active_tidal_source"]-choices[0]["active_tidal_source"],
                               expected,atol=1e-12)
    assert abs(expected)>.01
    local_improvement = []
    for k in [.12,.06,.03]:
        pressure = k*k*np.exp(-k*k/2)
        # Fourier transform of (delta_ij*(-Delta)+partial_i partial_j) f.
        # Its static stress has no integral when f is spatially localized.
        observed = tidal(np.diag([0.,pressure,pressure,0.]),k)
        np.testing.assert_allclose(observed,2*pressure,rtol=.012)
        local_improvement.append({"axial_wave_number":k,
                                  "localized_stress_tidal_source":float(observed),
                                  "expected_source":float(2*pressure),
                                  "potential_coefficient_after_inverse_laplacian":float(observed/k**2)})
    return {"choices":choices,"active_tidal_change_from_electric_metric_term":float(expected),
            "localized_conserved_stress_control":local_improvement}


if __name__ == "__main__":
    terms,_,initial,charge,_,_ = plaquette()
    print(json.dumps({"energy_conservation":energy_currents(terms,initial,charge),
                      "stress_response":pressures_and_curvature(terms)},indent=2))
