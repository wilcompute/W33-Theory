"""Test spatially varying scalar lapse against the canonical shift algebra."""
import json

import numpy as np
import sympy as sp

from toe_20261130_fcc_lorentzian_regge import metric
from toe_20261130_fcc_scalar_cone import TIME_SQUARED, spatial_stencil
from toe_20261201_fcc_smooth_exact_cone import spatial_jet
from toe_20261206_fcc_proper_time_lapse import proper_generator_factor


def soft_lapse():
    u = float(TIME_SQUARED)
    stiffness = spatial_stencil(3)
    offsets = np.array(list(stiffness))[:, 0]
    weights = u*np.array(list(stiffness.values()), dtype=float)
    inverse_metric = float(metric(TIME_SQUARED).inv()[1, 1])

    def mode(k):
        phase = np.exp(1j*offsets*k)
        s = float((weights@phase).real)
        ds = float((1j*weights@(offsets*phase)).real)
        phase_energy = 2*np.arcsin(np.sqrt(s)/2)
        scale = proper_generator_factor(s)/np.sqrt(u)
        a = scale
        b = s*(1-s/4)*scale
        group_velocity = ds/(2*np.sin(phase_energy)*np.sqrt(u))
        return a, b, phase_energy/np.sqrt(u)*group_velocity

    def coefficient(k, ell, prescription):
        a, b, _ = mode(k-ell/2)
        ar, br, _ = mode(k+ell/2)
        if prescription == "positive_sandwich":
            am, bm = np.sqrt(a*ar), np.sqrt(b*br)
        elif prescription == "arithmetic":
            am, bm = (a+ar)/2, (b+br)/2
        else:
            # An explicit second-derivative lapse term, preserving
            # the unit-lapse Hamiltonian and all midpoint symmetries.
            am = np.sqrt(a*ar)*(1+.3*np.sin(ell/2)**2)
            bm = np.sqrt(b*br)*(1-.4*np.sin(ell/2)**2)
        return (am*b-ar*bm)/(-ell)

    rows = []
    for k in [.1, .2, .4, .8, 1.4, 2.4]:
        _, _, geometric = mode(k)
        canonical = inverse_metric*k
        measurements = {}
        for label in ["positive_sandwich", "arithmetic", "lapse_second_derivative"]:
            wide = (coefficient(k, 1e-3, label)+coefficient(k, -1e-3, label))/2
            tight = (coefficient(k, 5e-4, label)+coefficient(k, -5e-4, label))/2
            extrapolated = (4*tight-wide)/3
            np.testing.assert_allclose(extrapolated, geometric, atol=1e-10)
            measurements[label] = float(extrapolated)
        rows.append({"hard_character":k,"canonical_shift_charge":canonical,
                     "soft_lapse_bracket_charge":geometric,
                     "relative_mismatch":float((geometric-canonical)/canonical),
                     "soft_limit_by_lapse_prescription":measurements})
    assert abs(rows[-1]["relative_mismatch"]) > .1
    return {"inverse_axial_metric":inverse_metric,"fixtures":rows}


def protected_band():
    u = float(TIME_SQUARED)
    g = float(metric(TIME_SQUARED).inv()[1, 1])

    def kinetic(k):
        symbol = u*spatial_jet(np.array([k, 0., 0.]))[0]
        phase = 2*np.arcsin(np.sqrt(symbol)/2)
        assert abs(k) < 1
        np.testing.assert_allclose(phase*phase/u, g*k*k, atol=1e-15)
        return proper_generator_factor(symbol)/np.sqrt(u)

    # Pull the continuum one-dimensional Hamiltonian and shift through
    # the modewise canonical transformation phi=sqrt(A)*phi_tilde.
    rows = []
    for k in [.21, .47, .68]:
        for n, m in [(.06, .11), (-.12, .08), (.18, -.05), (-.03, -.13)]:
            mid_a, mid_b, out = k+n, k+m, k+n+m
            ak, aa, ab, ao = [kinetic(x) for x in [k, mid_a, mid_b, out]]
            hm_hn = np.sqrt(ao*aa)*g*mid_a*k/np.sqrt(aa*ak)
            hn_hm = np.sqrt(ao*ab)*g*mid_b*k/np.sqrt(ab*ak)
            observed = hm_hn-hn_hm
            shift = g*(n-m)*k*np.sqrt(ao/ak)
            assert abs(observed-shift) < 2e-15
            # The same canonical map preserves the commutator of
            # two continuum shift-vector insertions, tested separately.
            first = (1j*mid_b*np.sqrt(ao/ab))*(1j*k*np.sqrt(ab/ak))
            second = (1j*mid_a*np.sqrt(ao/aa))*(1j*k*np.sqrt(aa/ak))
            shift_bracket = (n-m)*k*np.sqrt(ao/ak)
            assert abs(first-second-shift_bracket) < 2e-15
            rows.append({"incoming":k,"lapse_transfers":[n,m],
                         "lapse_bracket_residual":float(abs(observed-shift)),
                         "shift_bracket_residual":float(abs(first-second-shift_bracket))})
    return rows


def local_ring():
    results = []
    for n in [5, 7, 9, 11]:
        eye = sp.eye(n)
        # Columns are the adjacent-site sums and the oriented differences.
        sums = sp.Matrix.hstack(*[eye[:, i]+eye[:, (i+1)%n] for i in range(n)])
        differences = sp.Matrix.hstack(*[eye[:, (i+1)%n]-eye[:, i] for i in range(n)])
        omega = differences@sums.inv()
        ones = sp.ones(n, 1)
        assert omega.T == -omega and omega@ones == sp.zeros(n, 1)
        assert omega.rank() == n-1
        shifts = [sums[:, i]@differences[:, i].T/2 for i in range(n)]
        assert all(g.T@omega+omega@g == sp.zeros(n) for g in shifts)

        def scalar_operators(lapse):
            edge_values = [(lapse[i]+lapse[(i+1)%n])/2 for i in range(n)]
            return sp.diag(*lapse),differences@sp.diag(*edge_values)@differences.T

        def lapse_bracket(first, second):
            a, b = scalar_operators(first)
            aa, bb = scalar_operators(second)
            return aa@b-a@bb

        # Every bond shift comes from the commutator of two site lapses.
        for i in range(n):
            assert lapse_bracket(eye[:, i], eye[:, (i+1)%n]) == shifts[i]
        for j in [1, 2]:
            first = sp.Matrix([i**j for i in range(n)])
            second = sp.Matrix([(i*i+1) % 5 for i in range(n)])
            weights = [first[i]*second[(i+1)%n]-second[i]*first[(i+1)%n] for i in range(n)]
            assert lapse_bracket(first, second) == sum(
                (v*g for v, g in zip(weights, shifts)), sp.zeros(n))

        def commute(a, b):
            return a@b-b@a

        first_escape = commute(shifts[0], shifts[1])
        assert first_escape[0, 2] == sp.Rational(1, 4)
        generated = shifts.copy()
        farthest = n//2
        for start in range(n):
            bracket = shifts[start]
            for distance in range(1, farthest+1):
                end = (start+distance)%n
                bracket = commute(bracket, shifts[end])
                pair = sums[:, start]@differences[:, end].T+sums[:, end]@differences[:, start].T
                pivot = next(index for index, entry in enumerate(pair) if entry != 0)
                factor = bracket[pivot]/pair[pivot]
                assert factor != 0 and bracket == factor*pair
                generated.append(bracket)
        assert all(g@ones == sp.zeros(n, 1) and g.T@omega+omega@g == sp.zeros(n)
                   for g in generated)
        flattened = sp.Matrix.hstack(*[g.reshape(n*n, 1) for g in generated])
        rank = flattened.rank()
        assert rank == n*(n+1)//2-1
        probe_orbits = [sp.Matrix.hstack(*[g@q for g in generated]).rank()
                        for q in [ones, eye[:, 0], sp.Matrix(range(n))]]
        assert probe_orbits == [0, n, n]
        results.append({"sites":n,"nearest_bond_shift_count":n,"generated_lie_dimension":rank,
                        "predicted_dimension":n*(n+1)//2-1,
                        "first_next_nearest_commutator_entry":str(first_escape[0, 2]),
                        "maximum_shortest_pair_distance_generated":farthest,
                        "orbit_dimensions_for_constant_and_two_nonconstant_fields":probe_orbits})
    return results


if __name__ == "__main__":
    print(json.dumps({"fcc_soft_normal_deformation":soft_lapse(),
                      "protected_band_canonical_pullback":protected_band(),
                      "nearest_link_odd_ring_closure":local_ring()},indent=2))
