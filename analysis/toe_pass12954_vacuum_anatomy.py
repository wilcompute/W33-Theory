"""Pass 12954: anatomy of the concentrated magnetic Higgs vacua (why rank <= 2, is s2 a modulus)."""
from pathlib import Path
src = Path(__file__).with_name("toe_pass12954_localized_higgs.py").read_text()
exec(src.split("# 1. Pure maximiser")[0])
import json

def kernel_at(x0):
    """Normalised charge-2 coherent state (reproducing kernel) at point x0."""
    k = (sections(np.array([x0]), 2, seeds2) @ V)[0].conj()
    return k / np.linalg.norm(k)

res = dict(b0=[], kernel=None)
# Kernel states: Yukawa rank, L4.
ks = []
for _ in range(20):
    x0 = rng.random(4)
    kk = kernel_at(x0)
    ks.append(dict(L4=Lp(kk, 4)[0], sv=sv(kk).tolist()))
res["kernel"] = dict(L4_range=[min(k["L4"] for k in ks), max(k["L4"] for k in ks)],
                     s2_max=max(k["sv"][1] for k in ks), s3_max=max(k["sv"][2] for k in ks))
print(res["kernel"], flush=True)

# Maximisers at b=0: s2 distribution, energy spread, peak structure.
sol = solve(0.0, 40)
E = np.array([v for v, _ in sol])
peaks = []
for v, h in sol:
    dens = np.abs(Hg @ h) ** 2
    # best single-kernel overlap over grid points
    order = np.argsort(dens)[::-1][:200]
    ov = []
    for i in order[:60]:
        ov.append(abs(np.vdot(kernel_at(x[i]), h)))
    # two-kernel fit: project h on span of kernels at the two best separated grid maxima
    i1 = order[0]
    far = [i for i in order if np.min(np.abs(((x[i] - x[i1] + .5) % 1) - .5).sum()) > .3] if False else \
          [i for i in order if np.linalg.norm(((x[i] - x[i1] + .5) % 1) - .5) > .3]
    two = None
    if far:
        K = np.column_stack([kernel_at(x[i1]), kernel_at(x[far[0]])])
        Q, _ = np.linalg.qr(K)
        two = float(np.linalg.norm(Q.conj().T @ h))
    peaks.append(dict(E=v, s=sv(h).tolist(), best_kernel_overlap=float(max(ov)), two_kernel_overlap=two,
                      peak_ratio=float(dens[far[0]] / dens[i1]) if far else None))
res["b0"] = peaks
print("E spread", E.max() - E.min())
for p in peaks[:12]:
    print({k: (np.round(v, 5) if isinstance(v, float) else v) for k, v in p.items()})
s2 = np.array([p["s"][1] for p in peaks])
res["b0_summary"] = dict(E_spread=float(E.max() - E.min()), s2_min=float(s2.min()), s2_max=float(s2.max()),
                         s3_max=float(max(p["s"][2] for p in peaks)), n=len(peaks),
                         frac_s2_in_quark_window=float(np.mean((s2 > 0.0034 / 3.16) & (s2 < 0.0034 * 3.16))))
print(res["b0_summary"])
# Flatness: straight-line interpolation between two maximisers with different s2 (renormalised).
i, j = int(np.argmin(s2)), int(np.argmax(s2))
hi, hj = sol[i][1], sol[j][1]
ph = np.vdot(hi, hj); hj2 = hj * np.conj(ph) / abs(ph)
path = []
for tt in np.linspace(0, 1, 11):
    h = (1 - tt) * hi + tt * hj2; h /= np.linalg.norm(h)
    path.append(dict(t=float(tt), L4=Lp(h, 4)[0], s2=float(sv(h)[1])))
res["interpolation"] = path
print([round(p["L4"], 5) for p in path])
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12954_vacuum_anatomy.json").write_text(json.dumps(res, indent=1))
