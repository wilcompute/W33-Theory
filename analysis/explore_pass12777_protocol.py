r"""Pass 12777 (4): the phase-field transfer protocol on the full 2x2-torus Golay model (531441 states), not the 243-state H_eff.
Start from the product state |f_a>, add the single-qutrit diagonal fields found in Pass 12776 (lambda = -0.02 x [link l = 0] on links
4, 1, 7 and twice on 10), second-order Trotter at dt = 0.2 and 0.4, read P_b(t) up to t = 1900.  Also the bare run over the same window for
reference.  Reports max P_b, time of the maximum, two-qutrit gates (32 per step), and the gate-error budget for a 50 % success floor.
usage: py -3 analysis/explore_pass12777_protocol.py"""
import json, math, os, io, contextlib, time
import numpy as np
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("# sparse electric term")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
plaq, link, digits, cand, NL, dim = (G[k] for k in ("plaq", "link", "digits", "cand", "NL", "dim"))
XX = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)
JG = 1 / 1035.72241183; h = 0.3
a = int(cand[0]); b = next(int(c) for c in cand[1:] if ((digits[:, c] - digits[:, a]) % 3 != 0).sum() == 4)
FIELDS = [(4, 0, -0.02), (1, 0, -0.02), (7, 0, -0.02), (10, 0, -0.04)]
base = -2 * plaq - 2 * JG * link
withf = base + sum(lam * (digits[l] == v) for l, v, lam in FIELDS)
out = dict(fields=FIELDS, runs=[])
for label, diag, dt in (("fields", withf, 0.2), ("fields", withf, 0.4), ("bare", base, 0.4)):
    t0 = time.time(); Ux = expm(1j * dt * h * XX); half = np.exp(-0.5j * dt * diag)
    psi = np.zeros(dim, complex); psi[a] = 1; n = int(round(1900 / dt)); every = max(1, int(round(10 / dt))); ts, Pb = [], []
    for s in range(1, n + 1):
        psi = half * psi; X = psi.reshape([3] * NL)
        for ax in range(NL):
            X = np.moveaxis(np.tensordot(Ux, X, axes=([1], [ax])), 0, ax)
        psi = half * X.reshape(-1)
        if s % every == 0:
            ts.append(s * dt); Pb.append(float(abs(psi[b]) ** 2))
    k = int(np.argmax(Pb)); steps = int(round(ts[k] / dt))
    row = dict(label=label, dt=dt, max_Pb=Pb[k], t_max=ts[k], steps=steps, two_qutrit_gates=32 * steps,
               eps_for_half=float(-math.log(0.5) / (32 * steps)), ts=ts, Pb=Pb)
    out["runs"].append(row)
    print(f"{label} dt={dt}: max P_b {Pb[k]:.3f} at t={ts[k]:.0f}; {32*steps} two-qutrit gates; error per gate for 50% success {row['eps_for_half']:.1e} ({time.time()-t0:.0f}s)", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12777_protocol.json"), "w"), indent=1)
