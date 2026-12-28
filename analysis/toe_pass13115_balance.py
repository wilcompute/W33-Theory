"""Pass 13115: blank memory + records = constant, for every reversible law (classical or quantum).

B = sum_k (log d_k - S_k): blankness.  I = sum_k S_k - S_total: correlations (records).  B + I = sum log d_k - S_total,
and S_total does not change.  Exact check on five three-valued cells and on a six-qubit history; irreversible control.
"""
import json, numpy as np
rng = np.random.default_rng(13115); d, n = 3, 5
H = lambda p: float(-(p[p > 1e-300] * np.log2(p[p > 1e-300])).sum())
def parts(P):
    s = [H(P.sum(axis=tuple(j for j in range(n) if j != k))) for k in range(n)]; return n * np.log2(d) - sum(s), sum(s) - H(P.ravel())
def run(rev, blank, steps=60):
    P = np.ones(1)
    for k in range(n): q = np.array([1.0, 0, 0]) if k < blank else rng.dirichlet(np.ones(3)); P = np.multiply.outer(P, q)
    P = P.reshape([d] * n); out = [parts(P)]
    for _ in range(steps):
        i, j = rng.choice(n, 2, replace=False); Q = np.moveaxis(P, (i, j), (0, 1)).reshape(9, -1); m = rng.permutation(9) if rev else rng.integers(0, 9, 9)
        R = np.zeros_like(Q); np.add.at(R, m, Q); P = np.moveaxis(R.reshape([d, d] + [d] * (n - 2)), (0, 1), (i, j)); out.append(parts(P))
    return np.array(out)
out = {}
for b in (0, 2, 4):
    x = run(True, b); t = x.sum(1); assert np.ptp(t) < 1e-9 and x.min() > -1e-9
    out[f"reversible, {b} blank cells"] = dict(total_bits=float(t[0]), records_start=float(x[0, 1]), records_max=float(x[:, 1].max()), drift=float(np.ptp(t)))
x = run(False, 2); out["irreversible, 2 blank cells"] = dict(total_start=float(x[0].sum()), total_end=float(x[-1].sum()))
P = np.full([d] * n, d**-n); assert abs(sum(parts(P))) < 1e-9; out["uniformly random"] = 0.0
import toe_pass13114_records as r
q = []
for t in np.linspace(0, 6, 25):
    v = (r.C * np.exp(-1j * r.E * t)) @ r.U.T; s = 0
    for k in range(6): m = np.moveaxis(v.reshape([2] * 6), k, 0).reshape(2, -1); s += float(r.ent((m @ m.conj().T)[None])[0])
    q.append((6 - s, s))
q = np.array(q); assert np.ptp(q.sum(1)) < 1e-9; out["six qubits"] = dict(blank_at_beginning=float(q[0, 0]), records_at_beginning=float(q[0, 1]), records_max=float(q[:, 1].max()), total=6.0)
json.dump(out, open("data/toe_pass13115_balance.json", "w"), indent=1); print(json.dumps(out, indent=1))
