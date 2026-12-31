"""Pass 13160c: put grains into a closed random world and let light alone say how space bends.
At the narrowest moment nothing moves.  Light passing a grain picks up the phase  m x (time that passes at the grain)  (13159: nothing else is put in).  Darkness of all loops through one text and its next moment gives one rule per text:
    sum over pairs at v of (wish of the pair) = 8 pi G m_v .
This is n rules for the lengths.  Answer asked for in the plainest form: every length grows in proportion to numbers u at its two ends.
Smooth law (Einstein, no motion): lengths x (1 + 2u) :  laplace u + 3 u = -2 pi G rho.   On a closed round world this has NO answer unless the weights balance:  sum m_v Y_v = 0.
usage: balance.py N SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from toe_pass13151_rule import sphere


def rules(Y, T, h=1e-24):
    """d(rule at v)/d(length of e), at the moment of rest the rule is the missing angle of space.  rule_v = sum over pairs e at v of  (missing angle at e) x (reach of v along e)"""
    n = len(Y)
    E = sorted({tuple(sorted(p)) for q in T for p in combinations(q.tolist(), 2)})
    at = {e: k for k, e in enumerate(E)}
    l0 = np.array([np.arccos(Y[a] @ Y[b]) for a, b in E])

    def miss(l):
        """round blocks of space (curvature 1): sum of angles around each pair"""
        s = np.zeros(len(E), complex)
        L = np.zeros((len(T), 4, 4), complex)
        for a, b in combinations(range(4), 2):
            L[:, a, b] = L[:, b, a] = l[[at[tuple(sorted((q[a], q[b])))] for q in T.tolist()]]
        G = np.cos(L)
        I = np.linalg.inv(G)
        for a, b in combinations(range(4), 2):
            c, d = [z for z in range(4) if z not in (a, b)]
            th = np.arccos(-I[:, c, d] / np.sqrt(I[:, c, c] * I[:, d, d]))
            np.add.at(s, [at[tuple(sorted((q[a], q[b])))] for q in T.tolist()], th)
        return 2 * np.pi - s

    H = np.zeros((len(E), len(E)))
    for q in T:  # local derivative, block by block
        ids = [at[tuple(sorted(p))] for p in combinations(q.tolist(), 2)]
        for z, e in enumerate(ids):
            L = np.zeros((4, 4), complex)
            for (a, b), k in zip(combinations(range(4), 2), ids):
                L[a, b] = L[b, a] = l0[k] + (1j * h if k == e else 0)
            I = np.linalg.inv(np.cos(L))
            for (a, b), k in zip(combinations(range(4), 2), ids):
                c, d = [y for y in range(4) if y not in (a, b)]
                H[k, e] -= (np.arccos(-I[c, d] / np.sqrt(I[c, c] * I[d, d]))).imag / h
    return np.array(E), l0, H, float(abs(miss(l0)).max())


if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    E, l, H, flat = rules(Y, T)
    a, b = E.T
    # reach of a text along a pair on the round world: tan(l/2)
    C = np.zeros((N, len(E)))
    C[a, np.arange(len(E))] = C[b, np.arange(len(E))] = np.tan(l / 2)
    U = np.zeros((len(E), N))
    U[np.arange(len(E)), a] = U[np.arange(len(E)), b] = 2 * np.tan(l / 2)  # length change = (u_a + u_b) x 2 tan(l/2)
    R = C @ H @ U  # R u = 8 pi G m
    s, v = np.linalg.eigh((R + R.T) / 2)
    o = np.argsort(abs(s))
    out = dict(texts=N, seed=seed, flat=flat, unsymmetric=float(abs(R - R.T).max() / abs(R).max()), smallest=np.abs(s[o[:7]]).tolist())
    q = np.linalg.qr(Y)[0]
    out["four_empty_directions_are_Y"] = float(np.linalg.svd(q.T @ v[:, o[:4]])[1].min())
    def answer(m):
        r = 8 * np.pi * m  # G = 1
        u = v[:, o[4:]] @ ((v[:, o[4:]].T @ r) / s[o[4:]])
        return u, float(np.linalg.norm(R @ u - r) / np.linalg.norm(r))
    one = np.zeros(N); one[0] = 1
    out["one_grain_leftover"] = answer(one)[1]
    out["one_grain_leftover_expected"] = float(np.linalg.norm(q @ (q.T @ one)))
    # two equal grains: at 0 and spread over the texts around the opposite point so that weights balance
    d = np.arccos(np.clip(-Y @ Y[0], -1, 1)); near = np.argsort(d)[:5]
    from scipy.optimize import nnls
    w, left = nnls(Y[near].T, -Y[0]); m = one.copy(); m[near] += w
    if left > 1e-9:
        near = np.argsort(d)[:14]; w, left = nnls(Y[near].T, -Y[0]); m = one.copy(); m[near] += w
    u, bad = answer(m)
    out["balanced_leftover"], out["weights_other_side"] = bad, w[w > 0].round(3).tolist()
    # smooth answer: u = f / sin x with f'' + 4 f = 0, so one grain gives (1 - x/pi) cos 2x / (2 sin x); sum over all grains (right only when weights balance), plus free pushes Y
    D = np.arccos(np.clip(Y @ Y.T, -1, 1))
    src = np.where(m > 0)[0]
    with np.errstate(divide="ignore", invalid="ignore"):
        g = (1 - D / np.pi) * np.cos(2 * D) / (2 * np.sin(D))
    x = D[0]
    use = D[src].min(0) > 2.0 * np.median(l)
    want = (g[:, src] * m[src]).sum(1)
    fit = np.c_[want[use], Y[use]]
    c, *_ = np.linalg.lstsq(fit, u[use], rcond=None)
    out["strength_against_Einstein"] = float(c[0])
    out["used"] = int(use.sum())
    out["scatter"] = float(np.std(u[use] - fit @ c) / np.std(u[use] - Y[use] @ c[1:]))
    out["want"] = [float(z) for z in want[1:]]
    out["curve"] = [[float(p), float(z)] for p, z in sorted(zip(x[1:], (u - Y @ c[1:])[1:]))]
    out.pop("want")
    out["smooth"] = [[float(p), float(z)] for p, z in zip(x[use], want[use])]
    print({k: z for k, z in out.items() if k not in ("curve", "want", "smooth")})
    json.dump(out, open(f"../data/toe_pass13160_balance_{N}_{seed}.json", "w"), indent=1)
