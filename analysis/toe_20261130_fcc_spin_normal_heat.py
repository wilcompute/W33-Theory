"""Replay normal-space spin transfer tests on the curvature-minus-one hyperboloid."""
from itertools import combinations
import json
from math import factorial

import numpy as np
from scipy.integrate import quad
from scipy.linalg import block_diag, expm
import sympy as sp

from toe_20261130_fcc_helicity_bianchi_gluing import STF, boost, standard_boost


ETA = np.diag([-1, 1, 1, 1])
BASIS = np.array([np.asarray(x, dtype=float) / np.linalg.norm(np.asarray(x, dtype=float)) for x in STF])


def normal(space):
    return np.r_[np.sqrt(1 + np.dot(space, space)), space]


def frames(normals):
    return [np.asarray(standard_boost(sp.Matrix(n)), dtype=float)[:, 1:] for n in normals]


def transport(target, source, target_frame, source_frame):
    shifted = source_frame + np.outer(target + source, target @ ETA @ source_frame) / (1 - target @ ETA @ source)
    rotation = target_frame.T @ ETA @ shifted
    np.testing.assert_allclose(rotation.T @ rotation, np.eye(3), atol=2e-14)
    return rotation


def spin(rotation):
    return np.einsum('aij,ik,bkl,jl->ab', BASIS, rotation, BASIS, rotation)


def triangle(time, radius):
    spatial = [[np.sinh(radius) * np.cos(a), np.sinh(radius) * np.sin(a), 0]
               for a in 2 * np.pi * np.arange(3) / 3]
    points = [normal(x) for x in spatial]
    local = frames(points)
    distance = np.arccosh(1 + 1.5 * np.sinh(radius)**2)
    area = np.pi - 3 * np.arccos(np.cosh(distance) / (1 + np.cosh(distance)))
    modulus = distance / np.sinh(distance) * np.exp(-distance**2 / (4 * time))
    dressed = np.eye(15)
    for i, j in combinations(range(3), 2):
        u = spin(transport(points[i], points[j], local[i], local[j]))
        dressed[5*i:5*i+5, 5*j:5*j+5] = modulus * u
        dressed[5*j:5*j+5, 5*i:5*i+5] = modulus * u.T
    eigenvalues = np.linalg.eigvalsh(dressed)
    predicted = sorted(1 + 2 * modulus * np.cos((m*area + 2*k*np.pi)/3)
                       for m in range(-2, 3) for k in range(3))
    np.testing.assert_allclose(eigenvalues, predicted, atol=2e-14)
    return {"time": time, "circumradius": radius, "side": float(distance),
            "minimum_eigenvalue": float(eigenvalues[0]),
            "minimum_eigenvalue_over_side_squared": float(eigenvalues[0] / distance**2),
            "limiting_squared_side_coefficient": 1/6 + 1/(4*time) - 1/2}


def graph_generator(points, edges):
    local = frames(points)
    derivative = np.zeros((5*len(edges), 5*len(points)))
    for k, (i, j) in enumerate(edges):
        u = spin(transport(points[i], points[j], local[i], local[j]))
        distance = np.arccosh(-points[i] @ ETA @ points[j])
        scale = np.exp(-distance**2 / 2)
        derivative[5*k:5*k+5, 5*i:5*i+5] = scale * np.eye(5)
        derivative[5*k:5*k+5, 5*j:5*j+5] = -scale * u
    return derivative.T @ derivative


def two_loop_graph():
    points = [normal(p) for p in [(0, 0, 0), (.7, 0, 0), (0, .8, 0), (0, 0, .9)]]
    edges = [(0, 1), (1, 2), (0, 2), (1, 3), (0, 3)]
    loop_one = graph_generator(points[:3], edges[:3])
    generator = graph_generator(points, edges)
    local = frames(points)
    lorentz = np.asarray(boost(2, .27) * boost(3, -.35), dtype=float)
    moved = [lorentz @ n for n in points]
    gauge = block_diag(*(spin(f.T @ ETA @ lorentz @ e) for f, e in zip(frames(moved), local)))
    heat = expm(-.95 * generator)
    residual = np.max(np.abs(expm(-.95 * graph_generator(moved, edges)) - gauge @ heat @ gauge.T))
    gluing = np.max(np.abs(heat - expm(-.35 * generator) @ expm(-.60 * generator)))
    base_min = np.linalg.eigvalsh(loop_one)[0]
    gap = np.linalg.eigvalsh(generator)[0]
    assert abs(base_min) < 1e-13 and gap > 1e-4
    assert np.linalg.eigvalsh(heat)[0] > 0 and max(residual, gluing) < 3e-14
    return {"one_loop_minimum_energy": float(base_min), "two_loop_minimum_energy": float(gap),
            "lorentz_covariance_residual": float(residual), "gluing_residual": float(gluing)}


def diagonal_trace():
    branches = [(m, 7-m*m) for m in range(-2, 3)]
    coefficients = []
    for k in range(4):
        coefficients.append(sum((-energy)**k * (1 if not k else 1-2*m*m*k/energy)
                                / factorial(k) for m, energy in branches))
    np.testing.assert_allclose(coefficients[:3], [5, -5, -2.5])
    rows = []
    for time in [.05, .25, .75, 1.5, 3.0]:
        sectors = [(1 + 2*m*m*time)*np.exp(-time*energy) for m, energy in branches]
        analytic = sum(sectors) / (4*np.pi*time)**1.5
        integral = sum(quad(lambda p: (p*p + m*m)*np.exp(-time*(p*p+energy)), 0, np.inf)[0]
                       for m, energy in branches) / (2*np.pi**2)
        np.testing.assert_allclose(analytic, integral, atol=1e-13, rtol=1e-10)
        rows.append({"time": time, "trace_density": float(analytic),
                     "transverse_traceless_fraction": float((sectors[0]+sectors[-1])/sum(sectors))})
    return {"branch_thresholds": dict(branches), "rescaled_short_time_coefficients": coefficients,
            "sample_times": rows}


def landau_lift():
    x, y, r = sp.symbols('x y r', real=True)
    i = sp.I
    u = sp.Matrix([1, i, 0])
    rotation = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
    axes = sp.eye(3)
    bend = [axes[:, a]*axes[:, 2].T - axes[:, 2]*axes[:, a].T for a in range(2)]

    def d_x(tensor):
        return y*tensor.diff(x) + rotation*tensor - tensor*rotation

    def d_y(tensor):
        return y*tensor.diff(y)

    def zero(tensor):
        return tensor.applyfunc(sp.simplify) == sp.zeros(3)

    for f in [1, x+i*y, (x+i*y+i)**-4]:
        tensor = y*y*f*u*u.T
        intrinsic = -d_x(d_x(tensor)) - d_y(d_y(tensor)) + d_y(tensor)
        cross = sum((j*dt-dt*j for j, dt in zip(bend, (d_x(tensor), d_y(tensor)))), sp.zeros(3))
        bend_squared = -sum((j*(j*tensor-tensor*j)-(j*tensor-tensor*j)*j for j in bend), sp.zeros(3))
        assert zero(intrinsic-2*tensor) and zero(cross) and zero(bend_squared-2*tensor)
    radial = sp.Function('g')(r)
    unweighted = radial / sp.cosh(r)
    transformed = sp.cosh(r)*(-unweighted.diff(r, 2)-2*sp.tanh(r)*unweighted.diff(r)+2*unweighted)
    assert sp.simplify(transformed + radial.diff(r, 2)-3*radial) == 0

    rows = []
    for width in [.2, .5, 1.0, 2.0]:
        average = quad(lambda s: np.cos(np.pi*s/2)**2/np.cosh(width*s)**2, -1, 1)[0]
        rows.append({"half_width": width, "average_sech_squared": average,
                     "exact_lift_lowest_dirichlet_level": float(3+(np.pi/(2*width))**2),
                     "compressed_charge_one_shift_from_intrinsic_level": 4*(1-average)})
    return {"holomorphic_profiles_checked": 3, "plane_landau_eigenvalue": 2,
            "lifted_radial_operator": "-d²/dr² + 3", "dirichlet_slab": rows}


if __name__ == '__main__':
    triangles = [triangle(t, r) for t in [.6, .75, .8, 2] for r in [.015, .06, .2]]
    assert all(row["minimum_eigenvalue"] > 0 for row in triangles[:6])
    assert triangles[6]["minimum_eigenvalue"] < 0 and triangles[-1]["minimum_eigenvalue"] < 0
    print(json.dumps({"status": "PASS", "scalar_dressing_triangles": triangles,
                      "finite_connection_graph": two_loop_graph(), "continuum_trace": diagonal_trace(),
                      "landau_lift": landau_lift()}, indent=2))
