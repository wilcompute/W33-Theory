"""Pass 13157d: a world grown from a handful of texts.  Rules: a family that bulges into the future by more than LAG gets a newborn (reversible quiet birth, calm.py).
Two cures for the runaway of 13156: the tick follows the fastest wave (pitch x tick <= HOLD), and a birth is tried at several places; kept is the one after which the fastest wave of the world is slowest
(a newborn near the ball of a neighbour family makes a wave almost without inertia).  PICK=1: no choice, for comparison.
usage: small.py N0 SEED TMAX SECONDS"""
import copy
import json
import os
import sys
import time

import numpy as np
import toe_pass13155_whole as W
import toe_pass13157_calm as C

ANY = int(os.environ.get("ANY", 0))  # 1: births also where the front is uneven
VERBOSE = int(os.environ.get("VERBOSE", 0))
LAG, PICK, HOLD, BIG = float(os.environ.get("LAG", 0.1)), int(os.environ.get("PICK", 12)), float(os.environ.get("HOLD", 0.7)), float(os.environ.get("BIG", 0.02))


class Put:
    def __init__(s, c):
        s.c = c

    def dirichlet(s, a):
        return s.c

    def normal(s, size):
        return np.zeros(size)


def top(f):
    E, l, M, w, bad = W.spectrum(np.array(f.Y), np.array(sorted(f.T)))
    return (float(w[-1]) if len(w) else 0.0), bad


N0, seed, tmax, limit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
f = C.make(seed, 0.005, "calm", N0)
rng = np.random.default_rng(seed)
f.mended = []
if N0 == 5:
    f.unit = float(os.environ.get("FIRST", 40.0))  # unit of the first wave, a pure convention
f.base = np.diag(f.norm() * -f.sign).real.copy() if f.nw else np.zeros(0)
t, fast, rows, births, refused, start, why, broken, ref = 0.0, top(f)[0], [], 0, 0, time.time(), "time over", 0, None
while t < tmax and time.time() - start < limit:
    dt = min(BIG, HOLD / max(fast, 1e-9))
    f.dt = dt
    t += dt
    for u in rng.permutation(len(f.Y)):
        f.tent(int(u), t - f.t[u])
    level = np.ptp(f.t) < 1e-9
    for _ in range(3):
        near = {}
        for q in f.T:
            for u in q:
                near.setdefault(u, set()).update(q)
        late = {}
        for q in f.T:
            s = sum(f.Z[u] for u in q)
            late[q] = (np.arctanh(min(0.999999, s[0] / np.linalg.norm(s[1:]))) - max(f.t[u] for u in q)) if ANY or all(abs(f.t[a] - t) < 1e-9 for u in q for a in near[u]) else -1
        flat = [q for q in sorted(late, key=late.get, reverse=True) if late[q] > LAG]
        if not flat:
            break
        best = None
        for k in range(PICK):
            g = copy.deepcopy(f)
            g.quieten = False  # first only the list, the state later
            q = flat[min(k // 4, len(flat) - 1)]
            try:
                g.birth(q, Put(np.full(4, 0.25) if k % 4 == 0 else rng.dirichlet(np.full(4, 12.0))))
                if not g.finish(rng):
                    refused += 1
                    continue
                w, bad = top(g)
            except (AssertionError, np.linalg.LinAlgError):
                broken += 1
                refused += 1
                continue
            if bad == 0 and (best is None or w < best[0]):
                best = (w, g)
        if best is None:
            break
        try:
            best[1].quieten = True
            if best[1].slots:
                best[1].settle()
        except np.linalg.LinAlgError:
            f.mended.append(1.0)
            break
        fast, f = best
        births += 1
    if VERBOSE:
        print("t %.3f texts %d waves %d tick %.4f fastest %.1f norm %s" % (t, len(f.Y), f.nw - len(f.mem), dt, fast, np.round(np.linalg.eigvalsh(np.linalg.inv(f.inv()))[[0, -1]], 4) if f.nw else ""), flush=True)
    if f.mended and max(f.mended) > 1e-3:
        why = "rounding errors above .001"
        break
    if f.nw and t - (rows[-1]["t"] if rows else 0) > 0.0199:  # uneven front: against the quiet state with the texts' own times
        F = f.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
        if F["k"]:
            if ref is None:
                ref = float(np.linalg.eigvalsh(f.inv())[-1])
            f.mend(F)
            xi = f.waves(F)[0]
            r = np.diag(f.cov(xi, xi)) * 2 / np.diag(np.linalg.inv(F["V"].imag * f.sign))
            m = f.loudness(F)
            rows.append(dict(t=t, texts=len(f.Y), waves=F["k"], top=float(F["w"][-1]), ten=float(r[:10].mean()), middle=float(np.median(r)), loudest=float(r.max()), mean_all=m[0], least_norm=float(ref / np.linalg.eigvalsh(f.inv())[-1]), error=float(f.worst), tick=dt))
            if m[0] > 1e3 or m[2] < 0:
                print("away", m, f.mended[-3:])
                why = "calculation ran away"
                break
    if False:
        w, p = f.read()
        if len(w) and level:
            rows.append(dict(t=t, texts=len(f.Y), waves=len(w), top=float(w[-1]), ten=float(p[:10].mean()), middle=float(np.median(p)), loudest=float(p.max()), least_norm=f.least, error=float(f.worst), tick=dt))
            if f.least < 0.9 or p.max() > 1e6:
                print("away", m, f.mended[-3:])
                why = "calculation ran away"
                break
end = np.ptp(f.t)
for q in rows[:: max(1, len(rows) // 8)] + rows[-1:]:
    print({a: (float("%.4g" % b) if isinstance(b, float) else b) for a, b in q.items()})
print(sys.argv[1:], "pick", PICK, "reached t", round(t, 3), "texts", len(f.Y), "births", births, "refused tries", refused, "of these no block possible", broken, "ended", f.ended, "inherited", f.inherited, why, "largest repair %.0e" % max(f.mended, default=0), "seconds", round(time.time() - start), "fastest wave", round(fast, 1), "bulge now", round(max(late.values()), 3))
json.dump(dict(args=sys.argv[1:], pick=PICK, lag=LAG, reached=t, texts=len(f.Y), births=births, refused=refused, ended=f.ended, inherited=f.inherited, mended=f.mended, why=why, fastest=fast, rows=rows), open(f"../data/toe_pass13157_small_{N0}_{seed}_{PICK}{'_any' if ANY else ''}_{LAG:g}_{BIG:g}{os.environ.get('FIRST', '')}.json", "w"), indent=1)
