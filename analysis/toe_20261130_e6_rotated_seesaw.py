"""Replay the paired E6 Higgs branch and the projected type-I seesaw."""
import json

import sympy as sp

from toe_20261130_native_e6_majorana_rank import check_native_cubic


def paired_vacuum(cubic_coupling):
    """Bajc–Susič singlet invariants, with paired real couplings and VEVs."""
    c1, c2, d1, d2 = sp.symbols("c1 c2 d1 d2")
    e = sp.symbols("e1:6")
    f = sp.symbols("f1:6")
    variables = (c1, c2, d1, d2, *e, *f)

    def cube(v):
        v1, v2, v3, v4, v5 = v
        return 3 * (v3 * v4**2 + v1 * v5**2 - sp.sqrt(2) * v2 * v4 * v5)

    def mixed(a, b, v):
        return b**2 * v[0] + sp.sqrt(2) * a * b * v[1] + a**2 * v[2]

    w = (6 * (c1*d1 + c2*d2 + sum(x*y for x, y in zip(e, f)))
         + cubic_coupling * (cube(e) + cube(f))
         + mixed(c1, c2, f) + mixed(d1, d2, e))
    vevs = (0, 3*sp.sqrt(2), 0, 3*sp.sqrt(2),
            -3, 0, -cubic_coupling, sp.sqrt(2), 0,
            -3, 0, -cubic_coupling, sp.sqrt(2), 0)
    substitution = dict(zip(variables, vevs))
    assert all(sp.diff(w, var).subs(substitution) == 0 for var in variables)
    hessian = sp.hessian(w, variables).subs(substitution)
    assert hessian.rank() == 10
    return vevs[1], vevs[9:]


def compare_full_neutral(c, f, Y, F, expected_rank):
    """In the (N,S,Hd,Hu,L) basis, compare direct and projected elimination."""
    f1, _, f3, f4, _ = f
    b = -3*f4/(2*sp.sqrt(15))
    A, B = c*Y, b*F
    u = sp.Rational(1, 100)
    U, O = u*Y, sp.zeros(Y.rows)
    full = sp.BlockMatrix([[f1*F, O, O, O, U], [O, f3*F, U, O, O],
                           [O, U, O, B, O], [O, O, B, O, A],
                           [U, O, O, A, O]]).as_explicit()
    boundary = 4*Y.rows
    heavy = full[:boundary, :boundary]
    mixed = full[:boundary, boundary:]
    direct = (-mixed.T * heavy.inv() * mixed).applyfunc(sp.simplify)

    R = (B.inv()*A).applyfunc(sp.simplify)
    C = Y * F.inv() * Y
    projected = -u**2*(C/f1 + R.T*C*R/f3)
    polynomial = -u**2*C*(sp.eye(Y.rows)/f1 + R**2/f3)
    assert (direct - projected).applyfunc(sp.simplify).is_zero_matrix
    assert (direct - polynomial).applyfunc(sp.simplify).is_zero_matrix
    assert direct.rank() == expected_rank
    assert heavy.rank() == boundary and full.rank() == boundary + expected_rank

    null_vectors = direct.nullspace()
    fractions = []
    for vector in null_vectors:
        sterile_and_doublet = -heavy.inv()*mixed*vector
        assert (full * sterile_and_doublet.col_join(vector)).applyfunc(sp.simplify).is_zero_matrix
        # A vanishing mass does not cancel the heavy admixture in its zero mode.
        assert any(sterile_and_doublet[:Y.rows])
        ratio = sp.simplify((R*vector).dot(R*vector) / vector.dot(vector))
        assert ratio == -sp.Rational(f3, f1)
        color_R = (sp.sqrt(15)/f4) * F.inv()*A
        color_ratio = sp.simplify((color_R*vector).dot(color_R*vector) / vector.dot(vector))
        assert color_ratio == sp.Rational(9, 4)*ratio
        fractions.append((str(ratio/(1+ratio)), str(color_ratio/(1+color_ratio))))
    return {"sterile_rank": 2*F.rank(), "heavy_rank": boundary,
            "active_rank": expected_rank, "full_nullity": len(null_vectors),
            "massless_directions_have_sterile_admixture": len(null_vectors),
            "doublet_and_down_color_vectorlike_fractions": fractions}


def build():
    neutral_terms = check_native_cubic()
    c, f = paired_vacuum(-1)
    _, same_sign = paired_vacuum(1)
    basis = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    Y = basis.T * sp.diag(1, 2, 3) * basis
    rows = []
    for nullity in range(4):
        scale = [1]*nullity + [2+i for i in range(3-nullity)]
        F = 6*sp.sqrt(5) * basis.T * sp.diag(*(d*k for d, k in zip((1, 2, 3), scale))) * basis
        row = compare_full_neutral(c, f, Y, F, 3-nullity)
        row["family_matrices_commute"] = Y*F == F*Y
        rows.append(row)
    control = compare_full_neutral(c, same_sign, Y, 6*sp.sqrt(5)*Y, 3)
    t = sp.symbols("t", positive=True)
    f1, _, f3, f4, _ = f
    B = -3*f4/(2*sp.sqrt(15)) * (6*sp.sqrt(5)*t)
    R = sp.simplify(c/B)
    mass_over_u_squared = -(1/f1 + R**2/f3) / ((1 + R**2)*6*sp.sqrt(5)*t)
    assert mass_over_u_squared.subs(t, 1) == 0
    slope = sp.simplify(sp.diff(mass_over_u_squared, t).subs(t, 1))
    assert slope == sp.sqrt(5)/60
    return {
        "status": "PASS",
        "native_neutral_terms": neutral_terms,
        "paired_vacua": {"exact_singlet_F_terms": 14, "singlet_hessian_rank": 10,
                         "D_flat_by_conjugate_pairing": True, "f1": "-3",
                         "f3_opposite_sign_case": "1", "f4": "sqrt(2)", "c2": "3*sqrt(2)"},
        "opposite_sign_cases": rows,
        "same_sign_control": control,
        "one_family_canonical_mass_over_u_squared_detuning_slope": str(slope),
    }


if __name__ == "__main__":
    print(json.dumps(build(), indent=2))
