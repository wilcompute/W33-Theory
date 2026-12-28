"""Pass 13114, idea 1: do the Standard Model couplings sit at a JOINT minimum of magic?

Tree-level f fbar -> f fbar in the colour singlet, spins as qubits, lab basis,
following arXiv:2610.11121 (Liu, Low, Yin).  Control: their quoted values at 1 TeV.
Then all couplings are varied together, over all nine charged-fermion channels.
"""
import json, sys, numpy as np
from itertools import product
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

s0 = np.eye(2); sx = np.array([[0, 1], [1, 0]], complex); sy = np.array([[0, -1j], [1j, 0]]); sz = np.diag([1.0, -1]).astype(complex)
Z2 = np.zeros((2, 2))
g0 = np.block([[s0, Z2], [Z2, -s0]]).astype(complex)
GAM = [g0] + [np.block([[Z2, s], [-s, Z2]]) for s in (sx, sy, sz)]
G5 = np.block([[Z2, s0], [s0, Z2]]).astype(complex)
MET = np.array([1.0, -1, -1, -1])
PAULI = np.array([np.kron(a, b) for a in (s0, sx, sy, sz) for b in (s0, sx, sy, sz)])


def stabilizer_states():
    one = [np.array(v, complex) / np.linalg.norm(v) for v in ([1, 0], [0, 1], [1, 1], [1, -1], [1, 1j], [1, -1j])]
    out = [np.kron(a, b) for a in one for b in one]
    H = (sx + sz) / np.sqrt(2); S = np.diag([1, 1j])
    cl = {}
    todo = [np.eye(2, dtype=complex)]
    while todo:
        u = todo.pop(); k = u.flatten(); k = k / k[np.argmax(np.abs(k) > 1e-9)]; k = k / np.linalg.norm(k)
        key = tuple(np.round(k, 6) + 0.0)
        if key in cl: continue
        cl[key] = u; todo += [H @ u, S @ u]
    bell = np.array([1, 0, 0, 1], complex) / np.sqrt(2)
    out += [np.kron(np.eye(2), u) @ bell for u in cl.values()]
    out = np.array(out); assert out.shape == (60, 4)
    return out


STAB = stabilizer_states()
XG, WG = np.polynomial.legendre.leggauss(40)


def spinors(E, p, n, m):
    """u and v for both spins; E,p,m arrays (P,), n (3,T): returns (P,T,4,2)."""
    sn = np.einsum("it,iab->tab", n, np.array([sx, sy, sz]))
    r = np.sqrt(E + m)[:, None, None, None]; k = (p / np.sqrt(E + m))[:, None, None, None] * sn[None]
    r = np.broadcast_to(r, k.shape[:2] + (1, 1))
    chi = np.broadcast_to(np.eye(2), k.shape); eta = np.array([[0, -1], [1, 0]], complex)
    u = np.concatenate([r * chi, k], axis=2); v = np.concatenate([k @ eta, r * eta], axis=2)
    return u, v


def amplitude(rs, m, Q, T3, Nc, a, as_, sw2, y, mh, mZ):
    """All parameters broadcast to (P,). Returns (P,T,4,4), out index first."""
    m, a, as_, sw2, y, mh, mZ = np.broadcast_arrays(*[np.atleast_1d(np.asarray(x, float)) for x in (m, a, as_, sw2, y, mh, mZ)])
    E = np.full(m.shape, rs / 2); p = np.sqrt(E**2 - m**2)
    c = XG; s = np.sqrt(1 - c**2); T = len(c)
    nz = np.array([np.zeros(T), np.zeros(T), np.ones(T)]); nf = np.array([s, np.zeros(T), c])
    u1, _ = spinors(E, p, nz, m); _, v2 = spinors(E, p, -nz, m)
    u3, _ = spinors(E, p, nf, m); _, v4 = spinors(E, p, -nf, m)
    bar = lambda x: np.conj(np.swapaxes(x, 2, 3)) @ g0
    e2 = 4 * np.pi * a; gz2 = e2 / (sw2 * (1 - sw2)); gV = T3 / 2 - Q * sw2; gA = T3 / 2 * np.ones_like(gV)
    t = -2 * p[:, None]**2 * (1 - c); S = rs**2
    B3, B2 = bar(u3), bar(v2)
    def cur(L, R):
        V = np.stack([L @ G @ R for G in GAM]); A = np.stack([L @ G @ G5 @ R for G in GAM]); return V, A
    V31, A31 = cur(B3, u1); V24, A24 = cur(B2, v4); V21, A21 = cur(B2, u1); V34, A34 = cur(B3, v4)
    out_t = lambda X, Y: np.einsum("ptca,ptbd->ptcdab", X, Y)   # X[s3,s1] Y[s2,s4]
    out_s = lambda X, Y: np.einsum("ptba,ptcd->ptcdab", X, Y)   # X[s2,s1] Y[s3,s4]
    P = lambda x: np.asarray(x)[:, None, None, None, None, None] if np.ndim(x) == 1 else np.asarray(x)[:, :, None, None, None, None]
    con = lambda f, X, Y: sum(MET[i] * f(X[i], Y[i]) for i in range(4))
    ex = lambda x: x[None, :, None, None, None]
    J31 = ex(gV) * V31 - ex(gA) * A31; J24 = ex(gV) * V24 - ex(gA) * A24
    J21 = ex(gV) * V21 - ex(gA) * A21; J34 = ex(gV) * V34 - ex(gA) * A34
    # q.J only gets the axial part: qbar slashed gamma5 -> 2 m gamma5
    P31, P24 = 2 * B3 @ G5 @ u1, 2 * B2 @ G5 @ v4; P21, P34 = 2 * B2 @ G5 @ u1, 2 * B3 @ G5 @ v4
    CF = 4 / 3 if Nc == 3 else 0.0
    M = P((4 * np.pi * as_ * CF + e2 * Q**2)[:, None] / t) * con(out_t, V31, V24)
    M = M - Nc * P(e2 * Q**2 / S) * con(out_s, V21, V34)
    long_ = gz2 * gA**2 * m**2 / mZ**2
    # longitudinal terms: -(q.J)(q.J)/M^2 ; signs fixed by q=p1-p3=p4-p2 (t) and q=p1+p2=p3+p4 (s)
    M = M + P(gz2[:, None] / (t - mZ[:, None]**2)) * con(out_t, J31, J24) - P(long_[:, None] / (t - mZ[:, None]**2)) * LT * out_t(P31, P24)
    M = M - Nc * (P(gz2 / (S - mZ**2)) * con(out_s, J21, J34) - P(long_ / (S - mZ**2)) * LS * out_s(P21, P34))
    hh = y**2 / 2
    M = M - P(hh[:, None] / (t - mh[:, None]**2)) * out_t(B3 @ u1, B2 @ v4) + Nc * P(hh / (S - mh**2)) * out_s(B2 @ u1, B3 @ v4)
    return M.reshape(M.shape[0], T, 4, 4)


def longitudinal_signs():
    """Fix LT, LS by contracting q with the axial currents numerically."""
    m = np.array([0.4]); E = np.array([1.0]); p = np.sqrt(E**2 - m**2)
    c = XG; s = np.sqrt(1 - c**2); T = len(c); nz = np.array([0 * c, 0 * c, 0 * c + 1]); nf = np.array([s, 0 * c, c])
    u1, _ = spinors(E, p, nz, m); _, v2 = spinors(E, p, -nz, m); u3, _ = spinors(E, p, nf, m); _, v4 = spinors(E, p, -nf, m)
    bar = lambda x: np.conj(np.swapaxes(x, 2, 3)) @ g0
    p1 = np.array([0 * c + E, 0 * c, 0 * c, 0 * c + p]); p3 = np.array([0 * c + E, p * s, 0 * c, p * c]); p2 = p1 * MET[:, None]; p4 = p3 * MET[:, None]
    sl = lambda L, R, q: sum(MET[i] * q[i][None, :, None, None] * (L @ GAM[i] @ G5 @ R) for i in range(4))
    a = sl(bar(u3), u1, p1 - p3); b = sl(bar(v2), v4, p1 - p3); d = sl(bar(v2), u1, p1 + p2); e = sl(bar(u3), v4, p1 + p2)
    r = [np.sum(np.conj(X) * Y).real / np.sum(abs(X)**2) for X, Y in ((2 * bar(u3) @ G5 @ u1, a), (2 * bar(v2) @ G5 @ v4, b), (2 * bar(v2) @ G5 @ u1, d), (2 * bar(u3) @ G5 @ v4, e))]
    chk = [np.max(abs(Y - k * X)) for k, (X, Y) in zip(r, ((2 * bar(u3) @ G5 @ u1, a), (2 * bar(v2) @ G5 @ v4, b), (2 * bar(v2) @ G5 @ u1, d), (2 * bar(u3) @ G5 @ v4, e)))]
    assert max(chk) < 1e-9
    return r[0] * r[1] / m[0]**2, r[2] * r[3] / m[0]**2


LT = LS = 1.0
LT, LS = longitudinal_signs()


def magic(M):
    """Average second stabiliser Renyi entropy (natural log, as in the paper) over 60 states and solid angle: (P,)."""
    psi = np.einsum("ptij,kj->ptki", M, STAB)
    psi = psi / np.linalg.norm(psi, axis=-1, keepdims=True)
    ev = np.einsum("ptki,qij,ptkj->ptkq", psi.conj(), PAULI, psi, optimize=True).real
    m2 = -np.log(np.sum(ev**4, axis=-1) / 4)
    return np.einsum("pt,t->p", m2.mean(axis=2), WG) / 2


V = 246.925
def running(mu):
    b = np.array([41 / 6, -19 / 6, -7.0])
    def f(t, x):
        g1, g2, g3, yt, yb, yl = x; k = 1 / (16 * np.pi**2); Tr = 3 * yt**2 + 3 * yb**2 + yl**2
        return [k * b[0] * g1**3, k * b[1] * g2**3, k * b[2] * g3**3,
                k * yt * (1.5 * yt**2 - 1.5 * yb**2 + Tr - 17 / 12 * g1**2 - 9 / 4 * g2**2 - 8 * g3**2),
                k * yb * (1.5 * yb**2 - 1.5 * yt**2 + Tr - 5 / 12 * g1**2 - 9 / 4 * g2**2 - 8 * g3**2),
                k * yl * (1.5 * yl**2 + Tr - 15 / 4 * g1**2 - 9 / 4 * g2**2)]
    r = solve_ivp(f, (0, np.log(mu / 91.188)), [0.35727, 0.65096, 1.2123, 0.967, 0.01630, 0.00994], rtol=1e-9, atol=1e-11)
    assert r.success
    g1, g2, g3, yt, yb, yl = r.y[:, -1]; sw2 = g1**2 / (g1**2 + g2**2)
    return dict(a=g2**2 * sw2 / (4 * np.pi), as_=g3**2 / (4 * np.pi), sw2=sw2, yt=yt, yb=yb, yl=yl, mh=125.20)


CH = {"t": (2 / 3, .5, 3), "u": (2 / 3, .5, 3), "d": (-1 / 3, -.5, 3), "l": (-1, -.5, 1)}
WEIGHT = {"t": 1, "u": 2, "d": 3, "l": 3}   # c like u; s,b like d; three charged leptons


def cost(rs, R, ch, **over):
    q = {**R, **over}; Q, T3, Nc = CH[ch]
    y = q["yt"] if ch == "t" else 1e-5
    mZ = V / 2 * np.sqrt(4 * np.pi * q["a"] / (np.asarray(q["sw2"]) * (1 - np.asarray(q["sw2"]))))
    return magic(amplitude(rs, np.asarray(y) * V / np.sqrt(2), Q, T3, Nc, q["a"], q["as_"], q["sw2"], y, q["mh"], mZ))


def main():
    out = {}
    R = running(1000.0)
    c = {"SM": cost(1e3, R, "t")[0], "no Higgs": cost(1e3, R, "t", mh=1e9)[0], "QCD only": cost(1e3, R, "t", as_=1e7)[0]}
    out["control_1TeV"] = {k: float(v) for k, v in c.items()}
    out["control_paper"] = {"SM": 0.298384, "no Higgs": 0.335687, "QCD only": 0.290433}
    print("control", out["control_1TeV"], "paper", out["control_paper"], R)
    assert all(abs(out["control_1TeV"][k] - v) < 2e-5 for k, v in out["control_paper"].items())
    if "--control" in sys.argv: return
    rng = np.random.default_rng(13114); N = 3000
    box = {"as_": (0.0, 0.25), "sw2": (0.02, 0.98), "yt": (0.0, 1.5)}
    for rs in (1e3, 1e4, 1e6):
        R = running(rs); r = {}
        one = {}
        for name, chs in (("as_", ["t"]), ("sw2", ["l"]), ("yt", ["t"]), ("as_", ["t", "u", "d"]), ("sw2", list(CH)), ("yt", list(CH))):
            g = np.linspace(*box[name], 401)
            tot = sum(WEIGHT[k] * np.concatenate([cost(rs, R, k, **{name: x}) if (k == "t" or name != "yt") else np.full(len(x), cost(rs, R, k)[0]) for x in np.array_split(g, 5)]) for k in chs)
            one[name + ":" + "+".join(chs)] = [float(g[np.argmin(tot)]), float(R[name])]
        r["one_at_a_time_min_vs_SM"] = one
        X = {k: rng.uniform(*b, N) for k, b in box.items()}
        tot = np.zeros(N); sm = 0.0
        for k in CH:
            tot += WEIGHT[k] * np.concatenate([cost(rs, R, k, **{n: x[i] for n, x in X.items()}) for i in np.array_split(np.arange(N), 30)])
            sm += WEIGHT[k] * cost(rs, R, k)[0]
        i = int(np.argmin(tot))
        r["SM_cost"] = float(sm / 9); r["fraction_of_random_points_cheaper_than_SM"] = float(np.mean(tot < sm))
        f = lambda x: sum(WEIGHT[k] * cost(rs, R, k, as_=x[0], sw2=x[1], yt=x[2])[0] for k in CH) / 9
        best = min((minimize(f, [X[n][j] for n in box], method="Nelder-Mead", bounds=list(box.values()), options=dict(xatol=1e-4, fatol=1e-7, maxiter=250)) for j in np.argsort(tot)[:3]), key=lambda z: z.fun)
        r["joint_minimum"] = dict(zip(box, map(float, best.x))); r["joint_cost"] = float(best.fun)
        r["SM_point"] = {n: float(R[n]) for n in box}
        d0 = lambda P: np.sqrt(sum(((np.asarray(P[n]) - best.x[j]) / (box[n][1] - box[n][0]))**2 for j, n in enumerate(box)))
        r["fraction_of_random_points_closer_to_minimum_than_SM"] = float(np.mean(d0(X) < d0(R)))
        out["%g GeV" % rs] = r; print(rs, json.dumps(r, indent=1), flush=True)
    json.dump(out, open("data/toe_pass13114_magic.json", "w"), indent=1)


if __name__ == "__main__":
    main()
