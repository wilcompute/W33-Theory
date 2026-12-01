r"""Pass 12772 (4): a cheaper protocol for the deconfined-regime (Golay) gap -- J amplification.
The Ramsey slope Delta(h, J) = 12 J Z(h, J): the cost of Pass 12771 came from T ~ pi/(12J) with dt set by K and h.  If the renormalisation
Z = Delta / 12J is flat in J while J << K (the scan of Pass 12771 puts the sharp-crossover regime at K/J >~ 16), one can run at J' = A J,
divide by A, and cut the gate count by A.  Exact Ramsey slopes (expm_multiply) for A = 1, 4, 16, 64 at h/K = 0.1 and 0.3; Trotter dt and
two-qutrit gate counts at each A; break-even two-qutrit error eps* = ln 2 / N2 (Ramsey contrast 1/2).
usage: py -3 analysis/explore_pass12772_amplify.py"""
import json, math, os, sys, io, contextlib, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("out = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
plaq, link, Xsum, psi0, f_idx, phase_slope, trotter = (G[k] for k in ("plaq", "link", "Xsum", "psi0", "f_idx", "phase_slope", "trotter"))
JG = 1 / 1035.72241183
out = {"rows": []}
for h in (0.1, 0.3):
    for A in (1, 4, 16, 64):
        J = A * JG; diag = -2 * plaq - 2 * J * link; H = sp.diags(diag) - h * Xsum
        T = math.pi / (12 * J); t0 = time.time()
        ex = expm_multiply(-1j * H, psi0, start=0.0, stop=T, num=17, endpoint=True)
        tg = np.linspace(0, T, 17)
        s = phase_slope(tg[1:], ex[1:, 0], ex[1:, G["f_idx"]])
        Z = s / (12 * J)
        best = None
        for dt in (1.6, 0.8, 0.4, 0.2):
            n = max(1, int(round(T / dt))); dte = T / n
            ts = np.linspace(dte, n * dte, n)[:: max(1, n // 16)]
            ts = np.round(ts / dte) * dte
            a0, af = trotter(diag, h, dte, ts)
            st = phase_slope(ts, a0, af)
            if abs(st - s) / abs(s) < 0.05:
                best = dict(dt=dte, steps=n, Delta=st, rel_err=abs(st - s) / abs(s)); break
        n2 = 32 * best["steps"] + 6 if best else None
        row = dict(h=h, A=A, J=J, T=T, Delta_exact=s, Z=Z, trotter=best, two_qutrit_gates=n2,
                   eps_break_even=(math.log(2) / n2) if n2 else None)
        out["rows"].append(row)
        print(f"h/K={h} A={A:3d}: J={J:.5f}, Delta={s:.6f}, Z = Delta/12J = {Z:.4f}; "
              + (f"dt {best['dt']:.2f} x {best['steps']} steps -> {n2} 2q gates, break-even eps {math.log(2)/n2:.1e}" if best else "no dt <= 1.6 within 5%")
              + f"  ({time.time()-t0:.0f}s)", flush=True)
for h in (0.1, 0.3):
    rs = [r for r in out["rows"] if r["h"] == h]
    out[f"Z_spread_h{h}"] = max(r["Z"] for r in rs[:3]) - min(r["Z"] for r in rs[:3])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12772_amplify.json"), "w"), indent=1)
