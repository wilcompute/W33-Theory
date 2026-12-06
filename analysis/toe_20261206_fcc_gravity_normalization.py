"""Independent Newton, null-source and tensor-pole calibrations of the FCC action."""
import json

import numpy as np
from scipy.linalg import null_space
import sympy as sp

from toe_20261130_fcc_shared_graviton_cone import (
    PAIRS, TIME_SQUARED, edge_map_exact, hodge_symbol, matter_source, metric,
    numerics, simplex_sources, transfer_symbol,
)


ETA = np.diag([-1., 1., 1., 1.])


def stresses(direction):
    x, y = null_space(direction[None, :]).T
    positive, negative = np.r_[1., x], np.r_[1., -x]
    shear = np.zeros((4, 4))
    shear[1:, 1:] = (np.outer(x, x) - np.outer(y, y)) / np.sqrt(2)
    density = np.diag([1., 0., 0., 0.])
    return [density, np.outer(positive, positive), np.outer(negative, negative), shear]


def exchange_numerator(sources, trace_coefficient):
    return np.array([[np.trace(ETA @ a @ ETA @ b)
                      - trace_coefficient * np.trace(ETA @ a) * np.trace(ETA @ b)
                      for b in sources] for a in sources])


def benchmark():
    assemble = numerics()
    arguments, transform = edge_map_exact()
    edge_map = sp.lambdify(arguments, transform, "numpy")
    time_sq = float(TIME_SQUARED)
    inverse_frame = np.zeros((4, 4))
    inverse_frame[0, 0] = 1 / np.sqrt(time_sq)
    inverse_frame[1:, 1:] = np.linalg.inv(
        np.linalg.cholesky(np.array(metric(TIME_SQUARED)[1:, 1:], float)).T)
    simplices = list(simplex_sources())

    def plain_source(p, tensor):
        return matter_source(p, inverse_frame @ tensor @ inverse_frame.T, simplices)

    def centered_metric_map(p):
        rephase = np.exp(-.5j*np.array([p[i] + p[j] for i, j in PAIRS]))
        return rephase[:, None] * edge_map(*np.exp(1j*p))[:10]

    def centered_source(p, centered_stresses):
        # This dual defines a comparison source on the centered chart.
        columns = [[t[i, j] * (1 if i == j else 2) for i, j in PAIRS]
                   for t in centered_stresses]
        return centered_metric_map(p).conj().T @ np.array(columns).T

    def static_exchange(momentum, columns):
        kernel, gauge = assemble(momentum, 3)
        assert np.linalg.norm(gauge.conj().T @ columns) < 3e-12
        quotient = null_space(gauge.conj().T)
        reduced = quotient.conj().T @ columns
        fields = -quotient @ np.linalg.solve(quotient.conj().T @ kernel @ quotient, reduced)
        return columns.conj().T @ fields, fields

    rows = []
    for vector in [[1, 0, 0], [1, .4, -.2], [.3, -.8, 1.2]]:
        controls = []
        for scale in [.24, .12, .06, .03, .015]:
            spatial = scale*np.asarray(vector)
            p = np.r_[0., spatial]
            lattice_lambda = transfer_symbol(spatial, 3) / time_sq
            direction = (inverse_frame.T @ p)[1:]
            natural = stresses(direction)
            expected = exchange_numerator(natural, .5)
            assert abs(expected[0, 0] - .5) < 1e-12
            assert abs(expected[0, 1] - 1) < 1e-12
            assert abs(expected[1, 1]) < 1e-12 and abs(expected[1, 2] - 4) < 1e-12
            # Construct a second family conserved in the exact centered metric.
            phase = np.exp(-.5j*spatial)
            spatial_inverse = (phase[:, None]*hodge_symbol(spatial, 3)*phase.conj()[None, :]).real
            frame = np.zeros((4, 4))
            frame[0, 0] = 1/np.sqrt(time_sq)
            frame[1:, 1:] = np.linalg.cholesky(spatial_inverse)
            centered = [frame @ t @ frame.T for t in stresses((frame.T @ np.r_[0., 2*np.sin(spatial/2)])[1:])]
            native = np.column_stack([plain_source(p, tensor) for tensor in natural])
            observed, fields = static_exchange(p, native)
            observed *= lattice_lambda
            exact = lattice_lambda*static_exchange(p, centered_source(p, centered))[0]
            np.testing.assert_allclose(exact, expected, atol=1e-9)
            # R0_parallel0_parallel = lambda*h00_lab/2 for a static density.
            lapse = (centered_metric_map(p) @ fields)[0, 0] / time_sq
            tidal = 2*lattice_lambda*lapse.real  # ratio to 4*pi*g_G
            temporal = 2*np.arcsin(np.sqrt(transfer_symbol(spatial, 3))/2)
            on_shell = np.r_[temporal, spatial]
            tensor_source = plain_source(on_shell, natural[-1])
            kernel, gauge = assemble(on_shell, 3)
            quotient = null_space(gauge.conj().T)
            values, modes = np.linalg.eigh(quotient.conj().T @ kernel @ quotient)
            basis = quotient @ modes[:, np.argsort(abs(values))[:2]]
            assert np.linalg.norm(gauge.conj().T @ tensor_source) < 3e-12
            dt = np.array([2e-6, 0, 0, 0])
            slope = basis.conj().T @ (
                assemble(on_shell+dt, 3)[0] - assemble(on_shell-dt, 3)[0]
            ) @ basis / (2*dt[0])
            a = basis.conj().T @ tensor_source
            factor = 2*np.sin(temporal)/time_sq
            radiative = (factor*a.conj().T @ np.linalg.solve(slope, a)).real
            estimates = np.array([2*observed[0, 0].real, observed[0, 1].real,
                                  observed[1, 2].real/4, radiative, tidal])
            controls.append({"scale": scale, "multipliers_of_input_g": estimates.tolist(),
                             "same_beam_normalized_exchange": float(observed[1, 1].real),
                             "apparent_extra_trace_exchange": float(
                                 observed[0, 0].real - observed[1, 2].real/8),
                             "static_imaginary_max": float(max(abs(observed.imag.ravel())))})
        assert max(abs(np.array(controls[-1]["multipliers_of_input_g"])-1)) < .002
        values = np.array([row["multipliers_of_input_g"] for row in controls])
        extrapolate = (4*values[-1]-values[-2])/3
        assert max(abs(extrapolate-1))<max(abs(values[-1]-1))
        rows.append({"character_direction": vector, "controls": controls,
                     "two_point_quadratic_extrapolation":extrapolate.tolist()})
    return rows


def scalar_discriminator():
    probes = stresses(np.array([0., 0., 1.]))
    target = exchange_numerator(probes, .5)
    massive = exchange_numerator(probes, 1/3)
    trace = np.array([np.trace(ETA @ s) for s in probes])
    np.testing.assert_allclose(massive-target, np.outer(trace, trace)/6, atol=1e-14)
    # Arbitrary species-dependent couplings to two healthy trace scalars.
    charges = np.array([[.2, .7], [.5, -.3], [.1, .45]])
    residual = charges @ charges.T
    assert min(np.linalg.eigvalsh(residual)) > -1e-14
    # At fixed spatial momentum q, massive healthy scalars multiply each
    # outer product by q^2/(q^2+m^2) after stripping the wave denominator.
    momentum_sq = np.array([.0004, .01, .16, 1.])
    mass_sq = np.array([0., .09])
    samples = [(charges*(s/(s+mass_sq))) @ charges.T for s in momentum_sq]
    increments = [float(np.linalg.eigvalsh(b-a)[0]) for a,b in zip(samples,samples[1:])]
    assert min(increments) > -1e-14
    return {"predicted_optical_to_Newton_coupling_ratio_GR": target[0, 1]/(2*target[0, 0]),
            "ratio_Fierz_Pauli_after_matching_Newton": massive[0, 1]/(2*massive[0, 0]),
            "trace_residual_example":residual.tolist(),
            "trace_residual_eigenvalues":np.linalg.eigvalsh(residual).tolist(),
            "smallest_Loewner_increment_eigenvalues":increments}


if __name__ == "__main__":
    print(json.dumps({"calibrations_in_order":["Newton exchange", "density-null", "opposite null",
                                               "tensor pole", "lapse tidal response"],
                      "normalized_FCC_responses":benchmark(),
                      "positive_scalar_discriminator":scalar_discriminator()},indent=2))
