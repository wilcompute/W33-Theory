r"""Pass 12771 (4): can a qutrit processor see the 12J gap?  Ramsey protocol on the 2x2-torus Z3 gauge-Higgs model (unitary gauge, 12 link qutrits).
The cheapest excitation (Pass 12770) is a flat 4-link configuration |f> costing 12J.  Both |0> and |f> are product states, so
(|0> + |f>)/sqrt2 is a 4-qutrit GHZ-type state (1 single-qutrit + 3 two-qutrit gates).  Evolve with H(h) by second-order Trotter steps
(8 three-qutrit diagonal plaquette gates = 32 two-qutrit gates, plus single-qutrit link phases and X + X^dag rotations), then read the relative
phase arg(<0|psi> <psi|f>) = Delta * t.  Reference: exact evolution (scipy expm_multiply on the sparse H).
For SM-code (K/J = 49/12) and Golay (K/J = 1036) vertices at h/K = 0.1 and 0.3: extracted Delta vs Trotter step dt, the largest dt with
error < 5 %, the two-qutrit gate count, and the Ramsey contrast for two-qutrit error rates 1.3e-2 (light-shift qutrit gate, Hrmo et al. 2023)
and 1e-3.
usage: py -3 analysis/explore_pass12771_trotter.py"""
import json, math, os, itertools, time
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply, eigsh, LinearOperator
from scipy.linalg import expm
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12770_round.py"), encoding="utf-8").read()
part = src.split("def torus22():")[1].split("def ground(")[0]
G = dict(np=np, math=math, itertools=itertools)
exec("def torus22():" + part, G)
NL, F, seam = G["torus22"](); plaq, link = G["model"](NL, F, seam)
dim = 3 ** NL
digits = np.indices([3] * NL).reshape(NL, -1)
flat = np.isclose(plaq, len(F))
nz = (digits != 0).sum(0)
cand = np.where(flat & (nz == 4))[0]
f_idx = int(cand[0]); n_flat4 = len(cand)
print(f"flat 4-link configurations: {n_flat4}; using index {f_idx} = {digits[:, f_idx].tolist()}", flush=True)
# sparse electric term
rows, cols = [], []
stride = [3 ** (NL - 1 - a) for a in range(NL)]
base = np.arange(dim)
for a in range(NL):
    d = digits[a]
    for s in (1, -1):
        rows.append(base); cols.append(base + ((d + s) % 3 - d) * stride[a])
Xsum = sp.csr_matrix((np.ones(2 * NL * dim), (np.concatenate(rows), np.concatenate(cols))), shape=(dim, dim))
XX = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float)
e0v = np.zeros(dim, complex); e0v[0] = 1; efv = np.zeros(dim, complex); efv[f_idx] = 1
psi0 = (e0v + efv) / math.sqrt(2)


def phase_slope(ts, amps0, ampsf):
    ph = np.unwrap(np.angle(amps0 * np.conj(ampsf)))
    A = np.vstack([ts, np.ones_like(ts)]).T
    return float(np.linalg.lstsq(A, ph, rcond=None)[0][0])


def trotter(diag, h, dt, ts):
    Ux = expm(1j * dt * h * XX); half = np.exp(-0.5j * dt * diag)
    psi = psi0.copy(); t = 0.0; a0, af = [], []
    for T in ts:
        n = int(round((T - t) / dt))
        for _ in range(n):
            psi = half * psi; X = psi.reshape([3] * NL)
            for a in range(NL):
                X = np.moveaxis(np.tensordot(Ux, X, axes=([1], [a])), 0, a)
            psi = half * X.reshape(-1)
        t += n * dt; a0.append(psi[0]); af.append(psi[f_idx])
    return np.array(a0), np.array(af)


out = {"n_flat4": n_flat4, "f_config": digits[:, f_idx].tolist(), "rows": []}
for name, r in (("SM code", 49 / 12), ("Golay g/D=0.1", 1035.72241183)):
    J = 1 / r; diag = -2 * plaq - 2 * J * link; Delta0 = 12 * J
    for h in (0.1, 0.3):
        H = sp.diags(diag) - h * Xsum
        T = math.pi / Delta0
        dts = (0.05, 0.1, 0.2, 0.4) if name == "SM code" else (0.2, 0.4, 0.8, 1.6)
        lcm = max(dts)
        ts = np.arange(1, 17) * (T / 16)
        ts = np.round(ts / lcm) * lcm
        ts = ts[ts > 0]
        t0 = time.time()
        ex = expm_multiply(-1j * H, psi0, start=0.0, stop=float(ts[-1]), num=len(ts) + 1, endpoint=True)
        tg = np.linspace(0, ts[-1], len(ts) + 1)
        ex_s = phase_slope(tg[1:], ex[1:, 0], ex[1:, f_idx])
        contrast_exact = float(2 * abs(ex[-1, 0] * np.conj(ex[-1, f_idx])))
        res = []
        for dt in dts:
            a0, af = trotter(diag, h, dt, ts)
            s = phase_slope(ts, a0, af)
            nsteps = int(round(ts[-1] / dt)); n2 = 32 * nsteps + 6
            res.append(dict(dt=dt, Delta=s, rel_err=abs(s - ex_s) / abs(ex_s), steps=nsteps, two_qutrit_gates=n2,
                            contrast_eps_1p3em2=(1 - 1.3e-2) ** n2, contrast_eps_1em3=(1 - 1e-3) ** n2))
        ok = [x for x in res if x["rel_err"] < 0.05]
        best = max(ok, key=lambda x: x["dt"]) if ok else None
        out["rows"].append(dict(code=name, h=h, Delta_bare_12J=Delta0, Delta_exact=ex_s, T=float(ts[-1]), contrast_exact_noiseless=contrast_exact,
                                trotter=res, best=best))
        print(f"{name:14s} h/K={h}: 12J {Delta0:.5f}, exact Ramsey slope {ex_s:.5f} (T = {ts[-1]:.1f}, noiseless contrast {contrast_exact:.3f}); "
              + "; ".join(f"dt {x['dt']}: {x['Delta']:.5f} ({100*x['rel_err']:.1f}%, {x['two_qutrit_gates']} 2q gates)" for x in res)
              + (f" -> best dt {best['dt']}: contrast {best['contrast_eps_1p3em2']:.2e} @1.3e-2, {best['contrast_eps_1em3']:.3f} @1e-3" if best else " -> none")
              + f"  ({time.time()-t0:.0f}s)", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12771_trotter.json"), "w"), indent=1)
