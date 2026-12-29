"""Pass 13132c: does an uneven start leave less room for records, or less for life?
 room : exact one-field universes (Kasner, field strength q; q^2=2/3 is even growth).  Events since the start n ~ t^(2-4q/sqrt6), mean face area ~ t^(2/3): room ~ n^power.
 life : learning worlds of 13129d (no given care) with the same number of places, 1600, in different shapes: 40x40, 10x160, 4x400, 2x800.  48000 rounds."""
import json, inspect, numpy as np, sympy as sp
from multiprocessing import Pool
import toe_pass13129_rate as A
from toe_pass13126_lock import fresh, L
src = open(A.__file__, encoding="utf-8").read(); src = src[src.index("@njit(cache=True)\ndef run("):src.index("side = 40")].replace("cache=True", "").replace("def run(S, O, H, K, side,", "def run(S, O, H, K, high, side,").replace("N = side * side", "N = high * side").replace("% side) * side", "% high) * side"); exec(src, A.__dict__); run = A.run; lv = A.lv


def room():
    q = sp.symbols("q", positive=True); p = sp.simplify(sp.Rational(2, 3) / (2 - 4 * q / sp.sqrt(6))); return [dict(q=str(v), power=str(sp.nsimplify(sp.simplify(p.subs(q, v)))), value=float(p.subs(q, v))) for v in (0, sp.Rational(1, 2), sp.Rational(7, 10), sp.sqrt(sp.Rational(2, 3)))], bool(sp.diff(p, q).subs(q, .3) > 0)


def one(j):
    a, b, s = j; N = a * b; r = np.random.default_rng([s, 6]); S, O, H, K = fresh(N); G = np.zeros(L, np.int64); G[:3] = 7, 2, 4; f = r.random(N) < .1; S[f] = G; O[f] = -1; lev = np.full(N, -1); h = []
    for t in range(160):
        run(S, O, H, K, a, b, .003, .03, .04, 0., 300, 1000 * s + t, 1, False, lev)
        if t % 4 == 3: live = (S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L)); l = np.array([lv(x, False) for x in S[live]]); h.append([float(live.mean()), float((l >= 3).mean()) if live.any() else 0., float((l == 5).mean()) if live.any() else 0.])
    return dict(high=a, wide=b, seed=s, history=h)


if __name__ == "__main__":
    print(room()); J = [(a, 1600 // a, s) for s in range(8) for a in (40, 10, 4, 2)]
    with Pool(2) as P: R = P.map(one, J, chunksize=1)
    json.dump(dict(room=room()[0], worlds=R), open("data/toe_pass13132_uneven.json", "w"))
    for a in (40, 10, 4, 2): G = [np.array(r["history"]) for r in R if r["high"] == a]; print(a, 1600 // a, "life", [round(float(h[-5:, 0].mean()), 2) for h in G], "round when half are at top", [int((np.argmax(h[:, 2] > .5) + 1) * 1200) if (h[:, 2] > .5).any() else None for h in G], "level>=3", [int((np.argmax(h[:, 1] > .5) + 1) * 1200) if (h[:, 1] > .5).any() else None for h in G])
