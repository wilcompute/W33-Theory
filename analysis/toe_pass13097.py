"""Pass 13097.  (a) induced bidoublet: power of S in the up mass.  (b) radiative fixing of a flat direction.  (c) stability of the ladder tower.
(d) symmetry of the lepton cubic form, and number of free normalisations at the symmetric Tian-Yau point."""
import json, math, os, itertools, sys
import numpy as np
def powers():
    import sympy as sp
    k, S, v, w, m, A, B = sp.symbols("k S v w m A B", positive=True); p, q = sp.symbols("p q")      # p = phi_11, q = phi_22; soft terms A k S p q - B k p v w
    V = k**2 * (S * q - v * w)**2 + k**2 * S**2 * p**2 + m**2 * (p**2 + q**2) + 2 * A * k * S * p * q - 2 * B * k * p * v * w
    s = sp.solve([sp.diff(V, p), sp.diff(V, q)], [p, q], dict=True)[0]; lead = lambda e: sp.simplify(sp.limit(e * S**2, S, sp.oo))
    P = sp.simplify(s[p]); uni = sp.simplify(P.subs(B, A)); return str(lead(P)), str(sp.simplify(sp.limit(uni * S**4, S, sp.oo)))
def flat(y, k, nD=3, t=60.):
    """m^2 of S, D, D^c, H, Hbar equal at the start; one family, W = y S D D^c + k S H Hbar (Hbar also 2 x 1), no gauge loops, constant couplings"""
    from scipy.integrate import solve_ivp
    def f(l, m):
        S, D, C, H, G = m; XD = y * y * (S + D + C); XH = k * k * (S + H + G); return [-(3 * XD + 2 * XH) / (8 * math.pi**2)] + [-XD / (8 * math.pi**2)] * 2 + [-XH / (8 * math.pi**2)] * 2
    e = lambda l, m: m[0]; e.terminal = True; s = solve_ivp(f, (0, t), [1.] * 5, events=e, rtol=1e-9); return float(s.t_events[0][0]) if len(s.t_events[0]) else None
def morse(r=1.25, n=4):
    """number of negative directions of level j: zeros below the cutoff of the UV condition for the linearised solution m - 2 dm/dt"""
    import toe_pass13096_ladder as L
    from scipy.integrate import solve_ivp
    a = r / 4; z = L.levels(r, n); t0 = -16.
    def f(t, u):
        e = math.exp(t); d = e + u[0]**2; g = a * e / d; return [u[1], -u[1] - g * u[0], u[3], -u[3] - (g - 2 * a * e * u[0]**2 / d**2) * u[2]]
    ev = lambda t, u: u[2] + u[3]; s = solve_ivp(f, (t0, 2 * z[-1] + .1), [1., -a * math.exp(t0) / 2, 1., a * math.exp(t0) / 2], events=ev, rtol=1e-10, atol=1e-30, method="DOP853")
    c = s.t_events[0] / 2; return [int((c < q).sum()) for q in z]
def stabiliser(H, P, T):
    """dimension of the Lie algebra in gl(9) (including scalings) that preserves the cubic form up to scale"""
    n = 9; T3 = list(itertools.combinations_with_replacement(range(n), 3)); R = np.zeros((len(T3), n * n + 1), np.int64)
    for r, (a, b, c) in enumerate(T3):
        for d in range(n): R[r, a * n + d] += H[d, b, c]; R[r, b * n + d] += H[a, d, c]; R[r, c * n + d] += H[a, b, d]
        R[r, n * n] = H[a, b, c]
    return n * n + 1 - T.rank(R % P)
def geometry():
    import toe_pass13095_swap as T; P = T.P; W = T.poly({tuple(x): int(max(x) == 3) for x in T.comps(3, 4)}); basis = {}
    for ch in range(3): B, R = T.ideal(W, 1, ch); A, piv = T.rref(T.dense(B, R)); basis[ch] = [B[i] for i in range(len(B)) if i not in piv]
    B, R = T.ideal(W, 3, 0); phi, nf = T.functional(T.dense(B, R)); assert nf == 1; ix = {m: i for i, m in enumerate(B)}; L, Q = basis[0], basis[1]
    H = np.array([[[int(phi[ix[T.add(T.add(a, b), c)]]) for c in L] for b in L] for a in L])
    I3 = np.zeros((9, 9, 9), np.int64)                                       # control: determinant of a 3 x 3 matrix, expected 16 + 1 (sl3 + sl3 and the overall scaling)
    for s in itertools.permutations(range(3)):
        sg = round(np.linalg.det(np.eye(3)[list(s)])); idx = [i * 3 + s[i] for i in range(3)]
        for q in itertools.permutations(idx): I3[q] = sg
    ch = lambda m: tuple((m[i] - m[4 + i] - m[3] + m[7]) % 3 for i in range(3))   # x_i -> w^a_i x_i, y_i -> w^-a_i y_i
    cl = lambda F: [[f for f in F if ch(f) == c] for c in sorted({ch(f) for f in F})]; size = lambda F: [len(c) for c in cl(F)]
    return dict(stab_TY=stabiliser(H, P, T), stab_det=stabiliser(I3 % P, P, T), blocks_lambda=size(L), blocks_Q=size(Q), real_numbers_lambda=sum(n * n for n in size(L)), real_numbers_Q=sum(n * n for n in size(Q)))
if __name__ == "__main__":
    out = dict(powers=powers(), flat=[dict(y=y, k=k, ln=flat(y, k)) for y, k in ((1, 1), (1, 0), (.7, .7), (.5, .5), (1.2, .5))], morse=morse()); print(out); g = geometry(); print(g); out["geometry"] = g
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13097.json"), "w"), indent=1)
