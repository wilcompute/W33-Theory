"""Compare the Hamiltonian phase and the homogeneous gravitational lapse vertex."""
from fractions import Fraction
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

from toe_20261130_fcc_lorentzian_regge import metric
from toe_20261130_fcc_scalar_cone import TIME_SQUARED, spatial_stencil, transfer_symbol


def lapse_factor(symbol):
    x = np.sqrt(symbol) / 2
    return np.sqrt(1 - x*x) * np.divide(np.arcsin(x), x, out=np.ones_like(x), where=x != 0)


def proper_generator_factor(symbol):
    """theta/sin(theta) on the stable branch, including its removable zero."""
    return lapse_factor(symbol)/(1-symbol/4)


def coefficients(last):
    terms = [Fraction(1), Fraction(-1, 12)]
    for order in range(2, last+1):
        terms.append(terms[-1] * Fraction(order-1, 2*(2*order+1)))
    return terms


def transfer_map_checks(symbol):
    eye = np.eye(2)
    a, b = .27, .81
    rows = []
    for s in np.quantile(symbol, [.1, .5, .9, 1.]):
        angle = 2*np.arcsin(np.sqrt(s)/2)

        def bare(lapse):
            diagonal = 1-lapse*lapse*s/2
            return np.array([[diagonal, lapse],
                             [-lapse*s*(1-lapse*lapse*s/4), diagonal]])

        step = bare(1)
        complex_structure = (step-np.cos(angle)*eye)/np.sin(angle)
        np.testing.assert_allclose(complex_structure@complex_structure, -eye, atol=1e-14)

        def proper(lapse):
            return np.cos(lapse*angle)*eye + np.sin(lapse*angle)*complex_structure

        analytic = np.diag([s*(1-s/4), 1.])*proper_generator_factor(s)
        np.testing.assert_allclose(angle*complex_structure,
                                  np.array([[0., 1.], [-1., 0.]])@analytic, atol=1e-14)
        np.testing.assert_allclose(proper(1), step, atol=1e-14)
        error = np.linalg.norm(proper(b)@proper(a)-proper(a+b))
        assert error < 1e-14
        rows.append({"symbol":float(s),
                     "bare_transfer_partition_defect":float(np.linalg.norm(bare(b)@bare(a)-bare(a+b))),
                     "bare_order_commutator":float(np.linalg.norm(bare(b)@bare(a)-bare(a)@bare(b))),
                     "proper_transfer_partition_defect":float(error)})
    return rows


def homogeneous_replay():
    grid = np.linspace(-np.pi, np.pi, 21, endpoint=False)
    vectors = np.stack(np.meshgrid(grid, grid, grid, indexing="ij"), axis=-1)
    s = transfer_symbol(vectors, 3)
    angle = 2*np.arcsin(np.sqrt(s)/2)
    exact = lapse_factor(s)
    maximum = 3*np.pi**2/128  # certified global bound for the FCC stencil
    assert s.max() < maximum
    c = coefficients(7)
    assert c[:4] == [1, Fraction(-1, 12), Fraction(-1, 120), Fraction(-1, 840)]
    reductions = []
    for order in [0, 1, 2, 3, 4]:
        local = np.polynomial.polynomial.polyval(s, list(map(float, c[:order+1])))
        mismatch = local/exact-1
        bound = float(abs(c[order+1]))*maximum**(order+1)/(1-maximum/4)/lapse_factor(maximum)
        assert np.min(mismatch) > -5e-15 and np.max(mismatch) <= bound+5e-15
        reductions.append({"improvement_order":order,
                           "maximum_sampled_charge_error":float(np.max(mismatch)),
                           "analytic_uniform_charge_error_bound":float(bound)})

    def state_probe(center, width):
        displacement = vectors - np.array(center)
        displacement = np.arctan2(np.sin(displacement), np.cos(displacement))
        weight = np.exp(-np.sum(displacement**2, axis=-1)/(2*width**2))
        weight /= np.sum(weight)
        dt = 1e-5
        naive = lambda lapse: 2*np.arcsin(lapse*np.sqrt(s)/2)
        finite_difference = np.sum(weight*(naive(1+dt)-naive(1-dt))/(2*dt))
        inertial = np.sum(weight*angle)
        uncorrected = np.sum(weight*2*np.tan(angle/2))
        corrected = np.sum(weight*2*np.tan(angle/2)*exact)
        local = np.polynomial.polynomial.polyval(s, list(map(float, c[:4])))
        improved = np.sum(weight*2*np.tan(angle/2)*local)
        np.testing.assert_allclose(finite_difference, uncorrected, atol=2e-11)
        np.testing.assert_allclose(corrected, inertial, atol=2e-14)
        return {"center":center,"width":width,"inertial_phase_per_tick":float(inertial),
                "bare_lapse_charge_over_inertial":float(uncorrected/inertial),
                "order_three_lapse_charge_over_inertial":float(improved/inertial),
                "exact_lapse_charge_over_inertial":float(corrected/inertial)}

    packets = [state_probe(center, width) for center, width in
               [([.38, .18, -.21], .19), ([1.2, -1.6, .7], .42),
                ([2.8, -2.7, 2.6], .38)]]
    # Exact lapse changes form a semigroup on the positive phase branch.
    # Changing two bare lapse ticks of the same sign gives a partition error
    # even at fixed total assigned proper time.
    a, b = .27, .81
    part = (2*np.arcsin(a*np.sqrt(s)/2) + 2*np.arcsin(b*np.sqrt(s)/2)
            - 2*np.arcsin((a+b)*np.sqrt(s)/2))
    assert np.max(part) < 0 and np.max(abs(part)) > 0
    return {"global_stability_bound":maximum,"stencil_order":3,
            "sampled_momenta":int(s.size),"max_sampled_symbol":float(s.max()),
            "series_coefficients":list(map(str,c)),
            "improvements":reductions,"packets":packets,
            "maximum_nonadditivity_of_individual_bare_eigenphases":float(np.max(abs(part))),
            "unequal_lapse_transfer_checks":transfer_map_checks(s)}


def one_particle_conservation():
    """Energy current on the proper-time branch, before any metric interaction."""
    u = float(TIME_SQUARED)
    frame = np.linalg.cholesky(np.array(metric(TIME_SQUARED)[1:, 1:], float)).T
    stencil = spatial_stencil(3)
    offsets = np.array(list(stencil))
    weights = u*np.array(list(stencil.values()), float)

    def energy_and_grad(p):
        phase = np.exp(1j*(offsets@p))
        symbol = float(np.real(weights@phase))
        np.testing.assert_allclose(symbol, transfer_symbol(p, 3), atol=5e-14)
        grad = np.real((1j*weights*phase)@offsets)
        angle = 2*np.arcsin(np.sqrt(symbol)/2)
        return angle/np.sqrt(u), grad/(2*np.sin(angle)*np.sqrt(u))

    t, w = leggauss(12)
    changes = []
    for scale in [.6, .3, .15, .075]:
        p = scale*np.array([1., .41, -.37])
        q = scale*np.array([.29, -.18, .12])
        energy, grad = energy_and_grad(p)
        outgoing, _ = energy_and_grad(p+q)
        difference = outgoing-energy
        density = (outgoing+energy)/2
        avg_grad = sum(weight*energy_and_grad(p+(.5+.5*node)*q)[1]/2 for node,weight in zip(t,w))
        k = 2*np.sin(q/2)
        current = density*(q/k)*avg_grad
        ward = abs(k@current-difference*density)
        assert ward < 2e-13
        momentum = np.linalg.solve(frame.T,p)
        energy_flow = energy*(frame@grad)
        changes.append({"scale":scale,
                        "finite_transfer_continuity_error":float(ward),
                        "relative_forward_energy_flux_vs_momentum_mismatch":float(
                            np.linalg.norm(energy_flow-momentum)/np.linalg.norm(momentum))})
    errors = [row["relative_forward_energy_flux_vs_momentum_mismatch"] for row in changes]
    assert all(a/b>40 for a,b in zip(errors,errors[1:]))
    return changes


def exponential_generator_tail():
    # The lapse-generator factor theta/sin(theta) has nonnegative Taylor coefficients.
    # A power of S has no support outside 3 times that power in FCC bond hops.
    s_bound = 3*np.pi**2/128
    k = np.arange(512)*2*np.pi/512
    s = transfer_symbol(np.c_[k, np.zeros((len(k), 2))], 3)
    axial = np.fft.ifft(proper_generator_factor(s)).real
    records = []
    for separation in [1, 3, 6, 9, 15, 24]:
        bound = s_bound**((separation+2)//3) * proper_generator_factor(1.)
        assert abs(axial[separation]) < bound
        records.append({"projected_axial_separation":separation,
                        "coefficient":float(axial[separation]),
                        "analytic_bound":float(bound)})
    return records


if __name__ == "__main__":
    result = homogeneous_replay()
    result["one_particle_conserved_energy_current"] = one_particle_conservation()
    result["proper_generator_factor_axial_range"] = exponential_generator_tail()
    print(json.dumps(result, indent=2))
