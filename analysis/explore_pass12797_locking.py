r"""Pass 12797 (5): frame locking as a dynamical question.
The code's colour frame g (in SU(3)) relative to the Polyakov-line eigenframe fluctuates with weight exp(lambda Re tr g) (lambda = locking
stiffness; lambda = 0: generic frame, lambda -> inf: locked).  Holonomy seen by the code: U = g D g^dag with D = diag(eigenvalues) drawn from the
deformed Haar ensemble Haar x exp(h Re tr P) (h sets <P_3>).  Sampling: g = exp(i sigma H), H traceless GUE (sigma^2 ~ 1/lambda for large lambda), plus the Haar (lambda = 0) endpoint.
Annealed loop amplitude C(lambda, h) = |E[f(g D g^dag)]|, f = sum_v amp_v prod U_kk.
Questions: where does the crossover generic -> locked happen, and in which regime does the code sector see T1 (fundamental onset) vs T2 (sextet)?
usage: py -3 analysis/explore_pass12797_locking.py"""
import json, os, io, contextlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12792_torus.py"), encoding="utf-8").read().split("zd = np.array")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12792_torus.py"), "__name__": "t"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
CJ = G["CJ_terms"]; rng = np.random.default_rng(97)
def haar(n):
    z = (rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3))) / np.sqrt(2); q, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=1, axis2=2); q = q * (d / abs(d))[:, None, :]
    return q / (np.linalg.det(q) ** (1 / 3))[:, None, None]
N = 40000
P = haar(N); ev = np.linalg.eigvals(P); trP = ev.sum(1)
def near_identity(n, sig):
    A = rng.normal(size=(n, 3, 3)) + 1j * rng.normal(size=(n, 3, 3)); H = (A + np.conj(np.transpose(A, (0, 2, 1)))) / 2
    H -= (np.trace(H, axis1=1, axis2=2) / 3)[:, None, None] * np.eye(3); w, V = np.linalg.eigh(H)
    return V @ (np.exp(1j * sig * w)[:, :, None] * np.conj(np.transpose(V, (0, 2, 1))))
f_locked = np.array([CJ(e) for e in ev]); rows = []
sigs = [0.0, 0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, "haar"]
fs = {}
for sig in sigs:
    g = haar(N) if sig == "haar" else near_identity(N, sig)
    U = g @ (ev[:, :, None] * np.conj(np.transpose(g, (0, 2, 1))))
    fs[sig] = (np.array([CJ(np.diagonal(u)) for u in U]), float(np.trace(g, axis1=1, axis2=2).real.mean() / 3))
for h in (0.0, 1.0, 2.0, 3.0, 4.0):
    wh = np.exp(h * trP.real); wh /= wh.sum(); P3 = float((wh * trP).sum().real / 3)
    for sig in sigs:
        ff, ov = fs[sig]; rows.append(dict(h=h, P3=P3, sigma=sig, lam_equiv=(None if sig in (0.0, "haar") else 1 / sig ** 2), C=float(abs((wh * ff).sum())), g_overlap=ov, ess=float(1 / (wh ** 2).sum())))
json.dump(dict(rows=rows), open(os.path.join(ROOT, "data", "explore_pass12797_locking.json"), "w"), indent=1)
hs = sorted({r["h"] for r in rows})
print("sigma: ", [r["sigma"] for r in rows if r["h"] == 0])
for h in hs:
    rr = [r for r in rows if r["h"] == h]
    print("h %.0f P3 %.3f C:" % (h, rr[0]["P3"]), [round(r["C"], 3) for r in rr], " ess_min", int(min(r["ess"] for r in rr)), " <tr g>/3", [round(r["g_overlap"], 2) for r in rr][:1] + [round(r["g_overlap"], 2) for r in rr][-3:])
