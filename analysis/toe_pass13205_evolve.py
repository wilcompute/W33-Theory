"""Pass 13205 J: one member that fits all measured numbers at once.  now everything may move: seven strengths, both cubics, and the free numbers of the field.  a child differs a little from its parent and replaces it if it fits better.
 cost = rms miss (powers of ten) over eight numbers + .5 * shortfall of the lightest coloured five below 1e-3 of the heaviest + .1 * the worst single miss.   existence, not prediction: there are many more free numbers than measured ones."""
import sys, json, glob, time
import numpy as np
import toe_pass13205_fast as Q
import toe_pass13205_hunt as H
T = "C:/Users/wiljd/AppData/Local/Temp/"
class Dice:
    """gives stored normal numbers in order"""
    def __init__(s, g): s.g, s.i = g, 0
    def normal(s, size=None):
        n = 1 if size is None else int(np.prod(size)); v = s.g[s.i:s.i + n]; s.i += n
        if len(v) < n: v = np.concatenate([v, np.random.default_rng(1).normal(size=n - len(v))])
        return float(v[0]) if size is None else v.reshape(size)
NULL = Q.Z.null; OM = {}
def steady(A, *k):
    """a basis of the null space that moves continuously with A: the one closest to a fixed random frame"""
    B = NULL(A, *k); n = B.shape
    if 0 in n: return B
    if n not in OM: OM[n] = np.random.RandomState(n[0] * 1000 + n[1]).normal(size=n)
    U, _, V = np.linalg.svd(OM[n] @ B.T); return U @ V @ B
def one(u, g):
    Z = Q.Z; keep = Q.member
    def member(w, seed):
        Z.null = steady
        try: F = {m: g[i] * a for i, (m, a) in enumerate(zip(Q.FIX + Q.OPT, w))}; d = Dice(g[7:]); return Z.M(F, d), np.random.default_rng(1)
        finally: Z.null = NULL
    Q.member = member
    try: return Q.one(10 ** u, -1)
    finally: Q.member = keep
def worst(x): return max(abs(float(np.log10(x[k] / H.ALL[k]))) for k in H.ALL)
def cost(x): return H.miss(x) + .5 * max(0., np.log10(1e-3 / max(x["colour"], 1e-16))) + .1 * worst(x)
if __name__ == "__main__":
    part, secs = int(sys.argv[1]), float(sys.argv[2]); r = np.random.default_rng(part + 50); best = (9.,); t0 = time.time(); tried = 0
    if len(sys.argv) > 3: y = json.load(open(T + "evolve_%s.json" % sys.argv[3])); g, u = np.array(y["dice"]), np.array(y["power"]); x = one(u, g); best = (cost(x), g, u, x)          # go on from a saved member
    while len(sys.argv) < 4 and time.time() - t0 < secs * .2:          # many starts at the two knob point
        g, u = r.normal(size=400), np.array([-2, -3.5, 0, -2, -2, 0, -2.]); tried += 1
        try: x = one(u, g)
        except (ValueError, IndexError, np.linalg.LinAlgError): continue
        if x["bars"] == [4, 3] and cost(x) < best[0]: best = (cost(x), g, u, x)
    c, g, u, b = best; print("start of", tried, "%.3f" % c, flush=True); h = .25; n = a = 0; t0 = time.time()
    while time.time() - t0 < secs and worst(b) > np.log10(1.25):
        t = h * r.uniform(.2, 1.5); m = r.random(400) < .5; G = np.where(m, np.cos(t) * g + np.sin(t) * r.normal(size=400), g); U = u + r.normal(size=7) * t * (r.random(7) < .5); U = np.clip(U - U.max(), -6, 0); n += 1
        try: x = one(U, G)
        except (ValueError, IndexError, np.linalg.LinAlgError): continue
        if x["bars"] != [4, 3]: continue
        d = cost(x)
        if d < c: g, u, b, c = G, U, x, d; a += 1; h = min(h * 1.25, .6)
        else: h = max(h * .97, .02)
        if n % 20 == 0: json.dump(dict(b, seed=-1, cost=c, miss=H.miss(b), worst=10 ** worst(b), steps=n, accepted=a, power=u.tolist(), dice=g.tolist()), open(T + "evolve_%d.json" % part, "w"))
        if n % 25 == 0: print(n, a, "%.3f worst x%.2f colour %.1e" % (c, 10 ** worst(b), b["colour"]), {k: "%.2g" % b[k] for k in H.ALL}, flush=True)
    json.dump(dict(b, seed=-1, cost=c, miss=H.miss(b), worst=10 ** worst(b), steps=n, accepted=a, power=u.tolist(), dice=g.tolist()), open(T + "evolve_%d.json" % part, "w")); print("end", n, a, "%.3f worst x%.2f colour %.1e Vtb %.3f" % (c, 10 ** worst(b), b["colour"], b["Vtb"]), {k: "%.2g" % b[k] for k in H.ALL})
