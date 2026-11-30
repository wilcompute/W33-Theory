"""Exact infrared and local-source Ward tests for the repaired FCC Regge slab."""
from itertools import combinations, permutations
import json

import numpy as np
from scipy.linalg import null_space, qr
from scipy.optimize import brentq
import sympy as sp

from toe_20261130_fcc_lorentzian_regge import (
    EDGES, STEPS, STEP_INDEX, lattice_coefficients, metric, metric_compatibility_row, positions,
)
from toe_20261130_fcc_regge_curvature_kinetic import SPATIAL, TIME_EDGE, spatial_deficit_coefficients


TIME_SQUARED = sp.Rational(1, 64)
STRENGTH = 1/20
PAIRS = [(i, i) for i in range(4)] + list(combinations(range(4), 2))
BODY = STEP_INDEX[0, 1, 1, 1]
BASIS = []
for i, j in PAIRS:
    component = sp.zeros(4)
    component[i, j] = component[j, i] = 1
    BASIS.append(component)
STEPS_ARRAY = np.array(STEPS)


def metric_samples(steps):
    return sp.Matrix([[(sp.Matrix([edge])*h*sp.Matrix(edge))[0] for h in BASIS] for edge in steps])


def exact_infrared(coefficients):
    g_inv = metric(TIME_SQUARED).inv()
    h0 = sum(coefficients.values(), sp.zeros(15))
    m = metric_samples(STEPS)
    c0 = metric_compatibility_row((1, 1, 1))
    assert h0.rank() == 5 and (h0*m).is_zero_matrix and (c0*m).is_zero_matrix
    constrained = sp.eye(15)-sp.eye(15)[:, BODY]*c0
    shape_indices = [p-10 for p in m.row_join(constrained).rref()[1] if p >= 10]
    shape = constrained[:, shape_indices]
    assert shape.cols == 4 and (shape.T*h0*shape).rank() == 4
    directions = sp.eye(4)
    rays = list(directions.col(i) for i in range(4))
    rays.extend(directions.col(i)+directions.col(j) for i, j in combinations(range(4), 2))
    for p in rays:
        h1, h2 = sp.zeros(15), sp.zeros(15)
        for shift, block in coefficients.items():
            phase = p.dot(shift)
            h1 += phase*block
            h2 += phase**2*block/2
        m1 = sp.diag(*(sp.Matrix(STEPS)*p))*m/2
        c1 = metric_compatibility_row(tuple(1+v for v in p[1:]))-c0
        assert (c0*m1+c1*m).is_zero_matrix
        assert (m.T*h1*m).is_zero_matrix
        # No first-order metric/shape mixing, so the shape Schur term at k^2 vanishes.
        assert (shape.T*(h1*m+h0*m1)).is_zero_matrix
        # The expansion parameter is i times the real momentum scale.
        coefficient = m.T*h2*m + m.T*h1*m1 - m1.T*h1*m - m1.T*h0*m1
        k = g_inv*p
        p_squared = p.dot(k)
        traces = [sp.trace(g_inv*h) for h in BASIS]
        longitudinal = [h*k for h in BASIS]
        scalar = [k.dot(v) for v in longitudinal]
        fierz_pauli = sp.Matrix(10, 10, lambda i, j:
            p_squared*(sp.trace(g_inv*BASIS[i]*g_inv*BASIS[j])-traces[i]*traces[j])
            - 2*longitudinal[i].dot(g_inv*longitudinal[j])
            + traces[i]*scalar[j]+traces[j]*scalar[i])
        assert coefficient == fierz_pauli
    return {"homogeneous_metric_nullity": 10, "constrained_shape_rank": 4,
            "independent_quadratic_momentum_coefficients": len(rays), "shape_mixing_order_one_rank": 0,
            "real_momentum_action_sign_relative_to_fierz_pauli": -1}


def null_residue_identity():
    eta = sp.diag(-1, 1, 1, 1)
    # T_{contravariant} has T[3,:] = -T[0,:] for covector (1,0,0,1).
    lift = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1], [-1, 0, 0]])
    matrices = [lift*h[:3, :3]*lift.T for h in BASIS if not h[3, :].norm()]
    einstein = sp.Matrix(6, 6, lambda i, j: sp.trace(eta*matrices[i]*eta*matrices[j])
                         - sp.trace(eta*matrices[i])*sp.trace(eta*matrices[j])/2)
    transverse = sp.Matrix([[(h[1,1]-h[2,2]), h[1,2]] for h in matrices])
    assert einstein == transverse*sp.diag(sp.Rational(1, 2), 2)*transverse.T
    assert einstein.rank() == 2 and einstein.is_positive_semidefinite
    return {"conserved_null_source_space_dimension": 6, "einstein_numerator_rank": 2,
            "trace_coefficient": "-1/2", "positive_eigenvalues_in_fixture_basis": [1, 2]}


def simplex_sources():
    for order in permutations(range(4)):
        nodes = np.array(positions(order))
        steps = [tuple(nodes[j]-nodes[i]) for i, j in EDGES]
        inds = [STEP_INDEX[step] for step in steps]
        anchors = np.array([nodes[i] for i, _ in EDGES])
        yield nodes, inds, anchors, np.asarray(metric_samples(steps).inv(), dtype=float)


def simplex_phase_mean(phases):
    # Integral of a Fourier character on the barycentric simplex, normalized by volume.
    complete = np.r_[1.+0j, np.zeros(27, dtype=complex)]
    for phase in phases:
        for k in range(1, len(complete)):
            complete[k] += 1j*phase*complete[k-1]
    weight = 1.
    result = complete[0]
    for k in range(1, len(complete)):
        weight /= 4+k
        result += weight*complete[k]
    return result


def matter_source(p, stress, simplices):
    components = np.array([stress[i,j]*(1 if i == j else 2) for i,j in PAIRS])
    source = np.zeros(15, dtype=complex)
    for nodes, inds, anchors, reconstruct in simplices:
        phase = simplex_phase_mean(nodes @ p)
        source[inds] += np.exp(-1j*(anchors @ p))*phase*(reconstruct.T @ components)/24
    return source


def evaluate(coefficients, deficits, p):
    h = sum(block*np.exp(1j*np.dot(shift,p)) for shift, block in coefficients.items())
    j = sum(block*np.exp(1j*np.dot(shift,p[1:])) for shift, block in deficits.items())
    h += STRENGTH*4*np.sin(p[0]/2)**2/float(TIME_SQUARED)*(j.conj().T @ j)
    return h


def transverse_stresses(cartesian_p):
    transverse = null_space(cartesian_p[None, :])
    a, b, c = transverse.T
    trial = [np.outer(a,a), np.outer(b,b), np.outer(c,c),
             np.outer(a,b)+np.outer(b,a), np.outer(a,c)+np.outer(c,a), np.outer(b,c)+np.outer(c,b)]
    return trial


def finite_exchange(coefficients, deficits):
    coeffs = {shift: np.asarray(block, dtype=float) for shift, block in coefficients.items()}
    spatial = {shift: np.asarray(block, dtype=float) for shift, block in deficits.items()}
    g = np.asarray(metric(TIME_SQUARED), dtype=float)
    inverse_frame = np.linalg.inv(np.asarray(sp.diag(sp.sqrt(TIME_SQUARED),
                                metric(TIME_SQUARED)[1:,1:].cholesky().T), dtype=float))
    simplices = list(simplex_sources())
    eta = np.diag([-1, 1, 1, 1])
    rows = []
    for p_cart in [np.array(p, dtype=float) for p in [(0,1,0,0), (.3,1,.4,-.2), (1.3,.3,.2,.2)]]:
        stresses = transverse_stresses(p_cart)
        if p_cart[0] == 0:
            # Explicit static density and transverse pressure sources.
            stresses[:2] = [np.diag([1,0,0,0]), np.diag([0,0,1,0])]
        target = np.array([[np.trace(eta@a@eta@b)-np.trace(eta@a)*np.trace(eta@b)/2
                            for b in stresses] for a in stresses])/(p_cart @ eta @ p_cart)
        covector = np.linalg.solve(inverse_frame.T, p_cart)
        errors = []
        for scale in [.24, .12, .06, .03, .015]:
            p = scale*covector
            phases = np.exp(1j*STEPS_ARRAY @ p)
            gauge = 2*(phases-1)[:,None]*(STEPS_ARRAY @ g)
            constraints = np.vstack([gauge.conj().T, np.asarray(metric_compatibility_row(
                tuple(complex(q) for q in np.exp(1j*p[1:]))), dtype=complex)])
            basis = null_space(constraints)
            assert basis.shape == (15, 10)
            sources = np.column_stack([matter_source(p, inverse_frame@s@inverse_frame.T, simplices)
                                       for s in stresses])
            ward = np.linalg.norm(gauge.conj().T@sources)
            assert ward < 5e-13
            kernel = basis.conj().T @ evaluate(coeffs, spatial, p) @ basis
            reduced = basis.conj().T @ sources
            actual = -scale**2 * reduced.conj().T @ np.linalg.solve(kernel, reduced)
            error = np.max(np.abs(actual-target))
            errors.append(float(error))
            rows.append({"cartesian_covector": p_cart.tolist(), "scale": scale,
                         "ward_residual": float(ward), "einstein_exchange_max_error": float(error),
                         "density_or_first_source_exchange": float(actual[0,0].real),
                         "density_pressure_or_first_pair_exchange": float(actual[0,1].real)})
        assert errors[-1] < .001 and errors[-2] > 3.7*errors[-1]
    return rows


def finite_poles(coefficients, deficits):
    coeffs = {shift: np.asarray(block, dtype=float) for shift, block in coefficients.items()}
    spatial = {shift: np.asarray(block, dtype=float) for shift, block in deficits.items()}
    g = np.asarray(metric(TIME_SQUARED), dtype=float)
    frame = np.linalg.cholesky(abs(g)).T
    inverse = np.linalg.inv(frame)
    simplices = list(simplex_sources())
    tau = frame[0,0]
    direction = np.array([1, .36, -.21])
    direction /= np.linalg.norm(direction)
    transverse = null_space(direction[None, :]).T
    a, b, c = np.vstack([transverse, direction])
    spatial_stresses = [np.outer(a,a), np.outer(b,b), np.outer(c,c),
                        np.outer(a,b)+np.outer(b,a), np.outer(a,c)+np.outer(c,a), np.outer(b,c)+np.outer(c,b)]
    eta = np.diag([-1, 1, 1, 1])

    def stress_at_frequency(stress, ratio):
        velocity = stress @ direction/ratio
        return np.block([[np.array([[direction @ velocity/ratio]]), -velocity[None,:]],
                         [-velocity[:,None], stress]])

    continuum = [stress_at_frequency(s, 1) for s in spatial_stresses]
    target = np.array([[np.trace(eta@s@eta@t)-np.trace(eta@s)*np.trace(eta@t)/2
                        for t in continuum] for s in continuum])
    assert np.linalg.matrix_rank(target, tol=1e-10) == 2
    rows = []
    for scale in [.36, .18, .09]:
        p_space = scale*frame[1:,1:].T @ direction
        factors = np.exp(1j*STEPS_ARRAY[SPATIAL,1:] @ p_space)-1
        _, _, pivot = qr((factors[:,None]*STEPS_ARRAY[SPATIAL,1:]).T, pivoting=True)
        drop = {SPATIAL[i] for i in pivot[:3]} | {TIME_EDGE}
        keep = [i for i in range(15) if i not in drop]
        c_row = np.asarray(metric_compatibility_row(np.exp(1j*p_space)), dtype=complex)
        basis = np.eye(15)[:,keep] @ null_space(c_row[:,keep])
        j = sum(block*np.exp(1j*np.dot(shift,p_space)) for shift, block in spatial.items())
        transfer = (j@basis).conj().T@(j@basis)

        def projected(theta):
            return basis.conj().T @ evaluate(coeffs, spatial, np.r_[theta,p_space]) @ basis

        def derivative(theta):
            p = np.r_[theta,p_space]
            h = sum(1j*shift[0]*block*np.exp(1j*np.dot(shift,p)) for shift, block in coeffs.items())
            return basis.conj().T@h@basis + 2*STRENGTH*np.sin(theta)/float(TIME_SQUARED)*transfer

        left, right = .84*scale*tau, 1.16*scale*tau
        crossings = np.flatnonzero(np.linalg.eigvalsh(projected(left))*np.linalg.eigvalsh(projected(right)) < 0)
        assert len(crossings) == 2
        combined = np.zeros((6,6), dtype=complex)
        frequencies, weights = [], []
        for band in crossings:
            root = brentq(lambda x: np.linalg.eigvalsh(projected(x))[band], left, right, xtol=3e-15)
            values, modes = np.linalg.eigh(projected(root))
            assert abs(values[band]) < 1e-10
            mode = modes[:,band]
            slope = (mode.conj() @ derivative(root) @ mode).real
            assert slope > 0
            ratio = root/(scale*tau)
            sources = np.column_stack([
                matter_source(np.r_[root,p_space], inverse@stress_at_frequency(s,ratio)@inverse.T, simplices)
                for s in spatial_stresses])
            amplitude = mode.conj() @ basis.conj().T @ sources
            residue = 2*(root/tau)/tau/slope*np.outer(amplitude.conj(), amplitude)
            assert np.linalg.eigvalsh(residue)[-1] > 0
            combined += residue
            frequencies.append(float(ratio))
            weights.append(float(np.trace(residue).real))
        rows.append({"momentum_magnitude": scale, "frequency_ratios": frequencies,
                     "positive_residue_traces": weights,
                     "combined_residue_error": float(np.max(abs(combined-target)))})
    assert rows[-1]["combined_residue_error"] < rows[0]["combined_residue_error"]/2
    return rows


def nodal_scalar_ward():
    g = np.asarray(metric(TIME_SQUARED), dtype=float)
    inverse = np.linalg.inv(g)
    frame = np.linalg.cholesky(abs(g)).T
    simplices = list(simplex_sources())
    affine_inverses = [np.linalg.inv(nodes[1:]-nodes[0]) for nodes, _, _, _ in simplices]

    def gradients(momentum):
        return np.array([affine @ (np.exp(1j*(nodes[1:] @ momentum))-np.exp(1j*(nodes[0]@momentum)))
                         for affine, (nodes, _, _, _) in zip(affine_inverses, simplices)])

    def scalar_symbol(momentum):
        d = gradients(momentum)
        return np.einsum("si,ij,sj->",d.conj(),inverse,d).real/24

    def on_shell(spatial_momentum):
        p = frame[1:,1:].T @ spatial_momentum
        guess = frame[0,0]*np.linalg.norm(spatial_momentum)
        omega = brentq(lambda theta: scalar_symbol(np.r_[theta,p]), .8*guess, 1.2*guess, xtol=1e-15)
        return np.r_[omega,p]

    rows = []
    for scale in [.4, .2, .1, .05]:
        p = on_shell(scale*np.array([1., .23, -.17]))
        q = on_shell(scale*np.array([.23, -.61, .41]))
        total = p+q
        source = np.zeros(15, dtype=complex)
        for v, w, (_, inds, anchors, reconstruct) in zip(gradients(p), gradients(q), simplices):
            raised_v, raised_w = inverse@v, inverse@w
            stress = np.outer(raised_v,raised_w)+np.outer(raised_w,raised_v)-(v@raised_w)*inverse
            components = np.array([stress[i,j]*(1 if i == j else 2) for i,j in PAIRS])
            source[inds] += np.exp(-1j*(anchors @ total))*(reconstruct.T @ components)/24
        gauge = 2*(np.exp(1j*STEPS_ARRAY@total)-1)[:,None]*(STEPS_ARRAY@g)
        residual = np.linalg.norm(gauge.conj().T@source)/(np.linalg.norm(gauge)*np.linalg.norm(source))
        dispersion_residual = max(abs(scalar_symbol(p)), abs(scalar_symbol(q)))
        assert dispersion_residual < 2e-14 and residual > 1e-7
        rows.append({"momentum_scale": scale, "scalar_dispersion_residual": float(dispersion_residual),
                     "relative_ward_residual": float(residual)})
    assert rows[-2]["relative_ward_residual"] > 3.5*rows[-1]["relative_ward_residual"]
    return rows


if __name__ == "__main__":
    coefficients = lattice_coefficients(TIME_SQUARED)
    deficits = spatial_deficit_coefficients()
    print(json.dumps({"status": "PASS", "exact_infrared": exact_infrared(coefficients),
                      "null_source_residue": null_residue_identity(),
                      "local_source_exchange": finite_exchange(coefficients, deficits),
                      "finite_pole_residues": finite_poles(coefficients, deficits),
                      "nodal_scalar_ward_test": nodal_scalar_ward()},
                     indent=2))
