"""Pass 12958 (Claude track): clustered coherent centres generate an FN-like (charge-additive) texture.

Three-centre Yukawa (parallel b70f7d2fe s4, exact for coherent centres): Y = L^dag diag(c) R*, rows of L,R =
charge-1 families evaluated at the centres (Q shared: same L shift in up and down).  The parallel choice
spreads the centres (max det).  Here centres cluster within radius r of a point y0: L = 1 p0^T + r G + r^2 H,
so in the basis (p0, grad p0, grad^2 p0) Y_ij ~ r^(a_i+b_j) - Froggatt-Nielsen additivity, which ties mixing
to mass ratios (GST-like).  Variants: c O(1) random (no chain), c chain (1,eps,eps^2) as in the parallel.
Separate clusters for H_u and H_d share y0 (same well region) but independent offsets; r_u, r_d log-uniform.
Statistic P(7 quark obs within 0.5 dex) vs textbook FN 0.20 (Pass 12944)."""
from pathlib import Path
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient")[0].replace("N=10", "N=8"))
import json
rng = np.random.default_rng(12958)
OBS = np.log10([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
names = ["mc/mt", "mu/mc", "ms/mb", "md/ms", "Vus", "Vcb", "Vub"]
def ev(p): return sections(np.atleast_2d(p), 1, seeds) @ W
def lu(a, b): return 10 ** rng.uniform(np.log10(a), np.log10(b))
def unit(): v = rng.normal(size=4); return v / np.linalg.norm(v)
def ph(): return np.exp(2j * np.pi * rng.random())
def one(r_u, r_d, chain):
    y0 = rng.random(4)
    yu = y0 + r_u * np.array([unit() for _ in range(3)]); yd = y0 + r_d * np.array([unit() for _ in range(3)])
    sQ, su, sd = [rng.uniform(0, .1) * unit() for _ in range(3)]
    if chain:
        eu, ed = lu(.002, .004), lu(.025, .1)
        cu = np.array([1, lu(.3, 3) * eu * ph(), lu(.3, 3) * eu ** 2 * ph()]); cd = np.array([1, lu(.3, 3) * ed * ph(), lu(.3, 3) * ed ** 2 * ph()])
    else:
        cu = np.array([lu(.3, 3) * ph() for _ in range(3)]); cd = np.array([lu(.3, 3) * ph() for _ in range(3)])
    Yu = ev(yu + sQ).conj().T @ np.diag(cu) @ ev(yu + su).conj()
    Yd = ev(yd + sQ).conj().T @ np.diag(cd) @ ev(yd + sd).conj()
    U, s, _ = np.linalg.svd(Yu); D, t, _ = np.linalg.svd(Yd); K = np.abs((U.conj().T @ D)[::-1, ::-1])
    return np.log10(np.maximum([s[1] / s[0], s[2] / s[1], t[1] / t[0], t[2] / t[1], K[0, 1], K[1, 2], K[0, 2]], 1e-30))
res = {}
for chain in (False, True):
    tab = {}
    for lo, hi in [(0.003, 0.01), (0.01, 0.03), (0.03, 0.1), (0.1, 0.3)]:
        hits = 0; preds = []; n = 2000
        for _ in range(n):
            p = one(lu(lo, hi), lu(lo, hi), chain); preds.append(p); hits += np.all(np.abs(p - OBS) < 0.5)
        med = np.median(10 ** np.array(preds), 0)
        tab[f"{lo}-{hi}"] = dict(P_all7=hits / n, medians=dict(zip(names, med.round(5).tolist())))
        print("chain" if chain else "O(1)", lo, hi, tab[f"{lo}-{hi}"], flush=True)
    res["chain_coefficients" if chain else "O1_coefficients"] = tab
# Separate radii free (up and down independent bands) - best band pair, as a look-elsewhere-counted scan.
best = None
grid = [(0.003, 0.01), (0.01, 0.03), (0.03, 0.1), (0.1, 0.3)]
for bu in grid:
    for bd in grid:
        hits = 0
        for _ in range(800):
            hits += np.all(np.abs(one(lu(*bu), lu(*bd), False) - OBS) < 0.5)
        P = hits / 800
        if best is None or P > best[0]: best = (P, bu, bd)
res["best_independent_radius_bands_O1"] = dict(P_all7=best[0], r_u_band=best[1], r_d_band=best[2], n_band_pairs=16)
print(res["best_independent_radius_bands_O1"])
res["FN_textbook_P"] = 0.20
res["scope"] = ("Evaluation-formula texture with clustered supplied centres, random O(1) or chain coefficients, Q-shared shifts; "
                "fair-null priors; the cluster radius is a supplied (not derived) parameter.")
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12958_clustered_centres.json").write_text(json.dumps(res, indent=1))
