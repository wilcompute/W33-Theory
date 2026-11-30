"""Flat Lorentzian Regge Hessian on the Freudenthal product of time and FCC."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, permutations
import json

import numpy as np
import sympy as sp
from scipy.linalg import eig
from sympy.polys.matrices import DomainMatrix


EDGES = tuple(combinations(range(5), 2))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
STEPS = tuple(tuple((mask >> i) & 1 for i in range(4)) for mask in range(1, 16))
STEP_INDEX = {step: i for i, step in enumerate(STEPS)}
SPATIAL_METRIC = sp.ones(3) + sp.eye(3)
KEEP = [i for i, step in enumerate(STEPS) if sum(step) > 1]


def metric(time_squared):
    return sp.diag(-time_squared, SPATIAL_METRIC)


def positions(order):
    nodes = [tuple([0]*4)]
    for axis in order:
        node = list(nodes[-1])
        node[axis] += 1
        nodes.append(tuple(node))
    return nodes


def squared_edge_to_gram(n, edges):
    return [
        sp.Matrix(n, n, lambda i, j:
                  sp.Rational(((0, i+1) == edge) + ((0, j+1) == edge)
                              - (tuple(sorted((i+1, j+1))) == edge), 2))
        for edge in edges
    ]


@lru_cache(maxsize=16)
def simplex_hessian(time_position, time_squared):
    """Return the local Hessian with the common factor sqrt(det G4)/4 removed."""
    order = [1, 2, 3]
    order.insert(time_position, 0)
    nodes = positions(order)
    vectors = sp.Matrix(nodes[1:]).T
    background = metric(time_squared)
    gram = vectors.T*background*vectors
    inverse = gram.inv()
    barycentric = (-sp.ones(1, 4)).col_join(sp.eye(4))
    Q = barycentric*inverse*barycentric.T
    inverse_barycentric = barycentric*inverse
    dQ = [-inverse_barycentric*ds*inverse_barycentric.T
          for ds in squared_edge_to_gram(4, EDGES)]
    hessian = sp.zeros(10)
    for a, b in EDGES:
        i, j, k = (idx for idx in range(5) if idx not in (a, b))
        t = sp.Matrix([[nodes[j][l]-nodes[i][l], nodes[k][l]-nodes[i][l]]
                       for l in range(4)])
        triangle = t.T*background*t
        assert sp.cancel(triangle.det() - gram.det()*(Q[a, a]*Q[b, b]-Q[a, b]**2)) == 0
        area_gradient = sp.zeros(10, 1)
        for edge, ds in zip(((i, j), (i, k), (j, k)),
                            squared_edge_to_gram(2, ((0, 1), (0, 2), (1, 2)))):
            area_gradient[EDGE_INDEX[edge]] = sp.trace(triangle.inv()*ds)
        angle_gradient = sp.Matrix([dq[a, b] - Q[a, b] *
                                    (dq[a, a]/Q[a, a]+dq[b, b]/Q[b, b])/2 for dq in dQ])
        hessian -= area_gradient*angle_gradient.T
    if time_squared.free_symbols:
        hessian = hessian.applyfunc(sp.cancel)
    assert hessian == hessian.T
    return hessian


def lattice_coefficients(time_squared):
    time_squared = sp.sympify(time_squared)
    result = defaultdict(lambda: sp.zeros(15))
    for order in permutations(range(4)):
        nodes = positions(order)
        hessian = simplex_hessian(order.index(0), time_squared)
        directions = [STEP_INDEX[tuple(y-x for x, y in zip(nodes[i], nodes[j]))]
                      for i, j in EDGES]
        for i, (a, _) in enumerate(EDGES):
            for j, (b, _) in enumerate(EDGES):
                shift = tuple(y-x for x, y in zip(nodes[a], nodes[b]))
                result[shift][directions[i], directions[j]] += hessian[i, j]
    result = {k: v for k, v in result.items() if not v.is_zero_matrix}
    for shift, matrix in result.items():
        assert matrix.T == result[tuple(-x for x in shift)]
    return result


def symbol(coefficients, z):
    z = tuple(map(sp.sympify, z))
    return sum((sp.prod(value**s for value, s in zip(z, shift))*matrix
                for shift, matrix in coefficients.items()), sp.zeros(15))


def gauge(z, time_squared):
    z = tuple(map(sp.sympify, z))
    return sp.Matrix.vstack(*(
        2*(sp.prod(value**s for value, s in zip(z, step))-1)*sp.Matrix([step])*metric(time_squared)
        for step in STEPS))


def check_exact_gauge(coefficients, time_squared):
    # Laurent coefficient identity, valid for every temporal and spatial phase.
    products = defaultdict(lambda: sp.zeros(15, 4))
    tangents = 2*sp.Matrix(STEPS)*metric(time_squared)
    for offset, block in coefficients.items():
        for edge, step in enumerate(STEPS):
            vector = block[:, edge]*tangents[edge, :]
            products[tuple(a+b for a, b in zip(offset, step))] += vector
            products[offset] -= vector
    assert all(product.is_zero_matrix for product in products.values())


def temporal_blocks(coefficients, spatial):
    values = {i: sp.zeros(11) for i in (-1, 0, 1)}
    for shift, matrix in coefficients.items():
        values[shift[0]] += sp.prod(v**s for v, s in zip(spatial, shift[1:])) * matrix.extract(KEEP, KEEP)
    return [values[i].applyfunc(sp.expand) for i in (-1, 0, 1)]


def determinant_polynomial(blocks, t):
    minus, middle, plus = blocks
    samples = []
    for value in range(2*middle.rows+1):
        matrix = DomainMatrix.from_Matrix(minus+value*middle+value**2*plus, extension=sp.I)
        det = matrix.domain.to_sympy(matrix.det())
        assert det.is_real
        samples.append((value, det))
    return sp.Poly(sp.interpolate(samples, t), t)


def metric_compatibility_row(spatial):
    """Single-cell FCC strain constraint, centered on the spatial body diagonal."""
    row = []
    for step in STEPS:
        remaining = [q for q, include in zip(spatial, step[1:]) if not include]
        if step[0]:
            row.append(0)
        elif len(remaining) == 2:
            row.append(sum(remaining)/2)
        elif remaining:
            row.append(-(1+remaining[0])/2)
        else:
            row.append(1)
    return sp.Matrix([row])


def constrained_blocks(coefficients, q, time_squared):
    row = metric_compatibility_row(q)
    basis = sp.Matrix.hstack(*row[:, KEEP].nullspace())
    assert basis.cols == 10
    H1 = symbol(coefficients, (1, *q)).applyfunc(sp.expand)
    augmented = H1.row_join(row.conjugate().T).col_join(row.row_join(sp.zeros(1)))
    assert DomainMatrix.from_Matrix(augmented, extension=sp.I).rank() == 12
    assert (row*gauge((1, *q), time_squared)).applyfunc(sp.expand).is_zero_matrix
    return [(basis.conjugate().T*A*basis).applyfunc(sp.expand)
            for A in temporal_blocks(coefficients, q)]


def pole_certificate(coefficients):
    q = (399+40*sp.I)/401
    full_at_one = symbol(coefficients, (1, q, q, q)).applyfunc(sp.expand)
    assert DomainMatrix.from_Matrix(full_at_one, extension=sp.I).rank() == 11
    blocks = temporal_blocks(coefficients, (q, q, q))
    t = sp.symbols("t")
    polynomial = determinant_polynomial(blocks, t)
    grow = sp.Poly(1740992427*t**2-9798165529*t+1740992427, t)
    wave = sp.Poly(193443603*t**2-350626381*t+193443603, t)
    expected = sp.Poly(t**7*(t-1)**2, t)*grow*wave**2
    assert polynomial.monic() == expected.monic()
    assert grow.eval(5) < 0 < grow.eval(6)
    assert wave.discriminant() < 0

    # The swap-odd sector of the subset representation contains only the S3
    # standard representation. A root here therefore has two polarizations.
    steps = [STEPS[i] for i in KEEP]
    swap = [steps.index((s[0], s[2], s[1], s[3])) for s in steps]
    odd = sp.Matrix.hstack(*(sp.eye(11)[:, i]-sp.eye(11)[:, j]
                             for i, j in enumerate(swap) if i < j))
    odd_polynomial = determinant_polynomial([odd.T*block*odd for block in blocks], t)
    assert odd_polynomial.rem(wave).is_zero and not odd_polynomial.rem(grow).is_zero
    constrained = determinant_polynomial(constrained_blocks(coefficients, (q, q, q), 25), t)
    assert constrained.monic() == (sp.Poly(t**7*(t-1)**2, t)*wave**2).monic()

    minus, middle, plus = (np.array(x, dtype=complex) for x in blocks)
    positive = complex((350626381+sp.sqrt(wave.discriminant()))/(2*193443603))
    eigenvalues, eigenvectors = np.linalg.eigh(minus/positive+middle+plus*positive)
    near_zero = abs(eigenvalues) < 1e-10
    assert sum(near_zero) == 2
    on_shell = eigenvectors[:, near_zero]
    phase_derivative = 1j*(plus*positive-minus/positive)
    slopes = np.linalg.eigvalsh(on_shell.conj().T@phase_derivative@on_shell)
    assert min(slopes) > 0
    growth = float((9798165529+sp.sqrt(grow.discriminant()))/(2*1740992427))
    return {"spatial_character": "(399+40*i)/401 along all three primitive axes",
            "determinant_up_to_nonzero_constant": str(expected.as_expr().factor()),
            "stationary_character_true_quotient_nullity": 0,
            "wave_kernel_dimension": 2, "wave_phase_radians": float(np.angle(positive)),
            "wave_residue_slopes_same_sign": [float(x) for x in slopes],
            "growing_mode_kernel_dimension": 1, "growing_multiplier": growth,
            "reciprocal_decaying_multiplier": 1/growth,
            "constrained_determinant_up_to_nonzero_constant": str(sp.factor(constrained.monic().as_expr()))}


def repaired_band_controls():
    z = sp.symbols("z1:4")
    t, x = sp.symbols("t x")
    row = metric_compatibility_row(z)
    assert (row*gauge((t, *z), 25)).applyfunc(sp.expand).is_zero_matrix
    q = ((-3+4*sp.I)/5, -sp.I, (3+4*sp.I)/5)
    results = []
    fixtures = (
        (sp.Rational(1, 4), (619200, 12512400, -11178797), ((-22, -2), (0, 1))),
        (sp.Rational(1, 64), (158515200, -394233600, 486521203), ((0, 1), (1, 2))),
    )
    for u, (a, b, c), intervals in fixtures:
        coefficients = lattice_coefficients(u)
        poly = determinant_polynomial(constrained_blocks(coefficients, q, u), t)
        band = sp.Poly(a*t**4+b*t**3+c*t**2+b*t+a, t)
        assert poly.monic() == (sp.Poly(t**7*(t-1)**2, t)*band).monic()
        reduced = sp.Poly(a*x**2+b*x+c-2*a, x)
        for lo, hi in intervals:
            assert reduced.eval(lo)*reduced.eval(hi) < 0
        results.append({"time_squared": str(u), "reduced_band_polynomial": str(reduced.as_expr()),
                        "t_plus_inverse_root_intervals": intervals,
                        "unit_circle_root_count": 2*sum(lo >= -2 and hi <= 2 for lo, hi in intervals)})
    return {"constraint_annihilates_all_vertex_displacement_symbols": True,
            "spatial_character": ["(-3+4*i)/5", "-i", "(3+4*i)/5"], "band_checks": results}


def time_step_controls():
    phases = (0.02, 0.05)
    records = []
    eye, zero = np.eye(11), np.zeros((11, 11))
    for time_squared in (sp.Rational(1, 4), sp.Rational(1, 2), sp.Integer(25)):
        coefficients = lattice_coefficients(time_squared)
        for phase in phases:
            q = np.exp(1j*phase)
            minus = np.zeros((11,11), dtype=complex)
            middle, plus = minus.copy(), minus.copy()
            blocks = {-1: minus, 0: middle, 1: plus}
            for shift, matrix in coefficients.items():
                blocks[shift[0]] += q**sum(shift[1:])*np.array(matrix.extract(KEEP,KEEP), dtype=float)
            roots = eig(np.block([[zero, eye], [-minus, -middle]]),
                        np.block([[eye, zero], [zero, plus]]), right=False)
            growing = [root for root in roots if np.isfinite(root) and root.real > 1.01 and abs(root.imag) < 1e-7]
            waves = [root for root in roots if abs(abs(root)-1) < 1e-7 and root.imag > 1e-4]
            assert len(waves) == 2 and len(growing) == 1
            expected_phase = float(sp.sqrt(time_squared))*phase*np.sqrt(3)/2
            records.append({"time_squared": str(time_squared), "spatial_phase": phase,
                            "wave_to_continuum_phase_ratios": [float(np.angle(root)/expected_phase) for root in waves],
                            "exponential_growth_rate": float(np.log(growing[0].real)/sp.sqrt(time_squared))})
    return records


def homogeneous_certificate():
    u, t = sp.symbols("u t")
    coefficients = lattice_coefficients(u)
    # At spatial character one the time edge and the three time+single-spatial
    # edges fix gauge for t != 1; the pure spatial singletons do not.
    steps = [step for step in STEPS if not step[0] or sum(step)>2]
    remove = sp.Matrix([step for step in STEPS if step not in steps])
    assert remove.det() != 0
    keep = [STEP_INDEX[step] for step in steps]
    orbit_keys = sorted({(step[0], sum(step[1:])) for step in steps})
    scalar = sp.Matrix([[int((step[0], sum(step[1:])) == key) for key in orbit_keys] for step in steps])
    polynomial = sum((t**(shift[0]+1)*block.extract(keep,keep)
                      for shift, block in coefficients.items()), sp.zeros(11))
    block = (scalar.T*polynomial*scalar).applyfunc(sp.cancel)
    det = sp.factor(block.det(method="domain-ge"))
    expected = 81*t**2*(t-1)**4*(27*t**2-(54+4*u)*t+27)/(128*u**5)
    assert sp.cancel(det-expected) == 0

    # A homogeneous metric has no independent spatial body-diagonal strain.
    # This is a diagnostic restriction at q=1, not a proposed general gauge law.
    affine = sp.Matrix([[3, -3, 1, 0, 0]])
    embedding = sp.Matrix.hstack(*affine.nullspace())
    restricted = sp.factor((embedding.T*block*embedding).det(method="domain-ge"))
    assert sp.cancel(restricted - 9*t**2*(t-1)**4/(16*u**4)) == 0
    return {"scalar_determinant": str(det), "affine_metric_restricted_determinant": str(restricted),
            "continuous_time_growth_rate_at_fixed_spatial_spacing": "2/sqrt(27)"}


def build():
    time_squared = sp.Integer(25)
    coefficients = lattice_coefficients(time_squared)
    check_exact_gauge(coefficients, time_squared)
    off_shell = []
    for values in ((2, 3, 5, 7), (3, -1, -1, -1), (4, -2, 3, 2)):
        z = tuple(map(sp.Integer, values))
        k = symbol(coefficients, z)
        assert k*gauge(z, time_squared) == sp.zeros(15, 4)
        rank = k.rank()
        assert rank == 11
        off_shell.append({"z": values, "rank": rank})
    return {"status": "PASS", "time_squared": 25, "edge_directions": len(STEPS),
            "simplex_count_per_cell": 24, "nonzero_laurent_shifts": len(coefficients),
            "exact_vertex_displacement_identity": True, "off_shell": off_shell,
            "exact_pole_certificate": pole_certificate(coefficients),
            "numerical_time_step_controls": time_step_controls(),
            "exact_homogeneous_certificate": homogeneous_certificate(),
            "exact_constrained_band_checks": repaired_band_controls()}


if __name__ == "__main__":
    print(json.dumps(build(), indent=2))
