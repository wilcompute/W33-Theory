"""Exact spatial-cell closure and the Nyquist pole of the FCC Regge repair."""
from collections import defaultdict
from itertools import combinations, permutations, product
import json

import numpy as np
from scipy.linalg import null_space, qr
import sympy as sp
from sympy.polys.matrices import DomainMatrix

from toe_20261130_fcc_lorentzian_regge import (
    SPATIAL_METRIC, STEPS, STEP_INDEX, gauge, lattice_coefficients,
    metric_compatibility_row, squared_edge_to_gram,
)


def cell_closure():
    edges = tuple(combinations(range(4), 2))
    barycentric = (-sp.ones(1, 3)).col_join(sp.eye(3))
    gradient = defaultdict(lambda: sp.S.Zero)
    for permutation in permutations(range(3)):
        nodes = [(0, 0, 0)]
        for axis in permutation:
            node = list(nodes[-1])
            node[axis] += 1
            nodes.append(tuple(node))
        frame = sp.Matrix(nodes[1:]).T
        inverse_barycentric = barycentric*(frame.T*SPATIAL_METRIC*frame).inv()
        Q = inverse_barycentric*barycentric.T
        assert Q[1,1]*Q[2,2]-Q[1,2]**2 == 3
        for (a,b), dG in zip(edges, squared_edge_to_gram(3, edges)):
            dQ = -inverse_barycentric*dG*inverse_barycentric.T
            numerator = dQ[1,2] - Q[1,2]*(dQ[1,1]/Q[1,1]+dQ[2,2]/Q[2,2])/2
            gradient[nodes[a], nodes[b]] -= numerator

    corners = list(product(range(2), repeat=3))
    displacement = sp.zeros(len(gradient), 3*len(corners))
    q = sp.symbols("q1:4")
    four_dimensional_row = sp.zeros(1, 15)
    for row, ((a, b), weight) in enumerate(gradient.items()):
        vector = tuple(y-x for x,y in zip(a,b))
        tangent = 2*sp.Matrix([vector])*SPATIAL_METRIC
        i, j = 3*corners.index(a), 3*corners.index(b)
        displacement[row, i:i+3], displacement[row, j:j+3] = -tangent, tangent
        four_dimensional_row[STEP_INDEX[(0, *vector)]] += weight*sp.prod(z**s for z,s in zip(q,a))
    assert len(gradient) == 19 and displacement.rank() == 18
    assert (sp.Matrix([list(gradient.values())])*displacement).is_zero_matrix
    assert (four_dimensional_row+3*metric_compatibility_row(q)).applyfunc(sp.expand).is_zero_matrix

    # Move only corner (1,1,1) along a primitive axis. The exact edge lengths
    # still embed in flat space; the linear stress alone misses a quadratic term.
    h = sp.symbols("h")
    new_lengths = []
    for a,b in gradient:
        v = sp.Matrix([y-x for x,y in zip(a,b)])
        moved = v+sp.Matrix([h,0,0]) if b==(1,1,1) else v
        new_lengths.append((moved.T*SPATIAL_METRIC*moved - v.T*SPATIAL_METRIC*v)[0])
    linear_stress = sp.expand((-sp.Matrix([list(gradient.values())])*sp.Matrix(new_lengths)/3)[0])
    assert linear_stress == -h**2
    return {"cell_edge_count": len(gradient), "displacement_rank": displacement.rank(),
            "body_diagonal_deficit_derivative_in_units_of_C": "-sqrt(3)",
            "finite_flat_vertex_move_linear_constraint_residual": str(linear_stress)}


def nyquist_line():
    u, z, t = sp.symbols("u z t")
    coefficients = lattice_coefficients(u)
    omitted = ((1,0,0,0), (0,0,1,0), (0,0,0,1), (0,1,1,0))
    drop = {STEP_INDEX[s] for s in omitted}
    keep = [i for i in range(15) if i not in drop]
    g = gauge((t,1,z,1/z), u)
    assert sp.factor(g.extract(sorted(drop), range(4)).det()) != 0
    row = metric_compatibility_row((sp.S.One,z,1/z))[:,keep]
    diagonal = keep.index(STEP_INDEX[0,1,1,1])
    identity = sp.eye(len(keep))
    basis = sp.Matrix.hstack(*(identity[:, i]-row[i]*identity[:, diagonal]
                              for i in range(len(keep)) if i != diagonal))
    assert row*basis == sp.zeros(1,10)

    field = sp.QQ.frac_field(u,z,t)

    def domain(matrix):
        return DomainMatrix.from_Matrix(matrix).convert_to(field)

    symbol = DomainMatrix.zeros((11,11), field).to_dense()
    for shift, block in coefficients.items():
        phase = field.from_sympy(t**(shift[0]+1)*z**(shift[2]-shift[3]))
        symbol += domain(block.extract(keep,keep)).scalarmul(phase)
    projected = domain(basis.T.xreplace({z:1/z}))*symbol*domain(basis)
    c, lam = sp.symbols("c lambda")
    dispersion = (1+c)**2*lam**2 - 4*(1-c)*(4*c**2-5*c+9)*lam + 16*(1-c)**2*(5-c)
    substitution = {c:(z+1/z)/2, lam:(2-t-1/t)/u}
    expected = (-sp.Rational(27,2048)*t**9*(t-1)**2*(1-c)**3/u**8*dispersion).subs(substitution)
    assert projected.det() == field.from_sympy(sp.cancel(expected))
    discriminant = sp.factor(sp.discriminant(dispersion, lam))
    assert discriminant == 16*(c-1)**4*(16*c**2-4*c+61)
    finite = sp.solve(dispersion.subs(c,-1),lam)
    assert finite == [sp.Rational(8,3)]
    highest_root_scaled = 2*(1-c)*(4*c**2-5*c+9+(1-c)*sp.sqrt(16*c**2-4*c+61))
    cos_coefficient = sp.simplify(highest_root_scaled.subs(c,-1))
    assert cos_coefficient == 144

    steps = []
    for size in (16,32,64,128,256):
        delta = 2*np.pi/size
        cosine = -np.cos(delta)
        a = (1+cosine)**2
        b = 4*(1-cosine)*(4*cosine**2-5*cosine+9)
        largest = (b+4*(1-cosine)**2*np.sqrt(16*cosine**2-4*cosine+61))/(2*a)
        steps.append({"side": size, "necessary_time_step_upper_bound": 2/np.sqrt(largest)})
    return {"dispersion_polynomial": str(sp.factor(dispersion)),
            "discriminant": str(discriminant), "nyquist_surviving_lambda": str(finite[0]),
            "near_nyquist_diverging_lambda_coefficient": int(4*cos_coefficient),
            "even_torus_time_step_bounds": steps}


def grid_control():
    time_squared = sp.Rational(1,64)
    coefficients = lattice_coefficients(time_squared)
    shifts = np.array(list(coefficients))
    blocks = np.array([np.array(v,dtype=float) for v in coefficients.values()])
    steps = np.array(STEPS)
    spatial = [i for i,step in enumerate(STEPS) if not step[0]]
    time_edge = STEP_INDEX[1,0,0,0]
    xs = np.array([-2,0,1])
    inverse = np.linalg.inv(np.column_stack([xs**2,xs,np.ones(3)]))
    counts = dict(unit_circle=0, off_unit_circle=0, nearly_degenerate=0)
    greatest_fit_error = 0.0
    for indices in product(range(12),repeat=3):
        if not any(indices):
            continue
        k = np.array(indices)*np.pi/6
        q = np.exp(1j*k)
        spatial_gauge = (np.exp(1j*steps[spatial,1:]@k)-1)[:,None]*steps[spatial,1:]
        _, _, pivot = qr(spatial_gauge.T,pivoting=True)
        drop = {spatial[i] for i in pivot[:3]} | {time_edge}
        keep = [i for i in range(15) if i not in drop]
        row = np.array(metric_compatibility_row(q),dtype=complex)[:,keep]
        basis = null_space(row)
        vals = []
        for angle,x in zip((np.pi,np.pi/2,np.pi/3,2*np.pi/3),(-2,0,1,-1)):
            symbol = np.einsum("j,jab->ab",np.exp(1j*shifts@np.r_[angle,k]),blocks)
            restricted = basis.conj().T@symbol[np.ix_(keep,keep)]@basis
            vals.append(np.linalg.det(restricted).real/(x-2))
        scale = max(abs(v) for v in vals)
        poly = inverse@vals[:3]
        error = abs(np.polyval(poly,-1)-vals[3])/scale if scale else 0
        greatest_fit_error = max(greatest_fit_error,error)
        if scale == 0 or abs(poly[0]) < 1e-6*max(abs(poly)):
            counts["nearly_degenerate"] += 1
            continue
        roots = np.roots(poly)
        stable = all(abs(x.imag)<1e-7 and abs(x.real)<=2+1e-7 for x in roots)
        counts["unit_circle" if stable else "off_unit_circle"] += 1
    assert counts["off_unit_circle"] > 0 and counts["nearly_degenerate"] > 0
    assert greatest_fit_error < 1e-6
    return {"side": 12, "time_squared": str(time_squared), "maximum_relative_fit_error": greatest_fit_error,
            "character_counts": counts}


if __name__ == "__main__":
    print(json.dumps({"status":"PASS", "cell_closure":cell_closure(),
                      "nyquist_line":nyquist_line(), "numeric_grid_control":grid_control()}, indent=2))
