"""Pass 13169 C: repair by two witnesses for continuous fields.  |sum of hands|^2 = sum over pairs of hands.  With hands of finite sharpness k
(amplitude exp(k cos/2 ...)) the odds are a mixture over pairs (i,j) of the ordinary force-field odds with only these two loops: draw a pair with its weight, then the
link from the usual heat bath.  Hands: loops through the link + its own old value.  Fields: angle (light, U(1)) or unit quaternion (weak force, SU(2)).
all=1: every hand multiplies (usual field, Wilson).   usage: light.py U1|SU2 d L steps seed k,k,.. [all | number of witnesses]"""
import json, os, sys
from collections import Counter
from itertools import combinations_with_replacement
from math import factorial
import numpy as np
from scipy.special import i0e, i1e
HERE = os.path.dirname(os.path.abspath(__file__)); s = lambda F, k, ax: np.roll(F, -k, ax)


def qm(a, b):
    w, x, y, z = a[..., 0], a[..., 1], a[..., 2], a[..., 3]; W, X, Y, Z = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([w*W-x*X-y*Y-z*Z, w*X+x*W+y*Z-z*Y, w*Y-x*Z+y*W+z*X, w*Z+x*Y-y*X+z*W], -1)


CJ = np.array([1, -1, -1, -1.])
def mul(a, b): return a * b if a.dtype == complex else qm(a, b)
def inv(a): return a.conj() if a.dtype == complex else a * CJ


def ask(U, m, d):
    """value each loop asks for: X with X*(rest)=1"""
    o = []
    for n in range(d):
        if n == m: continue
        o.append(mul(mul(U[n], s(U[m], 1, n)), inv(s(U[n], 1, m)))); a = s(U[n], -1, n); o.append(mul(mul(inv(a), s(U[m], -1, n)), s(s(U[n], -1, n), 1, m)))
    return np.stack(o)


def draw(V, k, r):
    """V = sum of asked values; odds exp(k <X,V>)"""
    if V.dtype == complex: return np.exp(1j * (np.angle(V) + r.vonmises(0, np.maximum(k * abs(V), 1e-9))))
    a = np.linalg.norm(V, axis=-1); b = np.maximum(k * a, 1e-9); c = np.zeros(a.shape); todo = np.ones(a.shape, bool)
    while todo.any():                                        # Creutz / Kennedy-Pendleton
        q = r.random((3,) + a.shape); lam = -(np.log(1 - q[0]) + np.cos(2 * np.pi * q[1]) ** 2 * np.log(1 - q[2])) / (2 * b); u = r.random(a.shape); big = b > 1.5
        kp = big & (u ** 2 <= 1 - lam) & (lam < 1); e = 1 + np.log(q[0] + (1 - q[0]) * np.exp(-2 * b)) / b; cr = ~big & (u ** 2 <= 1 - e ** 2)
        c = np.where(todo & kp, 1 - 2 * lam, np.where(todo & cr, e, c)); todo &= ~(kp | cr)
    v = r.normal(size=a.shape + (3,)); v *= (np.sqrt(np.maximum(1 - c ** 2, 0)) / np.linalg.norm(v, axis=-1))[..., None]
    return qm(np.concatenate([c[..., None], v], -1), V / np.maximum(a, 1e-12)[..., None])


def run(G, d, L, steps, seed, k, al=False, wit=2):
    r = np.random.default_rng(seed); U = np.ones((d,) + (L,) * d, complex) if G == "U1" else np.zeros((d,) + (L,) * d + (4,));
    if G != "U1": U[..., 0] = 1
    par = np.indices((L,) * d).sum(0) % 2; tr = []
    for t in range(steps):
        for m in range(d):
            for q in (0, 1):
                A = ask(U, m, d)
                if al: V = A.sum(0)
                else:
                    A = np.concatenate([A, U[m][None]]); h = len(A); V = None; best = None      # witnesses: q of h hands with repetition
                    for c in combinations_with_replacement(range(h), wit):
                        mult = factorial(wit)
                        for v in Counter(c).values(): mult //= factorial(v)
                        v2 = sum(A[i] for i in c); b = k * (abs(v2) if G == "U1" else np.linalg.norm(v2, axis=-1)); lw = (np.log(i0e(b)) if G == "U1" else np.log(i1e(b + 1e-9) / (b + 1e-9))) + b + np.log(mult) - np.log(-np.log(r.random(b.shape)))
                        if V is None: V, best = v2, lw
                        else: w_ = lw > best; best = np.where(w_, lw, best); V = np.where(w_ if G == "U1" else w_[..., None], v2, V)
                X = draw(V, k, r); pick = par == q; U[m] = np.where(pick if G == "U1" else pick[..., None], X, U[m])
        if t >= steps // 2 and t % 4 == 0:
            tr_ = (lambda a: a.real) if G == "U1" else (lambda a: a[..., 0]); pl = np.mean([tr_(mul(inv(a), U[m])).mean() for m in range(d) for a in ask(U, m, d)])
            def line(m, n):
                a = U[m]
                for i in range(1, n): a = mul(a, s(U[m], i, m))
                return a
            W = {}
            for a, b_ in ((1, 1), (1, 2), (2, 2), (2, 3), (3, 3)): X, Y = line(0, a), line(1, b_); W[a, b_] = tr_(mul(mul(X, s(Y, a, 0)), mul(inv(s(X, b_, 1)), inv(Y)))).mean()
            po = [line(m, L) for m in range(d)]; pol = np.mean([abs(np.take(x, 0, m).mean()) if G == "U1" else abs(np.take(x, 0, m)[..., 0].mean()) for m, x in enumerate(po)])
            row = [pl, pol] + [W[z] for z in ((1, 1), (1, 2), (2, 2), (2, 3), (3, 3))]
            if G == "U1":                                     # monopoles: flux out of small cubes
                th = np.angle(U); wr = lambda x: (x + np.pi) % (2 * np.pi) - np.pi; F = lambda a, b: wr(th[a] + s(th[b], 1, a) - s(th[a], 1, b) - th[b]); f01, f12, f02 = F(0, 1), F(1, 2), F(0, 2)
                row.append(abs(np.round((s(f01, 1, 2) - f01 + s(f12, 1, 0) - f12 - s(f02, 1, 1) + f02) / (2 * np.pi))).mean())
            tr.append(row)
    a = np.mean(tr, 0); w = np.maximum(a[2:7], 1e-9); chi = lambda x: float(x)
    return dict(field=G, d=d, L=L, seed=seed, sharp=k, all_hands=al, witnesses=None if al else wit, loop=float(a[0]), around=float(a[1]), pull22=chi(-np.log(w[2] * w[0] / w[1] ** 2)), pull33=chi(-np.log(w[4] * w[2] / w[3] ** 2)), monopoles=float(a[7]) if G == "U1" else None)


if __name__ == "__main__":
    G, d, L, st, sd = sys.argv[1], *map(int, sys.argv[2:6]); al = sys.argv[7:] == ['all']; wt = 2 if al or len(sys.argv) < 8 else int(sys.argv[7]); rows = [run(G, d, L, st, sd, float(k), al, wt) for k in sys.argv[6].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13169_light_{G}_{d}_{L}_{sd}{'_all' if al else f'_w{wt}'}.json", "w"), indent=1)
    for q in rows: print(G, d, L, "all" if al else wt, q["sharp"], f"loop={q['loop']:.3f} around={q['around']:.3f} pull={q['pull22']:.3f} {q['pull33']:.3f} mono={q['monopoles'] if q['monopoles'] is None else round(q['monopoles'], 4)}")
