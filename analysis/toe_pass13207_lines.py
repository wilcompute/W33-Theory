"""Pass 13207 D: all straight lines on the space of two cubics, and the string sum over them.
 a line = two points  (1,0,b), (0,1,b')  : 8 unknowns, 8 equations.  J = determinant of the 8 x 8 derivative.  the string weight of a line is  Pf / J,  Pf = (2 x 2 determinant of the visible field) x (hidden field);  total degree 6, just below the degree at which the sum could fail to vanish.
 visible determinant: V(-1) has a zero mode on the line exactly when it vanishes.   the sum is done with the true visible part and random polynomials of degree 4 in the Pluecker numbers for the hidden part, and with a control of degree too high."""
import os, sys, json, itertools, math
import numpy as np
import toe_pass13206_complex as C
Z = C.Z; M3 = Z.MO[3]; EX = np.array(M3)
def coef(f): c = np.zeros(len(M3), complex); ix = {m: i for i, m in enumerate(M3)}; [c.__setitem__(ix[m], a) for m, a in f.items()]; return c
TS = np.exp(2j * np.pi * np.arange(4) / 4)          # four points on the line give the four coefficients
def system(c, B):
    """B (n,2,4) -> equations (n,8), derivative (n,8,8)"""
    n = len(B); P = np.concatenate([np.broadcast_to(np.eye(2), (n, 2, 2)), B], 2); z = P[:, 0][:, None] + TS[None, :, None] * P[:, 1][:, None]; pw = np.ones((4,) + z.shape, complex)
    for k in (1, 2, 3): pw[k] = pw[k - 1] * z
    mono = lambda e: np.prod([pw[e[:, i], :, :, i] for i in range(6)], axis=0)          # (mon, n, 4)
    F = np.einsum("am,mnt->nat", c, mono(EX)); D = np.zeros((n, 2, 4, 6), complex)
    for i in range(6): e = EX.copy(); k = e[:, i].copy(); e[:, i] = np.maximum(k - 1, 0); D[..., i] = np.einsum("am,m,mnt->nat", c, k, mono(e))
    J = np.concatenate([D[..., 2:], TS[None, None, :, None] * D[..., 2:]], 3); W = np.fft.fft(np.eye(4)) / 4; F = np.einsum("nat,kt->nak", F, W); J = np.einsum("natj,kt->nakj", J, W); return F.reshape(n, 8), J.reshape(n, 8, 8)
def find(p, secs=40, seed=0, batch=3000, want=1053, start=None):
    import time
    c = np.stack([coef(f) for f in p]); r = np.random.default_rng(seed); S = np.zeros((0, 2, 4), complex) if start is None else start; t = time.time()
    while time.time() - t < secs and len(S) < want:
        B = (r.normal(size=(batch, 2, 4)) + 1j * r.normal(size=(batch, 2, 4))) * np.exp(r.normal(size=(batch, 2, 1))) * np.exp(.7 * r.normal(size=(batch, 1, 4))); ok = np.ones(batch, bool)
        with np.errstate(all="ignore"):
            for k in range(40):
                F, J = system(c, B); x = np.linalg.solve(J + 1e-13 * np.eye(8), F[..., None])[..., 0]; L = np.linalg.norm(x, axis=1); x *= np.minimum(1, 1.5 / np.maximum(L, 1e-30))[:, None]; B = B - x.reshape(-1, 2, 4); g = np.isfinite(B).all((1, 2)) & (np.abs(B).max((1, 2)) < 1e4); B = B[g]
                if not len(B): break
            F, J = system(c, B); q = np.abs(F).max(1) < 1e-8 * (1 + np.abs(B).max((1, 2))) ** 3; B = B[q]
        for b in B:
            if not len(S) or np.abs(S - b).max((1, 2)).min() > 1e-6 * (1 + np.abs(b).max()): S = np.concatenate([S, b[None]])
    return c, S
PL = list(itertools.combinations(range(6), 2))
def pluck(B): P = np.concatenate([np.broadcast_to(np.eye(2), (len(B), 2, 2)), B], 2); return np.stack([P[:, 0, i] * P[:, 1, j] - P[:, 0, j] * P[:, 1, i] for i, j in PL], 1)
if __name__ == "__main__":
    sd = int(sys.argv[1]); s = C.member(np.zeros(7), np.random.default_rng(sd).normal(size=800)); f = "C:/Users/wiljd/AppData/Local/Temp/lines_%d.npy" % sd; c, S = find(s.p, float(sys.argv[2]), sd + 100, start=np.load(f) if os.path.exists(f) else None); F, J = system(c, S); d = np.linalg.det(J); q = pluck(S); r = np.random.default_rng(5); lin = lambda n: np.prod([q @ (r.normal(size=15) + 1j * r.normal(size=15)) for _ in range(n)], axis=0); o = dict(seed=sd, lines=len(S), smallest=float(np.abs(d).min()), deg={})
    for n in range(0, 9): v = lin(n) / d; o["deg"][n] = float(abs(v.sum()) / np.abs(v).sum())
    print(o); json.dump(o, open("../data/toe_pass13207_lines_%d.json" % sd, "w"), indent=1); np.save("C:/Users/wiljd/AppData/Local/Temp/lines_%d.npy" % sd, S)
