"""Pass 13187 A: where does the ratio cubic cost / force come from?
 (1) E8 parent.  matter (27,3) inside E8; energy of two fields in different planes = g^2 |[P1,P2]|^2 * 2 + g^2 P1.P2 (commutator squared, as for a force in ten dimensions).  compare state by state with the law of 13185: ratio l.
 (2) drift of l between the strong gravity scale and the circle for a law of this kind: d ln l / d ln E = (30 l - 104 - 2 b) g^2 / (16 pi^2), b = coefficient of the force (table of cases).
 (3) without the E8 relation: one loop flow of n spinless 27 with the three possible quartic costs; does any fixed value of cost / force exist?"""
import itertools, json
import numpy as np
from scipy.optimize import fsolve
import toe_pass13186_full as F
import toe_pass13180_law as L
def parent():
    s = np.sqrt(2 / (F.ROOT[0] @ F.ROOT[0])); r, w = F.ROOT * s, F.W27 * s; f = np.array([[1, 1], [-1, 1], [0, -2]]) / np.sqrt([2, 6]); a = np.array([x - y for x in f for y in f if x is not y and abs(x - y).max() > 0])
    M = [(k, n, np.r_[w[k], f[n]]) for k in range(27) for n in range(3)]; R = np.array([np.r_[x, 0, 0] for x in r] + [np.r_[np.zeros(6), x] for x in a] + [m[2] for m in M] + [-m[2] for m in M]); key = {tuple(np.round(x, 6) + 0.) for x in R}
    bad = 0; seen = {}; WS = {tuple(np.round(-z, 6) + 0.) for z in w}
    for (k, n, x), (q, m, y) in itertools.product(M, M):
        t = float(tuple(np.round(w[k] + w[q], 6) + 0.) in WS)
        merge = tuple(np.round(x + y, 6) + 0.) in key; comm = 2 * .5 * merge                     # 2 g^2 |N|^2, |N|^2 = 1/2 for roots of length^2 1
        law = 1. * t * (n != m) + (1 / 6 + .5 * (k == q) - .5 * t) + (.5 * (n == m) - 1 / 6)       # l = 1: cubic + E6 exchange + family exchange
        bad += abs(comm + (x @ y) / 2 - law) > 1e-9; seen[(int(t), k == q, n == m)] = round(comm + (x @ y) / 2, 6)
    return dict(roots=len(key), closed=all(abs(x @ x - 2) < 1e-9 for x in R), mismatches=int(bad), ratio=1.0, costs={"merge %d same label %d same family %d" % tuple(map(int, k)): v for k, v in seen.items()})
def drift(l, b, g2=.373, span=np.log(6.65e17 / 3.12e17), n=400):
    for _ in range(n): l *= np.exp(-(30 * l - 104 - 2 * b) * g2 / 16 / np.pi ** 2 * span / n)
    return float(l)
X = L.compact(L.algebra()); X = 1j * X; _g = np.einsum("aij,bji->ab", X, X).real; _w, _v = np.linalg.eigh(_g); T = np.einsum("ab,aij->bij", _v / np.sqrt(_w / 3), X)   # tr T T = 3
def inv(p):                                                               # p: n x 27
    G = p.conj() @ p.T; D = np.einsum("ijk,fi,gj->fgk", L.d, p, p); return np.array([np.trace(G).real ** 2, (abs(G) ** 2).sum(), (abs(D) ** 2).sum() / 4])
def hess(p, c, h=1e-3):                                                   # real second derivatives, exact for quartics by polarisation: use analytic pieces
    n = len(p); G = p.conj() @ p.T; N = n * 27; I = np.eye(27); v = p.reshape(-1); tr = np.trace(G).real
    # V_{z* z} and V_{z* z*}
    A = c[0] * (2 * tr * np.eye(N) + 2 * np.outer(v, v.conj())); B = c[0] * 2 * np.outer(v, v)
    P = p.T @ p.conj(); A = A + c[1] * 2 * (np.kron(np.eye(n), P) + np.kron(G.T, I)); B = B + c[1] * 2 * np.einsum("fj,gi->figj", p, p).reshape(N, N)
    J = np.einsum("ijk,gj->igk", L.d, p); K = np.einsum("fgk->fgk", np.einsum("ijk,fi,gj->fgk", L.d, p, p)); dF = np.einsum("fh,igk->hifgk", np.eye(n), J) + np.einsum("gh,ifk->hifgk", np.eye(n), J); W = dF.reshape(N, -1)
    A = A + c[2] / 4 * (W.conj() @ W.T); S = np.einsum("ijk,fgk->fgij", L.d, K.conj()); B = B + (c[2] / 4 * 2 * S.transpose(0, 2, 1, 3).reshape(N, N)).conj()
    return A, B
def beta(c, n, g2=1., ps=None):                                          # 16 pi^2 dV/dt without the force's own running
    r = np.random.default_rng(3); rows, y = [], []
    for _ in range(6):
        p = (r.normal(size=(n, 27)) + 1j * r.normal(size=(n, 27))) * (r.random((n, 27)) < .4) ; A, B = hess(p, c); q = np.einsum("aij,fj->afi", T, p); M = g2 * 2 * np.einsum("afi,bfi->ab", q.conj(), q).real; v = inv(p)
        rows.append(v); y.append((A.conj() * A).sum().real + (B.conj() * B).sum().real + 1.5 * (M * M).sum() - 12 * 26 / 3 * g2 * (v @ c))
    s, res, *_ = np.linalg.lstsq(np.array(rows), np.array(y), rcond=None); return s, float(abs(np.array(rows) @ s - y).max() / abs(np.array(y)).max())
def flow(n):                                                              # right side is quadratic in the costs: read it off from 10 points
    mon = lambda c: np.array([1, *c, c[0] ** 2, c[1] ** 2, c[2] ** 2, c[0] * c[1], c[0] * c[2], c[1] * c[2]]); P = np.random.default_rng(7).normal(size=(12, 3)); Q = np.linalg.lstsq(np.array([mon(c) for c in P]), np.array([beta(c, n)[0] for c in P]), rcond=None)[0]; return lambda c: mon(c) @ Q
def fixed(f, b, starts=400):
    r = np.random.default_rng(1); out = []
    for _ in range(starts):
        z, i, ok, m = fsolve(lambda c: f(c) - 2 * b * np.array(c), r.normal(size=3) * 10 ** r.uniform(-1, 1), full_output=True)
        if ok == 1 and abs(f(z) - 2 * b * z).max() < 1e-7 and not any(np.allclose(z, x, atol=1e-5) for x in out): out.append(z)
    return [x.tolist() for x in out]
if __name__ == "__main__":
    o = dict(parent=parent(), drift={str(b): drift(1., b) for b in (-36, -27, -18, 0, 12)}, window=[.9727, 1.18346], fixed_ratio={str(b): (104 + 2 * b) / 30 for b in (-36, -27, -18, 0)})
    n = 2; p = np.random.default_rng(0).normal(size=(n, 27)) + 1j * np.random.default_rng(9).normal(size=(n, 27)); c = np.array([.3, -.2, .7]); A, B = hess(p, c); u = np.random.default_rng(5).normal(size=(n, 27)) + 1j * np.random.default_rng(6).normal(size=(n, 27)); h = 1e-3; num = (inv(p + h * u) @ c + inv(p - h * u) @ c - 2 * inv(p) @ c) / h ** 2; U = u.reshape(-1); o["second_derivative_check"] = float(abs(num - 2 * (U.conj() @ A @ U + (U.conj() @ B @ U.conj())).real) / abs(num)); o["closure"] = beta(c, n)[1]
    fl = {n: flow(n) for n in (1, 2, 3)}; o["flow_alone"] = {"n %d b %d" % (n, b): fixed(fl[n], b) for n in fl if n > 1 for b in (-40, -20, 0, 40)}; print(json.dumps(o, indent=0)); json.dump(o, open("../data/toe_pass13187_ratio.json", "w"), indent=1)
