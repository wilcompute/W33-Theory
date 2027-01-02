"""Pass 13206 G: neutrino masses and mixing for members with lengths.  partners N = small changes of the field (toe_pass13204_nu.py, there only ranks).  Y = coupling (lepton doublet) x H_u x N with all fields at stand-in length one.
 partners get masses M from a source not computed here: M = random symmetric complex table (thirty or so partners, all alike).  light masses  m = Y M^-1 Y^T.  mixing against the charged leptons of the same member.
 usage: file index draws"""
import sys, json
import numpy as np
import toe_pass13206_complex as C
Z = C.Z
def changes(s):
    sh = 1; var = [(("f", j), m) for j in range(6) for m in Z.MC[2, (sh - Z.W[j]) % 3]] + [(("f", 6), m) for m in Z.MC[1, 0]] + [(("g", 6), m) for m in Z.MC[2, sh]]; eq = {m: i for i, m in enumerate(Z.MC[3, sh])}; R = np.zeros((len(eq), len(var)), complex); w = np.array([Z.nr(m) for _, m in var])
    for a, ((k, j), m) in enumerate(var):
        for n, x in (s.g[j] if k == "f" else s.f[6]).items(): R[eq[Z.add(m, n)], a] += x
    return var, C.NULL(R * w, 1e-10).conj() * w       # rows: changes of length one, in true coefficients
def coupling(s, T):
    var, N = changes(s); ix, B = T["b0"]; L = T["V"][1:] @ B; A = np.zeros((3, len(var)), complex)
    for a, ((k, j), m) in enumerate(var):
        if k == "f":
            for (i, n), b in ix.items():
                if i == j: A[:, a] += L[:, b] * s.F.get(Z.add(m, n), 0)
    return A @ N.T, len(N)
def light(Y, E, r, n):
    B = np.linalg.svd(E)[2].conj().T; o = []          # columns tau, mu, e
    for _ in range(n):
        k = Y.shape[1]; a = r.normal(size=(k, k)) + 1j * r.normal(size=(k, k)); m = Y @ np.linalg.solve(a + a.T, Y.T); W = np.linalg.svd(m)[2].conj().T; d = np.linalg.svd(m, compute_uv=False); U = np.abs(B.conj().T @ W) ** 2      # columns heavy to light
        e3 = U[2, 0]; o.append((d[1] / d[0], d[2] / d[0], e3, U[2, 1] / (1 - e3), U[1, 0] / (1 - e3)))
    return np.array(o)
def run(y, n, seed=5):
    s = C.member(np.array(y["power"]), np.array(y["dice"])); T = C.tables(s); Y, k = coupling(s, T); sv = np.linalg.svd(Y, compute_uv=False); q = light(Y, T["E"], np.random.default_rng(seed), n); med = np.exp(np.median(np.log(q), axis=0)); near = np.mean((q[:, 0] > .1) & (q[:, 0] < .4) & (q[:, 2] < .045) & (q[:, 3] > .2) & (q[:, 3] < .45) & (q[:, 4] > .35) & (q[:, 4] < .65)); return dict(changes=k, Y=(sv / sv[0]).tolist(), median=dict(zip(("m2m3", "m1m3", "s13", "s12", "s23"), med.tolist())), low=np.quantile(q, .1, axis=0).tolist(), high=np.quantile(q, .9, axis=0).tolist(), near=float(near), cost=y["cost"])
if __name__ == "__main__":
    import glob
    T = "C:/Users/wiljd/AppData/Local/Temp/"; f = sys.argv[1]; L = json.load(open(f)); L = L if isinstance(L, list) else [L]; o = []
    for y in L: x = run(y, 2000); o.append(x); print(x["changes"], "Y", np.round(x["Y"], 4), {k: round(v, 4) for k, v in x["median"].items()}, "10% ", np.round(x["low"], 3), "90%", np.round(x["high"], 3), "near", x["near"], flush=True)
    r = np.random.default_rng(1); q = light(r.normal(size=(3, 30)) + 1j * r.normal(size=(3, 30)), np.eye(3), r, 2000); print("control, no structure: median", np.round(np.median(q, axis=0), 3)); json.dump(dict(rows=o, control=np.median(q, axis=0).tolist()), open("../data/toe_pass13206_nu.json", "w"), indent=1)
