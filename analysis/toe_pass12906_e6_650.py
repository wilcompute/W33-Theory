"""Pass 12906 (Claude track): a minimal-coupling estimate of the 650 (and 78-remnant) thresholds of the other track's "3+2" E6 vacuum,
 pending its own couplings (request: CROSS_TRACK_12905_650_COUPLINGS_REQUEST.md).
 650 = End(27) minus 78 minus 1 (projector built from the Pass 12903 generators, Tr_27 T_a T_b = 3 delta). Minimal coupling to the 78 VEV
 A = 6Y: W ⊃ (M_650/2) Phi^2 + (h_650/2) Phi A Phi, i.e. the mass operator M + h P_650 {A, .}/2 P_650 on the 650 (the symmetric 650-650-78
 coupling; the antisymmetric one cannot give a mass). The 78's 12 unbroken-direction components (8,1,0) + (1,3,0) + (1,1,0) get a free mass M_78.
 SM indices from the commutator action of the unbroken generators on End(27); check: the 650 has index 150 in each factor (the other track's
 certificate value). delta = 0.26 + vectors (rho) + 27 pairs (h_x, h_y) + 650 (M_650, h_650) + 78 remnants (M_78), scale fitted on all
 heavy states. Random scan: rho log [1e-2, 1e2], h_x, h_y log [0.03, 3] g, M_650/|A| log [0.1, 10] with random sign, h_650 log [0.1, 3],
 M_78/|A| log [0.1, 10]. Control: h_650 = 0 (degenerate 650) must leave delta unchanged.
usage: py -3 analysis/toe_pass12906_e6_650.py   (~1 min)"""
import json, math, os, time
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent; ROOT = HERE.parent; T0 = time.time(); res = {}
src = (HERE / "toe_pass12904_e6_3plus2.py").read_text(encoding="utf-8")
src = src[:src.index("grid = []")]
G = {"__file__": str(HERE / "toe_pass12904_e6_3plus2.py"), "__name__": "p12904e6"}
exec(compile(src, "toe_pass12904_e6_3plus2_head", "exec"), G)
T, A, cY, su2, su3, gx, gy, gA, sidx_ad, GG, DELTA0, s27, a, nA = (G[k] for k in ("T", "A", "cY", "su2", "su3", "gx", "gy", "gA", "sidx_ad", "GG", "DELTA0", "s27", "a", "nA"))
I27 = np.eye(27)
Tm = lambda v: np.einsum("a,aij->ij", v, T)
adE = lambda X: np.kron(X, I27) - np.kron(I27, X.T)                        # Phi -> X Phi - Phi X on vec(Phi) (row-major)
V78 = np.array([M.reshape(-1) for M in T]).T / math.sqrt(3); v1 = I27.reshape(-1)[:, None] / math.sqrt(27)
P = np.eye(729) - V78 @ V78.conj().T - v1 @ v1.conj().T
ev, U = np.linalg.eigh(P); Q = U[:, ev > 0.5]
assert Q.shape[1] == 650
L = 0.5 * (np.kron(A, I27) + np.kron(I27, A.T))
Lq = Q.conj().T @ L @ Q
lam650, W650 = np.linalg.eigh(Lq); Vst = Q @ W650
C1 = adE(Tm(cY)); C1 = C1 @ C1
C2 = sum(adE(Tm(v)) @ adE(Tm(v)) for v in su2); C3 = sum(adE(Tm(v)) @ adE(Tm(v)) for v in su3)
s650 = np.real(np.stack([np.einsum("ik,ij,jk->k", Vst.conj(), C1, Vst), np.einsum("ik,ij,jk->k", Vst.conj(), C2, Vst) / 3,
                         np.einsum("ik,ij,jk->k", Vst.conj(), C3, Vst) / 8], 1))
print(f"650: index per factor {np.round(s650.sum(0), 6)} (expected 150, the other track's certificate value)")
assert np.allclose(s650.sum(0), 150, atol=1e-6)
lev = {}
for l_, s_ in zip(lam650, s650): k = round(float(l_), 6); lev.setdefault(k, np.zeros(3)); lev[k] += s_
print(f"650 eigenvalues of P{{A,.}}P/2 (units of A's entries): {len(lev)} levels, from {min(lev):+.3f} to {max(lev):+.3f}")
res["levels"] = {str(k): v.tolist() for k, v in sorted(lev.items())}
s78r = np.array([[0, 0, 3.0], [0, 2.0, 0]])                                 # (8,1,0), (1,3,0) indices; the singlet is universal-free (0)


def delta_full(rho, hx, hy, m650, h650, m78, xy=1.0):
    gram = 2 * GG ** 2 * (rho * (xy * gx + gy / xy) + gA)
    mu2, V = np.linalg.eigh(gram); hv = mu2 > 1e-9 * mu2.max()
    bs, Ls = [-2 * sidx_ad(V[:, hv])], [0.5 * np.log(mu2[hv])]
    for h, j in ((hx, 10), (hy, 11)):
        m = h * GG * np.abs(a - a[j]) / nA; ok = m > 1e-12
        bs.append(2 * s27[ok]); Ls.append(np.log(m[ok]))
    m6 = np.abs(m650 + h650 * lam650 / nA); ok = m6 > 1e-9
    bs.append(s650[ok]); Ls.append(np.log(m6[ok]))
    bs.append(s78r); Ls.append(np.log(np.array([m78, m78])))
    b = np.vstack(bs); Lg = np.concatenate(Ls)
    lns = -((b[:, 0] - b[:, 1]) @ Lg) / (b[:, 0] - b[:, 1]).sum()
    Dl = (b * (Lg + lns)[:, None]).sum(0) / (2 * math.pi)
    return DELTA0 + float(Dl[2] - Dl[0]), float(min(m6.min(), m78) / math.sqrt(mu2[hv].max()))


# control: degenerate 650 (h650 = 0) and 78 remnants at a common scale reduce to the Pass 12904 result
dc, _ = delta_full(1.0, 1.0, 1.0, 1.0, 0.0, 1.0)
d4 = G["delta_total"](1.0, 1.0, 1.0)[0]
print(f"control: h_650 = 0 gives delta {dc:+.4f}; Pass 12904 vectors + pairs {d4:+.4f}; the 78 remnants at |A| shift it by {dc - d4:+.4f}")
rng = np.random.default_rng(12906); rows = []
for _ in range(20000):
    rho = 10 ** rng.uniform(-2, 2); hx, hy = 10 ** rng.uniform(math.log10(0.03), math.log10(3), 2)
    m650 = 10 ** rng.uniform(-1, 1) * rng.choice([-1, 1]); h650 = 10 ** rng.uniform(-1, math.log10(3)); m78 = 10 ** rng.uniform(-1, 1)
    d, light = delta_full(rho, hx, hy, m650, h650, m78); rows.append((rho, hx, hy, m650, h650, m78, d, light))
R = np.array(rows); dd = R[:, 6]
f05 = float(np.mean(np.abs(dd) < 0.5)); spread_ok = R[:, 7] > 1e-3
print(f"scan (20000): delta median {np.median(dd):+.2f}, 5-95% {np.percentile(dd, 5):+.2f} to {np.percentile(dd, 95):+.2f}; |delta| < 0.5 in {f05:.0%}; "
      f"with no state lighter than 1e-3 of the heaviest vector: {np.mean(np.abs(dd[spread_ok]) < 0.5):.0%} (n = {spread_ok.sum()})")
from scipy.stats import spearmanr
cor = {k: float(spearmanr(np.log(np.abs(R[:, i])), dd)[0]) for i, k in enumerate(("rho", "h_x", "h_y", "|M650|", "h650", "M78"))}
cor["sign M650"] = float(spearmanr(np.sign(R[:, 3]), dd)[0])
print(f"Spearman correlations of delta: { {k: round(v, 2) for k, v in cor.items()} }")
res.update(index_650=s650.sum(0).tolist(), control=dict(h650_zero=dc, pass12904=d4), scan=dict(n=len(rows), median=float(np.median(dd)),
           p05=float(np.percentile(dd, 5)), p95=float(np.percentile(dd, 95)), frac_lt_0p5=f05, frac_lt_0p5_no_light=float(np.mean(np.abs(dd[spread_ok]) < 0.5)),
           spearman=cor), meta=dict(note="minimal-coupling estimate; the other track's actual 650 couplings are requested", vacuum="other track, 2026-12-01"))
json.dump(res, open(ROOT / "data/toe_pass12906_e6_650.json", "w"), indent=1, default=float)
print(f"wrote data/toe_pass12906_e6_650.json ({time.time() - T0:.0f} s)")
