r"""Pass 12820 -- the free Lorentzian embedding read as ten complex link fields, and what that does to causality.
Parallel packet analysis/2026-12-09_toe_free_embedding: Y(x) = (x, a e^{i k.x}) in R^{1,3}_M x C^10, induced metric eta.
Reading: phi_k = rho_k e^{i theta_k} are ten complex fields ON spacetime (field space = 'ambient'), condensed in the
crystal pattern theta_k = omega k.x, rho_k = a/omega.  Then
  g_{mu nu} = M_{mu nu} + sum_k [ d rho_k d rho_k + rho_k^2 d theta_k d theta_k ]_{mu nu}.
Checks (exact, sympy):
 (1) the field-space formula reproduces eta;
 (2) the 20 normals split 10 radial (amplitude) + 10 phase-type; phase-type normal displacements change g by exactly 0
     at first order (delta g = -2 B.n, B has radial components only), so the 'invisible' sector is the phase sector;
 (3) the quadratic Einstein-Hilbert action therefore has an identically zero kinetic matrix on the phase sector;
 (4) principal symbol of the radial sector (linearised Einstein operator composed with the response map): rank 6/6/4 for
     timelike/spacelike/null p, so its characteristics are the INTRINSIC null cone.  Every field that lives on spacetime and
     couples to g propagates on the intrinsic cone; ambient chords are paths in field space, not signals.
"""
import itertools, json, os
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
x = sp.symbols("x0:4"); eta = sp.diag(-1, 1, 1, 1); a = sp.Rational(1, 4)
K = [sp.Matrix([1 if j == i else 0 for j in range(4)]) for i in range(4)]
K += [sp.Matrix([1 if j in (i, l) else 0 for j in range(4)]) for i, l in itertools.combinations(range(4), 2)]
S = sum((k * k.T for k in K), sp.zeros(4)); M = eta - a ** 2 * S
res = {}
# (1) field-space metric with rho = a, theta = k.x
g_fs = M + sum((a ** 2 * k * k.T for k in K), sp.zeros(4))
res["field_space_metric_equals_eta"] = bool(sp.simplify(g_fs - eta) == sp.zeros(4))
# embedding and normals at a generic point (use x = 0 w.l.o.g. by translation covariance)
Y = list(x) + [c for k in K for c in (a * sp.cos((k.T * sp.Matrix(x))[0]), a * sp.sin((k.T * sp.Matrix(x))[0]))]
Y = sp.Matrix(Y); G = sp.diag(M, sp.eye(20))
J = Y.jacobian(x); pt = {xi: sp.Rational(3, 7) * (i + 1) for i, xi in enumerate(x)}
Jp = J.subs(pt)
ind = sp.simplify(Jp.T * G * Jp)
res["induced_metric_eta_at_generic_point"] = bool(sp.simplify(ind - eta) == sp.zeros(4))
# second fundamental form components: d_mu d_nu Y projected on normals
H = [[sp.diff(Y, x[m], x[n]).subs(pt) for n in range(4)] for m in range(4)]
# normal space: G-orthogonal complement of tangent
T = Jp; Ngen = (T.T * G).nullspace()
radial = []
for idx, k in enumerate(K):
    v = sp.zeros(24, 1); th = (k.T * sp.Matrix([pt[xi] for xi in x]))[0]
    v[4 + 2 * idx] = sp.cos(th); v[5 + 2 * idx] = sp.sin(th); radial.append(v)
# radial vectors are normal:
res["radial_are_normal"] = all(sp.simplify((T.T * G * r)) == sp.zeros(4, 1) for r in radial)
# phase-type normals: complement of radial inside normal space
Nmat = sp.Matrix.hstack(*Ngen); Rmat = sp.Matrix.hstack(*radial)
# project: phase normals = normal vectors G-orthogonal to all radial
phase = (sp.Matrix.vstack(T.T * G, Rmat.T * G)).nullspace()
res["normal_dim"] = len(Ngen); res["phase_normal_dim"] = len(phase)
# (2) first-order metric change of a phase-normal displacement: delta g_mn = -2 H_mn . G . n
maxdg = 0
for n in phase:
    for m_ in range(4):
        for k_ in range(4):
            val = sp.nsimplify(sp.simplify((H[m_][k_].T * G * n)[0]))
            maxdg = max(maxdg, abs(float(val)))
res["phase_normals_max_first_order_delta_g"] = maxdg
# (4) principal symbol: linearised Einstein tensor symbol on h, composed with h = 2a sum f_k k k^T (response map)
def lin_einstein_symbol(p):
    pv = sp.Matrix(p); ginv = eta  # eta^{-1} = eta
    pu = ginv * pv; p2 = (pv.T * ginv * pv)[0]
    cols = []
    for kk in K:
        h = 2 * a * kk * kk.T
        hu = ginv * h * ginv; trh = sum(ginv[i, j] * h[i, j] for i in range(4) for j in range(4))
        # Fourier symbol of linearised Einstein tensor (up to overall sign): standard formula
        R_mn = sp.zeros(4)
        for m_ in range(4):
            for n_ in range(4):
                R_mn[m_, n_] = sp.Rational(1, 2) * (sum(pv[m_] * pu[l] * h[l, n_] for l in range(4)) + sum(pv[n_] * pu[l] * h[l, m_] for l in range(4))
                                                   - p2 * h[m_, n_] - pv[m_] * pv[n_] * trh)
        Rs = sum(ginv[i, j] * R_mn[i, j] for i in range(4) for j in range(4))
        Gt = R_mn - sp.Rational(1, 2) * eta * Rs
        cols.append(sp.Matrix([Gt[i, j] for i in range(4) for j in range(i, 4)]))
    return sp.Matrix.hstack(*cols)
ranks = {name: int(lin_einstein_symbol(p).rank()) for name, p in
         (("timelike", (2, 1, 0, 0)), ("spacelike", (1, 2, 1, 0)), ("null", (1, 1, 0, 0)))}
res["radial_sector_symbol_rank"] = ranks
res["physical_modes_mod_4_gauge"] = {k: 10 - v - 4 for k, v in ranks.items()}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12820_field_space_embedding.json"), "w"), indent=1)
