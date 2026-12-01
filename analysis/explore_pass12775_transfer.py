r"""Pass 12775 (3): the cheapest circuit that resolves the 12-fold multiplet splitting (Golay vertices, h/K = 0.3).
Pass 12774: the multiplet is 6 decoupled tunnelling pairs (f_a, f_b), split by delta = 1.50e-3 K (fourth order), J-independent.  Instead of
a Ramsey phase (T = 2 pi / delta), prepare the product state |f_a> and watch population transfer P_b(t) = A sin^2(delta t / 2): the first
maximum is at T = pi / delta, and no entangled state preparation is needed.  Second-order Trotter steps with dt = 0.2, 0.4, 0.8, 1.6 (the
Floquet multiplet splitting may survive large dt); fit delta per dt; two-qutrit gates = 32 x steps to T = pi / delta.
usage: py -3 analysis/explore_pass12775_transfer.py"""
import json, math, os, io, contextlib, time
import numpy as np
from scipy.linalg import expm
from scipy.optimize import curve_fit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("# sparse electric term")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
plaq, link, digits, cand, NL, dim = (G[k] for k in ("plaq", "link", "digits", "cand", "NL", "dim"))
XX = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)
JG = 1 / 1035.72241183; h = 0.3
a = int(cand[0]); b = next(int(c) for c in cand[1:] if ((digits[:, c] - digits[:, a]) % 3 != 0).sum() == 4)
diag = -2 * plaq - 2 * JG * link
delta_pert = 1.5e-3
T = math.pi / delta_pert * 1.25
out = dict(pair=[digits[:, a].tolist(), digits[:, b].tolist()], h=h, J=JG, delta_perturbative=delta_pert, rows=[])
for dt in (1.6, 0.8, 0.4, 0.2):
    t0 = time.time(); Ux = expm(1j * dt * h * XX); half = np.exp(-0.5j * dt * diag)
    psi = np.zeros(dim, complex); psi[a] = 1
    n = int(round(T / dt)); every = max(1, n // 40); ts, Pb, Pa = [], [], []
    for s in range(1, n + 1):
        psi = half * psi; X = psi.reshape([3] * NL)
        for ax in range(NL):
            X = np.moveaxis(np.tensordot(Ux, X, axes=([1], [ax])), 0, ax)
        psi = half * X.reshape(-1)
        if s % every == 0:
            ts.append(s * dt); Pb.append(abs(psi[b]) ** 2); Pa.append(abs(psi[a]) ** 2)
    ts, Pb = np.array(ts), np.array(Pb)
    f = lambda t, A, w: A * np.sin(w * t / 2) ** 2
    (A, w), _ = curve_fit(f, ts, Pb, p0=[max(Pb.max(), 0.1), delta_pert])
    steps = int(math.ceil(math.pi / abs(w) / dt))
    out["rows"].append(dict(dt=dt, delta=abs(w), amplitude=A, max_Pb=float(Pb.max()), steps_to_first_max=steps, two_qutrit_gates=32 * steps,
                            ts=ts.tolist(), Pb=Pb.tolist()))
    print(f"dt {dt}: fitted delta {abs(w):.4e} (perturbative {delta_pert:.2e}), transfer amplitude {A:.3f}, max P_b {Pb.max():.3f}; "
          f"first maximum after {steps} steps = {32*steps} two-qutrit gates  ({time.time()-t0:.0f}s)", flush=True)
ref = out["rows"][-1]["delta"]
for r in out["rows"]:
    r["rel_to_dt0p2"] = abs(r["delta"] - ref) / ref
ok = [r for r in out["rows"] if r["rel_to_dt0p2"] < 0.05]
out["best"] = min(ok, key=lambda r: r["two_qutrit_gates"]) if ok else None
print("best (within 5% of dt = 0.2):", {k: v for k, v in (out["best"] or {}).items() if k not in ("ts", "Pb")}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12775_transfer.json"), "w"), indent=1)
