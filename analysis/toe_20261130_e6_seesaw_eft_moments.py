"""Match the dimension-six and dimension-seven sterile exchange moments."""
import json

import sympy as sp

from toe_20261130_e6_rotated_seesaw import paired_vacuum


def restricted_moments(Y, F, a, b, q):
    J = F.inv() * Y
    R = q*J
    G = sp.eye(Y.rows) + R.T*R
    Dn, Ds = Y, -R.T*Y
    moments = {
        d: Dn*(a*F).inv()**(d-4)*Dn.T + Ds*(b*F).inv()**(d-4)*Ds.T
        for d in (5, 6, 7, 8)
    }
    V = sp.Matrix.hstack(*moments[5].nullspace())
    metric = V.T*G*V
    z = sp.simplify(sp.trace(V.T*J*V)/sp.trace(V.T*V))
    assert (J*V - z*V).applyfunc(sp.simplify).is_zero_matrix
    assert sp.simplify((q*z)**2 + b/a) == 0
    strength = (a**-2 + (q*z)**2*b**-2)*z**2/(1+(q*z)**2)
    C6, C7 = moments[6], moments[7]
    assert (V.T*C6*V - strength*metric).applyfunc(sp.simplify).is_zero_matrix
    prediction = strength*(1+(q*z)**2)*(1/a+1/b)*V.T*F.inv()*V
    assert (V.T*C7*V - prediction).applyfunc(sp.simplify).is_zero_matrix
    eta = (1/a**2 + 1/(a*b) + 1/b**2)
    assert (V.T*moments[8]*V
            - strength*(1+(q*z)**2)*eta*V.T*F.inv()**2*V).applyfunc(sp.simplify).is_zero_matrix
    transition_rank = (C6*V - strength*G*V).applyfunc(sp.simplify).rank()
    assert transition_rank == (J.T*V-z*V).applyfunc(sp.simplify).rank()
    return moments, metric, V, sp.simplify(strength), transition_rank


def rational_controls():
    a, b, q = sp.Integer(-4), sp.Integer(1), sp.Integer(1)
    base_Y, base_F = sp.diag(1, 2, 3), sp.diag(2, 4, 9)
    bases = (sp.eye(3), sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]]))
    results = []
    for basis in bases:
        Y, F = basis.T*base_Y*basis, basis.T*base_F*basis
        moments, metric, V, strength, leakage = restricted_moments(Y, F, a, b, q)
        K7 = V.T*moments[7]*V
        assert moments[5].rank() == 1 and V.cols == 2 and K7.rank() == 2
        assert strength == sp.Rational(1, 16)
        assert leakage == (0 if basis == sp.eye(3) else 1)
        excess = V.T*moments[8]*V - sp.Rational(13, 9)*K7*(strength*metric).inv()*K7
        assert excess.is_positive_semidefinite and excess.rank() == leakage

        # Certified rational envelope for the eigenvalues of F.
        for matrix in (F-sp.eye(3)/2, 20*sp.eye(3)-F):
            assert all(matrix[:i, :i].det() > 0 for i in range(1, 4))
        factor = strength*(1/a+1/b)
        for matrix in (K7-factor*metric/20, 2*factor*metric-K7):
            assert matrix[0, 0] > 0 and matrix.det() > 0
        results.append({"family_matrices_commute": Y*F == F*Y,
                        "dimension_five_rank": moments[5].rank(),
                        "dimension_seven_rank_on_kernel": K7.rank(),
                        "dimension_eight_excess_rank": excess.rank(),
                        "dimension_six_transition_rank_out_of_kernel": leakage})
    return results


def paired_vev_control():
    c, (a, _, b, f4, _) = paired_vacuum(-1)
    a, b = sp.Integer(a), sp.Integer(b)
    q = sp.simplify(c/(-3*f4/(2*sp.sqrt(15))))
    Y = sp.Matrix([[2, 1, 0], [1, 3, 1], [0, 1, 4]])
    F = 6*sp.sqrt(5)*Y
    moments, metric, V, strength, leakage = restricted_moments(Y, F, a, b, q)
    assert V == sp.eye(3) and moments[5].is_zero_matrix and leakage == 0
    assert metric == sp.Rational(4, 3)*sp.eye(3)
    assert strength == sp.Rational(1, 540)
    normalized = (metric.inv()*moments[7]).applyfunc(sp.simplify)
    assert (normalized - Y.inv()/(4860*sp.sqrt(5))).applyfunc(sp.simplify).is_zero_matrix
    C8 = (metric.inv()*moments[8]).applyfunc(sp.simplify)
    assert (C8 - sp.Rational(7, 4)*normalized**2/strength).applyfunc(sp.simplify).is_zero_matrix

    # One-family pole exchange in the nonzero SU(2)-singlet routing, in
    # reference-mass units. Its first coefficient agrees with the local operator.
    y, s = sp.symbols("Y s", positive=True)
    mass_N, mass_S = a*6*sp.sqrt(5)*y, b*6*sp.sqrt(5)*y
    residue = -y/(24*sp.sqrt(5))
    amplitude = residue/(1-s/mass_N**2) - residue/(1-s/mass_S**2)
    assert amplitude.subs(s, 0) == 0
    assert sp.simplify(sp.diff(amplitude, s).subs(s, 0) - 1/(4860*sp.sqrt(5)*y)) == 0
    return {"dimension_five_rank": 0, "dimension_six_canonical_coefficient": str(strength),
            "dimension_seven_canonical_Y_inverse_coefficient": "1/(4860*sqrt(5))",
            "dimension_eight_to_dimension_seven_squared_over_six_ratio": "7/4",
            "one_family_minkowski_slope": str(sp.simplify(sp.diff(amplitude, s).subs(s, 0)))}


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "partial_cancellation": rational_controls(),
                      "paired_vacuum_complete_cancellation": paired_vev_control()}, indent=2))
