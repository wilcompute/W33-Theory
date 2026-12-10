r"""Pass 12821 -- what the condensed phase sector of the free embedding is allowed to be.
Phases theta_r with condensate theta_r = omega k_r.x (k_r: 10-channel set or the 12 projective D4 roots).
General multi-field Lagrangian P(X^{rs}), X^{rs} = g^{mu nu} d_mu theta_r d_nu theta_s.  Stress (mostly-plus):
     T_{mu nu} = 2 P_{rs} d_mu theta_r d_nu theta_s - g_{mu nu} P.
(1) Trichotomy.  T is proportional to g (vacuum-like, compatible with flat/de Sitter Einstein vacuum) iff
     A := sum_rs P_rs k_r k_s^T  is proportional to eta.
    - P_rs positive definite (healthy, generalising the parallel canonical result): A is positive definite (gradients span),
      and eta is indefinite, so impossible;
    - P_rs indefinite: possible only with wrong-sign (ghost) directions;
    - P_rs = 0 at the condensate (multi-field ghost condensate, Arkani-Hamed-Cheng-Luty-Mukohyama): T = -P(X0) g exactly.
(2) In the stationary case the metric enters the quadratic action only through
     delta X^{rs} = -omega^2 h^{mu nu} k_{r mu} k_{s nu} + omega (k_r.d dtheta_s + k_s.d dtheta_r),
    so the phases are Stueckelberg fields of a Lorentz-violating graviton mass (Dubovsky, hep-th/0409124).  A transverse-
    traceless h cannot be absorbed (it is not of the form p xi + xi p): the TT graviton gets m_2^2 ~ H omega^4 / M_P^2.
(3) GW bound m_g < 2.42e-23 eV (GWTC-3) => phase-sector scale Lambda_ph = (H omega^4)^{1/4} < sqrt(m_g M_P).
"""
import itertools, json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
eta = np.diag([-1., 1, 1, 1])
ten = [np.eye(4)[i] for i in range(4)] + [np.eye(4)[i] + np.eye(4)[j] for i, j in itertools.combinations(range(4), 2)]
d4 = [np.eye(4)[i] + s * np.eye(4)[j] for i, j in itertools.combinations(range(4), 2) for s in (1, -1)]
rng = np.random.default_rng(1)
res = {}
for name, K in (("ten_channel", ten), ("D4_roots", d4)):
    n = len(K); Kc = np.array(K)
    # (1a) healthy: random positive-definite P_rs -> A positive definite; best fit A ~ lam*eta has residual > 0
    worst = np.inf
    for _ in range(2000):
        L = rng.normal(size=(n, n)); P = L @ L.T + 1e-3 * np.eye(n)
        A = Kc.T @ P @ Kc
        lam = np.sum(A * eta) / np.sum(eta * eta)
        worst = min(worst, np.linalg.norm(A - lam * eta) / np.linalg.norm(A))
    eigmin = min(np.linalg.eigvalsh(Kc.T @ np.eye(n) @ Kc))
    # (1b) indefinite solution exists? solve sum P_rs k_r k_s = eta for symmetric P (least squares, minimal norm)
    basis = []; idx = []
    for r in range(n):
        for s in range(r, n):
            E = np.outer(Kc[r], Kc[s]); E = E + E.T if r != s else E
            basis.append(E.ravel()); idx.append((r, s))
    Bm = np.array(basis).T
    coef, *_ = np.linalg.lstsq(Bm, eta.ravel(), rcond=None)
    Psol = np.zeros((n, n))
    for c, (r, s) in zip(coef, idx):
        Psol[r, s] = Psol[s, r] = c
    ev = np.linalg.eigvalsh(Psol)
    # (2) TT graviton mass with H = identity on delta X^{rs}: m2^2 ∝ sum_rs (k_r h k_s)^2 / |h|^2, several directions
    def tt_mass(prop):
        prop = prop / np.linalg.norm(prop)
        a = np.cross(prop, [0.3, 0.5, 0.7]); a /= np.linalg.norm(a); b = np.cross(prop, a)
        vals = []
        for hs in (np.outer(a, a) - np.outer(b, b), np.outer(a, b) + np.outer(b, a)):
            h = np.zeros((4, 4)); h[1:, 1:] = hs
            hu = eta @ h @ eta
            vals.append(sum((Kc[r] @ hu @ Kc[s]) ** 2 for r in range(n) for s in range(n)) / np.sum(h * h))
        return vals
    dirs = {"z": np.array([0, 0, 1.]), "diag": np.array([1, 1, 1.]), "oblique": np.array([0.6, 0.8, 0.])}
    res[name] = dict(n_fields=n, healthy_min_relative_residual_from_eta=float(worst), A_min_eig_for_P_identity=float(eigmin),
                     indefinite_solution_residual=float(np.linalg.norm(Bm @ coef - eta.ravel())),
                     indefinite_solution_has_negative_eigs=bool(ev.min() < -1e-9), indefinite_solution_eigs_min_max=[float(ev.min()), float(ev.max())],
                     TT_mass2_over_Homega4={k: [float(x) for x in tt_mass(v)] for k, v in dirs.items()})
# (3) bound
mg_eV = 2.42e-23; MP_GeV = 2.435e18
Lph = np.sqrt(mg_eV * 1e-9 * MP_GeV)          # GeV
a_link = 63 * 1.616e-35; E_link = 1.9e17      # paper: lattice energy
res["phase_scale_bound_GeV"] = float(Lph)
res["suppression_of_H_omega4_relative_to_link_scale"] = float((Lph / E_link) ** 4)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12821_phase_sector.json"), "w"), indent=1)
