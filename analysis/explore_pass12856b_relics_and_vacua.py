r"""Pass 12856b -- discrete gauge relics of the family translations and the vacuum dynamics of one/two 27s.
(i) Krauss-Wilczek test: a translation t = (P^a, P^b, P^c) in SU(3)^3 leaves a *discrete* gauge remnant (Z3 strings/walls)
    iff the vacuum is t-invariant but t is not in the identity component H0 of its stabiliser.  For each vacuum: dim h0 and
    a witness Y in h0 with exp(Y) = t (if found, t is continuous -> no relic).
(ii) Conjugacy: (P,P,P), (P,P,P^2), ... are SU(3)^3-conjugate (Weyl reflections invert P) -> the four diagonal Z3's (the four
    W33 points on the line t, pass 12856a3) are gauge-equivalent labels; spectra on the 27 distinguish only support types.
(iii) E6-invariant potential V = -|z|^2 + lam |z|^4 + kap |z#|^2 - c Re N(z) for one 27: numerical global minima over C^27
    classified by rank (N != 0: rank 3; N = 0, z# != 0: rank 2; z# = 0: rank 1).  The symmetric trinification vacuum
    A = B = C = 1 has N = 0 (rank 2)."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(12856)
w = np.exp(2j * np.pi / 3)
P = np.roll(np.eye(3), 1, axis=0)                  # shift matrix
F = np.array([[w ** (i * j) for j in range(3)] for i in range(3)]) / np.sqrt(3)
# Gell-Mann basis (anti-hermitian generators i*lambda/2)
lam = np.zeros((8, 3, 3), complex)
lam[0][0, 1] = lam[0][1, 0] = 1; lam[1][0, 1] = -1j; lam[1][1, 0] = 1j; lam[2][0, 0] = 1; lam[2][1, 1] = -1
lam[3][0, 2] = lam[3][2, 0] = 1; lam[4][0, 2] = -1j; lam[4][2, 0] = 1j; lam[5][1, 2] = lam[5][2, 1] = 1
lam[6][1, 2] = -1j; lam[6][2, 1] = 1j; lam[7] = np.diag([1, 1, -2]) / np.sqrt(3)
gen = 1j * lam / 2
def act_alg(Y, v):            # Y = (Y1,Y2,Y3); v = (A,B,C), A ~ (1,2), B ~ (2,3), C ~ (3,1)
    (Y1, Y2, Y3), (A, B, C) = Y, v
    return (Y1 @ A - A @ Y2, Y2 @ B - B @ Y3, Y3 @ C - C @ Y1)
def act_grp(g, v):
    (g1, g2, g3), (A, B, C) = g, v
    return (g1 @ A @ np.linalg.inv(g2), g2 @ B @ np.linalg.inv(g3), g3 @ C @ np.linalg.inv(g1))
flat = lambda v: np.concatenate([np.concatenate([X.real.ravel(), X.imag.ravel()]) for X in v])
def stab_algebra(vs):          # vs = list of 27-plets
    cols = []
    for f in range(3):
        for k in range(8):
            Y = [np.zeros((3, 3), complex)] * 3; Y = list(Y); Y[f] = gen[k]
            cols.append(np.concatenate([flat(act_alg(Y, v)) for v in vs]))
    Mx = np.array(cols).T
    u, s, vh = np.linalg.svd(Mx)
    null = vh[(s > 1e-9).sum():]
    return null                                      # rows: coefficient vectors in the 24-dim basis
def coeffs_to_Y(c): return [sum(c[8 * f + k] * gen[k] for k in range(8)) for f in range(3)]
def Y_to_coeffs(Y):
    out = []
    for f in range(3):
        for k in range(8): out.append(np.real(np.trace(-2j * lam[k].conj().T @ Y[f] * 1j)) / 1 if False else
                                      np.real(np.trace(lam[k] @ (-2j * Y[f]))) / 2)
    return np.array(out)
def logs_of_power(e):
    """traceless anti-hermitian logs of P^e (Fourier basis), all integer branch choices in {-1,0,1}."""
    out = []
    base = np.array([0, 2 * np.pi / 3, 4 * np.pi / 3]) * (e % 3)
    base = np.mod(base, 2 * np.pi)
    for k in itertools.product((-1, 0, 1), repeat=3):
        th = base + 2 * np.pi * np.array(k)
        if abs(th.sum()) < 1e-9:
            out.append(F @ np.diag(1j * th) @ F.conj().T)
    return out
# sanity: P = F diag(1, w^-1?, ...) F^dag -- determine eigen-ordering numerically
evals = np.linalg.eigvals(P)
def logs_P(e):
    Pe = np.linalg.matrix_power(P, e % 3)
    L = []
    for Y in logs_of_power(e) + logs_of_power(-e):
        from scipy.linalg import expm
        if np.allclose(expm(Y), Pe): L.append(Y)
    return L
def in_H0(t, vs):
    null = stab_algebra(vs)
    if len(null) == 0: return False, 0
    Ls = [logs_P(e) for e in t]
    for Y in itertools.product(*Ls):
        c = Y_to_coeffs(list(Y))
        resid = c - null.T @ (null @ c)
        if np.linalg.norm(resid) < 1e-8: return True, len(null)
    return None, len(null)
def invariant(t, v):
    g = tuple(np.linalg.matrix_power(P, e % 3) for e in t)
    return all(np.allclose(x, y) for x, y in zip(act_grp(g, v), v))
def t_avg(t, v0):
    g = tuple(np.linalg.matrix_power(P, e % 3) for e in t)
    acc = [np.zeros((3, 3), complex)] * 3; v = v0
    for _ in range(3):
        acc = [a + x for a, x in zip(acc, v)]; v = act_grp(g, v)
    return tuple(a / 3 for a in acc)
I3, Z3m = np.eye(3, dtype=complex), np.zeros((3, 3), complex)
rnd = lambda: rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
res = {}
# (i) relic test
vacua = {
    'A=B=C=1 (symmetric)': ([(I3, I3, I3)], (1, 1, 1)),
    'A=1': ([(I3, Z3m, Z3m)], (1, 1, 1)),
    'A=1 axis': ([(I3, Z3m, Z3m)], (0, 0, 1)),
    'colourless B=1 (colour = factor 1)': ([(Z3m, I3, Z3m)], (1, 1, 1)),
    'colourless B rank1 e11, colour axis': ([(Z3m, np.diag([1, 0, 0]).astype(complex), Z3m)], (1, 0, 0)),
}
for name, t in [('generic t-invariant single 27, diag', (1, 1, 1)), ('generic t-invariant single 27, support-2', (1, 2, 0)),
                ('generic t-invariant single 27, axis', (1, 0, 0))]:
    vacua[name] = ([t_avg(t, (rnd(), rnd(), rnd()))], t)
for name, t in [('generic t-invariant colourless block (B only), diag', (1, 1, 1)),
                ('generic t-invariant two colourless blocks, diag', (1, 1, 1)),
                ('generic t-invariant two 27s, diag', (1, 1, 1))]:
    if 'two 27s' in name:
        vs = [t_avg(t, (rnd(), rnd(), rnd())), t_avg(t, (rnd(), rnd(), rnd()))]
    elif 'two colourless' in name:
        vs = [t_avg(t, (Z3m, rnd(), Z3m)), t_avg(t, (Z3m, rnd(), Z3m))]
    else:
        vs = [t_avg(t, (Z3m, rnd(), Z3m))]
    vacua[name] = (vs, t)
rel = {}
for name, (vs, t) in vacua.items():
    inv = all(invariant(t, v) for v in vs)
    cont, d = in_H0(t, vs)
    rel[name] = {'t': list(t), 't_invariant': inv, 'dim_h0': d,
                 't_in_H0': cont, 'discrete_relic': bool(inv and cont is False)}
res['relic_test'] = rel
# (ii) conjugacy of the diagonal translations inside the gauge Weyl group: reflection r in factor 3 inverts P
r = -np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], complex)      # det = +1
res['reflection_inverts_P'] = bool(np.allclose(r @ P @ np.linalg.inv(r), np.linalg.inv(P)))
def spec27(t):
    g = tuple(np.linalg.matrix_power(P, e % 3) for e in t)
    ev = []
    for i in range(27):
        v = [np.zeros((3, 3), complex) for _ in range(3)]; v[i // 9][(i % 9) // 3, i % 3] = 1
        ev.append(flat(act_grp(g, tuple(v))))
    M = np.array(ev).T[:27] + 1j * np.array(ev).T[27:54] if False else None
    # direct: build the 27x27 complex matrix
    Mc = np.zeros((27, 27), complex)
    for i in range(27):
        v = [np.zeros((3, 3), complex) for _ in range(3)]; v[i // 9][(i % 9) // 3, i % 3] = 1
        out = act_grp(g, tuple(v)); Mc[:, i] = np.concatenate([x.ravel() for x in out])
    e = np.linalg.eigvals(Mc); ang = np.round(np.angle(e) / (2 * np.pi / 3)).astype(int) % 3
    return [int((ang == k).sum()) for k in range(3)]
res['spectrum_on_27_by_support'] = {'axis (1,0,0)': spec27((1, 0, 0)), 'support2 (1,2,0)': spec27((1, 2, 0)),
                                    'support2 (1,1,0)': spec27((1, 1, 0)), 'diag (1,1,1)': spec27((1, 1, 1)),
                                    'diag (1,1,2)': spec27((1, 1, 2))}
# (iii) E6-invariant potential for one 27
def N(v):
    A, B, C = v
    return np.linalg.det(A) + np.linalg.det(B) + np.linalg.det(C) - np.trace(A @ B @ C)
def unflat(x):
    z = x[:27] + 1j * x[27:]
    return (z[:9].reshape(3, 3), z[9:18].reshape(3, 3), z[18:].reshape(3, 3))
def gradN(v, h=1e-6):            # holomorphic gradient dN/dz (27 complex)
    z0 = np.concatenate([X.ravel() for X in v]); g = np.zeros(27, complex)
    for i in range(27):
        dz = np.zeros(27, complex); dz[i] = h
        zp = z0 + dz; zm = z0 - dz
        up = (zp[:9].reshape(3, 3), zp[9:18].reshape(3, 3), zp[18:].reshape(3, 3))
        um = (zm[:9].reshape(3, 3), zm[9:18].reshape(3, 3), zm[18:].reshape(3, 3))
        g[i] = (N(up) - N(um)) / (2 * h)
    return g
def gradN_exact(v):
    A, B, C = v
    cof = lambda X: np.linalg.det(X) * np.linalg.inv(X).T if abs(np.linalg.det(X)) > 1e-12 else adj(X)
    return np.concatenate([(adj(A).T - (B @ C).T).ravel(), (adj(B).T - (C @ A).T).ravel(), (adj(C).T - (A @ B).T).ravel()])
def adj(X):
    M = np.zeros((3, 3), complex)
    for i in range(3):
        for j in range(3):
            minor = np.delete(np.delete(X, i, 0), j, 1)
            M[j, i] = (-1) ** (i + j) * np.linalg.det(minor)
    return M
v_test = (rnd(), rnd(), rnd())
res['gradN_exact_check'] = bool(np.allclose(gradN(v_test), gradN_exact(v_test), atol=1e-5))
sym = (I3, I3, I3)
res['symmetric_vacuum'] = {'N': complex(N(sym)).real, '|z#|^2': float(np.linalg.norm(gradN_exact(sym)) ** 2),
                           '|z|^2': 9.0}
res['A=1 vacuum'] = {'N': complex(N((I3, Z3m, Z3m))).real,
                     '|z#|^2': float(np.linalg.norm(gradN_exact((I3, Z3m, Z3m))) ** 2), '|z|^2': 3.0}
def V(x, lamq, kap, c):
    v = unflat(x); z2 = (x ** 2).sum(); g = gradN_exact(v)
    return -z2 + lamq * z2 ** 2 + kap * np.vdot(g, g).real - c * N(v).real
def classify(x):
    v = unflat(x); n2 = (x ** 2).sum()
    if n2 < 1e-8: return 'symmetric (z=0)'
    s = np.sqrt(n2)
    Nn = abs(N(v)) / s ** 3; Gn = np.linalg.norm(gradN_exact(v)) / s ** 2
    return 'rank3' if Nn > 1e-3 else ('rank2' if Gn > 1e-3 else 'rank1')
phase = []
for kap in (-0.3, -0.1, 0.1, 0.3):
    for c in (0.0, 0.2, 0.6):
        best = None
        for _ in range(12):
            x0 = rng.normal(size=54) * 0.4
            r_ = minimize(V, x0, args=(1.0, kap, c), method='L-BFGS-B')
            if best is None or r_.fun < best.fun: best = r_
        v = unflat(best.x); s2 = (best.x ** 2).sum()
        phase.append({'kappa': kap, 'c': c, 'Vmin': round(float(best.fun), 6), 'rank': classify(best.x),
                      '|N|/|z|^3': round(float(abs(N(v)) / s2 ** 1.5), 4),
                      '|z#|^2/|z|^4': round(float(np.linalg.norm(gradN_exact(v)) ** 2 / s2 ** 2), 4)})
res['E6_potential_phase_diagram'] = phase
res['rank2_ever_global_min'] = any(p['rank'] == 'rank2' for p in phase)
# equal-singular-value reference ratios |z#|^2/|z|^4 for rank k: (k-1)/(2k) under |z#|^2 = sum_{i<j} s_i^2 s_j^2 (check)
res['reference_ratio_rank3_A=1'] = res['A=1 vacuum']['|z#|^2'] / 9.0
res['symmetric_vacuum_ratio'] = res['symmetric_vacuum']['|z#|^2'] / 81.0
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12856b_relics_and_vacua.json'), 'w'), indent=1, default=str)
