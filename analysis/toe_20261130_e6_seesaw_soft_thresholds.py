"""Exact threshold and soft-breaking checks for the rotated native E6 seesaw."""
import json
import math

import sympy as sp

from toe_20261130_e6_rotated_seesaw import paired_vacuum


def schur(matrix, keep):
    mix = matrix[:keep, keep:]
    return matrix[:keep, :keep] - mix * matrix[keep:, keep:].inv() * mix.T


def rank_replay():
    basis = sp.Matrix([[1, 1, 0], [0, 1, 1], [0, 0, 1]])
    Y = basis.T * sp.diag(1, 2, 3) * basis
    F = basis.T * sp.diag(2, 4, 9) * basis
    R = F.inv() * Y
    N, S = -4*F, F
    Dn, Ds = Y, -R.T*Y
    D, M = Dn.row_join(Ds), sp.diag(N, S)
    K = D * M.inv() * D.T
    kernel = sp.Matrix.hstack(*K.nullspace())
    assert K.rank() == 1 and kernel.cols == 2

    # The undecoupled sterile sources follow the same light-field normalization
    # as the operator that has already crossed its threshold.
    light = sp.Matrix([[2, 1, 0], [0, 1, 0], [1, 1, 1]])
    steriles = sp.BlockMatrix([[sp.eye(3), basis], [sp.zeros(3), 2*sp.eye(3)]]).as_explicit()
    rotated_D = light.T*D*steriles
    rotated_M = steriles.T*M*steriles
    full = sp.BlockMatrix([[sp.zeros(3), rotated_D], [rotated_D.T, rotated_M]]).as_explicit()
    once = schur(full, 6)
    middle = sp.Matrix([[1, 0, 1], [1, 1, 0], [0, 0, 1]])
    change = sp.diag(middle, basis)
    matched = schur(change.T*once*change, 3)
    assert matched == -middle.T*light.T*K*light*middle and matched.rank() == 1

    # Spurion weights for A, B, the up-type vertex, and both sterile blocks.
    a, b, t, n, s = sp.symbols("a b t n s")
    delta = 2*(a-b) + n-s
    Kn, Ks = Dn*N.inv()*Dn.T, Ds*S.inv()*Ds.T
    soft = (2*t-n)*Kn + (2*t+2*(a-b)-s)*Ks
    projected = (kernel.T*soft*kernel).applyfunc(sp.factor)
    assert projected == (-delta * kernel.T*Kn*kernel).applyfunc(sp.factor)
    assert projected.subs(s, 2*(a-b)+n).is_zero_matrix
    assert projected.subs({a: 1, b: 0, n: 0, s: 0}).rank() == 2

    # An arbitrary symmetric soft perturbation in N alone already spans
    # all symmetric bilinears on this nullspace.
    p, q, r = sp.symbols("p q r")
    desired = sp.Matrix([[p, q], [q, r]])
    J = N.inv() * Dn.T * kernel
    left_inverse = (J.T*J).inv()*J.T
    delta_N = -left_inverse.T*desired*left_inverse
    assert (-J.T*delta_N*J).applyfunc(sp.simplify) == desired

    # On the tree kernel the two sterile vertices sample the same F eigenmodes.
    # Different mass magnitudes make the first momentum derivative definite.
    assert R*kernel == kernel/2
    slope = -Dn*N.inv()**3*Dn.T - Ds*S.inv()**3*Ds.T
    slope_on_kernel = kernel.T*slope*kernel
    assert slope_on_kernel == -sp.Rational(15, 64)*kernel.T*Y*F.inv()**3*Y*kernel
    assert slope_on_kernel.rank() == 2
    z = sp.symbols("p_squared")
    same_mass_exchange = -Dn*(F**2+z*sp.eye(3)).inv()*F*Dn.T
    same_mass_exchange += 4*Ds*(F**2+z*sp.eye(3)).inv()*F*Ds.T
    assert (kernel.T*same_mass_exchange*kernel).applyfunc(sp.cancel).is_zero_matrix
    return {"thresholds_replayed": 2, "tree_rank": K.rank(),
            "rank_on_tree_kernel_with_aligned_soft_weights": 0,
            "rank_on_tree_kernel_with_nonzero_mismatch": 2,
            "momentum_slope_rank_on_tree_kernel": 2,
            "equal_magnitude_opposite_mass_exchange_cancels_on_tree_kernel": True,
            "arbitrary_N_soft_term_spans_symmetric_tree_kernel_bilinears": True}


def vacuum_response():
    m, M, kappa, lam, Y, F = sp.symbols("m M kappa lam Y F", nonzero=True)
    weights = sp.symbols("w_m w_M w_kappa w_lambda w_Y w_F")
    inputs = (m, M, kappa, lam, Y, F)
    c2 = m*M/(2*kappa**2)
    f4_squared = M**2/(18*lam**2)
    f1 = -m/(2*kappa)
    f3 = -M/(6*lam)
    ratio = sp.cancel((c2/f4_squared)*(f1/f3)*(Y/F)**2)
    response = sum(w*x*sp.diff(ratio, x)/ratio for w, x in zip(weights, inputs))
    return str(sp.expand(response))


def momentum_and_loop():
    c, (f1, _, f3, f4, _) = paired_vacuum(-1)
    y_symbol = sp.symbols("Y", positive=True)
    F = 6*sp.sqrt(5)*y_symbol
    b = -3*f4/(2*sp.sqrt(15))
    R = sp.simplify(c*y_symbol/(b*F))
    G = 1 + R**2
    mn, ms = f1*F, f3*F
    p2 = sp.symbols("p2")
    kn, ks = (y_symbol**2/mn)/G, (R**2*y_symbol**2/ms)/G
    momentum_kernel = kn/(1+p2/mn**2) + ks/(1+p2/ms**2)
    assert sp.simplify(momentum_kernel.subs(p2, 0)) == 0
    slope = sp.simplify(sp.diff(momentum_kernel, p2).subs(p2, 0))
    assert sp.simplify(slope + 1/(4860*sp.sqrt(5)*y_symbol)) == 0

    x, ratio = sp.symbols("x r", positive=True)
    loop = (1-ratio+ratio*sp.log(ratio))/(1-ratio)**2
    assert sp.limit(loop, ratio, 1) == sp.Rational(1, 2)
    assert all(sp.simplify(sp.integrate((1-x)/(1+x*(r-1)), (x, 0, 1)) - loop.subs(ratio, r)) == 0
               for r in (sp.Rational(1, 4), sp.Integer(4)))
    # Illustrative single-gaugino mass insertion, in GeV before eV conversion.
    u, y, m_ref, delta, m_soft, vertex = 174, 0.1, 1e16, 1000, 1000, 0.46
    b_nu = u*u*delta*abs(float(kn.subs(y_symbol, y)))/m_ref
    mass_ev = 1e9*vertex**2*b_nu/(32*math.pi**2*m_soft)
    return {"normalized_one_family_K_N_reference_units": str(kn),
            "momentum_slope_reference_units": str(slope),
            "benchmark_inputs": {"up_vev_GeV": u, "Y": y, "reference_mass_GeV": m_ref,
                                 "soft_mismatch_GeV": delta, "scalar_and_gaugino_mass_GeV": m_soft,
                                 "vertex": vertex},
            "benchmark_sneutrino_insertion_GeV2": b_nu,
            "benchmark_one_gaugino_mass_eV": mass_ev}


if __name__ == "__main__":
    print(json.dumps({"status": "PASS", "threshold_and_rank": rank_replay(),
                      "paired_vacuum_logarithmic_soft_mismatch": vacuum_response(),
                      "momentum_and_loop": momentum_and_loop()}, indent=2))
