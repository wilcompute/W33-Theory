r"""Pass 12778 (4): can the multiplet-transfer protocol be made ~1000x cheaper?
Gate count = (transfer time pi / 2|t_ab|) / dt x 32.  The transfer time is set by the tunnelling t_ab between the flat configurations f_a, f_b,
which arises at fourth order in the transverse field h, while dt is limited by the plaquette scale and h.  Scan h with the exact Loewdin
H_eff of the 243-state flat manifold (same machinery as Pass 12776): t_ab(h), detuning, the resonant-cluster isolation, and the implied
gate count at a Trotter step dt(h) = 0.2 x 0.3 / h (fixed dt * h, i.e. fixed first commutator).  Also the lower bound
gates >= (largest energy / t_ab) that any product-formula or qubitization scheme on the microscopic model must pay.
usage: py -3 analysis/explore_pass12778_hscan.py"""
import json, math, os, io, contextlib, time, sys
import numpy as np
from scipy.linalg import eigh
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12776_lowdin.py"), encoding="utf-8").read().split("t0 = time.time()")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12776_lowdin.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
plaq, link, JG, ia, ib, mult, nP = (G[k] for k in ("plaq", "link", "JG", "ia", "ib", "mult", "nP"))
FIELDS_IDX = None
hs = [float(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [0.3, 0.4, 0.5, 0.6]
diag = -2 * plaq - 2 * JG * link
out = dict(rows=[])
for h in hs:
    t0 = time.time(); G["h"] = h
    w, v, Hs = G["spectrum"](diag)
    t_ab = float(Hs[ia, ib]); eps = float(Hs[ia, ia] - Hs[ib, ib])
    # resonant-cluster transfer (Pass 12776 isolation measure): restrict to states coupled to a or b with |detuning| < 4|t_ab|
    ew, ev = eigh(Hs)
    T = math.pi / abs(2 * t_ab); ts = np.linspace(0, 3 * T, 3000)
    Pb = np.abs((ev[ib] * ev[ia])[None, :] @ np.exp(-1j * np.outer(ew, ts))) ** 2
    near = [j for j in range(nP) if j not in (ia, ib) and (abs(Hs[ia, j]) > 0.2 * abs(t_ab) or abs(Hs[ib, j]) > 0.2 * abs(t_ab))]
    Emax = float(np.abs(diag).max() + 2 * h * 12)
    dt = 0.2 * 0.3 / h
    gates = 32 * T / dt
    row = dict(h=h, t_ab=t_ab, eps=eps, partners=len(near), max_Pb_243=float(Pb.max()), T_transfer=T, dt=dt, gates=gates,
               eps_gate_half=math.log(2) / gates, energy_ratio_bound=Emax / abs(t_ab), seconds=time.time() - t0)
    out["rows"].append(row)
    print(f"h={h}: t_ab {t_ab:.4e} eps {eps:.2e} partners {len(near)} max P_b(243) {Pb.max():.3f}; T {T:.0f}, dt {dt:.3f}, gates {gates:.2e} "
          f"(eps/gate {row['eps_gate_half']:.1e}); E_max/t_ab {row['energy_ratio_bound']:.1e} ({row['seconds']:.0f}s)", flush=True)
    np.save(os.path.join(ROOT, "data", f"explore_pass12778_heff_h{h}.npy"), Hs)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12778_hscan.json"), "w"), indent=1)
r = out["rows"]
if len(r) > 1:
    p = np.polyfit(np.log([x["h"] for x in r]), np.log([abs(x["t_ab"]) for x in r]), 1)
    out["t_ab_power"] = float(p[0]); print(f"t_ab ~ h^{p[0]:.2f}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12778_hscan.json"), "w"), indent=1)
