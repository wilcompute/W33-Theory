"""Pass 13208 B: refit of the two cubics member with lengths along the hidden field (harmonic waves, inherited or balanced).  the length matrices W change slowly, so: compute W, keep it, search strengths and dice with the fast tables, compute W again, repeat.  the number that counts is the one just after W is recomputed."""
import sys, json, time
import numpy as np
import toe_pass13208_lengths as L
A, C = L.A, L.C; K = [a for a in C.ALL if a != "Vtd"]
def whites(M, T, n, sd, k):
    s = L.Eq(M, n, sd, k, 300) if k else A.Space(M, n, sd); W = {}
    for c in range(3): ix, X = M.tens(c); W["t%d" % c] = A.white(A.gram(A.harmonic(*A.tens(s, c, ix, X))))
    for c in (0, 1): ix, X = M.bars(c); X = T["V"][1:] @ X if c == 0 else X; W["b%d" % c] = A.white(A.gram(A.harmonic(*A.fives(s, c, ix, X))))
    return W
num = lambda T, W: C.numbers(W["t2"] @ T["U"] @ W["t1"].T, W["t2"] @ T["D"] @ W["b1"].T, W["t0"] @ T["E"] @ W["b0"].T)
def cost(x): r = np.array([abs(np.log10(x[a] / C.ALL[a])) for a in K]); return np.sqrt((r ** 2).mean()) + .3 * r.max()
worst = lambda x: float(10 ** max(abs(np.log10(x[a] / C.ALL[a])) for a in K))
if __name__ == "__main__":
    k, seed, limit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); r = np.random.default_rng(seed); b = json.load(open("../data/toe_pass13205_evolve.json"))[0]; u, g = np.array(b["power"]), np.concatenate([b["dice"], np.zeros(400)]); t0 = time.time(); hist = []; best = None; h = .06; tried = 0; nd = 7 + 90
    while time.time() - t0 < limit:
        M = C.member(u, g); T = C.tables(M); W = whites(M, T, 50, 3, k); x = num(T, W); hist.append([worst(x), float(cost(x))]); print(k, seed, "round", len(hist), "true worst x%.2f" % worst(x), {a: "%.2g" % x[a] for a in K}, round(time.time() - t0), flush=True)
        if best is None or cost(x) < best[0]: best = (cost(x), u.copy(), g.copy(), {a: float(v) for a, v in x.items()})
        else: u, g, h = best[1].copy(), best[2].copy(), h / 1.5; continue
        c = cost(x)
        for _ in range(25):
            du, dg = h * r.normal(size=7), np.zeros(800); dg[:nd] = h * r.normal(size=nd)
            for s in (1, -1):
                tried += 1; y = cost(num(C.tables(C.member(u + s * du, g + s * dg)), W))
                if y < c: c, u, g = y, u + s * du, g + s * dg; break
            if time.time() - t0 > limit: break
    M = C.member(best[1], best[2]); T = C.tables(M); chk = num(T, whites(M, T, 60, 9, k)); print("best, other points: worst x%.2f" % worst(chk)); json.dump(dict(k=k, seed=seed, tried=tried, hist=hist, worst=worst(best[3]), check=worst(chk), power=best[1].tolist(), dice=best[2].tolist(), x=best[3], x_check={a: float(v) for a, v in chk.items()}), open("../data/toe_pass13208_refit_%d_%d.json" % (k, seed), "w"))
