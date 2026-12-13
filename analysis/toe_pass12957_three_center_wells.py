"""Pass 12957 (Claude track): three-centre magnetic texture (parallel b70f7d2fe s4), two extensions.
(A) Quarks, displaced wells: H_d centres = H_u centres + Delta (random direction, log-uniform |Delta|), Q shared.
    Pass 12956 found CKM quantised (~eps aligned, O(1) reordered); displacement makes it continuous.
(B) Leptons: shared doublet L.  Y_e = L^dag diag(c_e) E*,  Weinberg M_nu = L^dag diag(c_nu) L* (symmetric),
    all six relative orderings.  Criteria and nulls as Pass 12946 (anarchy best 0.009, FN L=(0,0,1) 0.027)."""
from pathlib import Path
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient")[0].replace("N=10", "N=8"))
import json, itertools
rng = np.random.default_rng(12957)
def ev(p): return sections(np.atleast_2d(p), 1, seeds) @ W
def lu(a, b): return 10 ** rng.uniform(np.log10(a), np.log10(b))
def unit(): v = rng.normal(size=4); return v / np.linalg.norm(v)
def shift(): return rng.uniform(0, 0.1) * unit()
def ph(): return np.exp(2j * np.pi * rng.random())
OBS = np.log10([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
res = {}
import os
PART = os.environ.get("PART", "AB")
# (A)
bins = [(1e-3, 3e-3), (3e-3, 1e-2), (1e-2, 3e-2), (3e-2, 0.1), (0.1, 0.3)]
A = {}
for lo, hi in (bins if "A" in PART else []):
    hits = 0; Vm = []; nd = 2500
    for _ in range(nd):
        y = rng.random((3, 4)); sQ, su, sd = shift(), shift(), shift()
        D = lu(lo, hi); yd = y + D * np.array([unit() for _ in range(3)])
        eu, ed = lu(.002, .004), lu(.025, .1)
        cu = np.array([1, lu(.3, 3) * eu * ph(), lu(.3, 3) * eu ** 2 * ph()])
        cd = np.array([1, lu(.3, 3) * ed * ph(), lu(.3, 3) * ed ** 2 * ph()])
        Yu = ev(y + sQ).conj().T @ np.diag(cu) @ ev(y + su).conj()
        Yd = ev(yd + sQ).conj().T @ np.diag(cd) @ ev(yd + sd).conj()
        U, s, _ = np.linalg.svd(Yu); Dd, t, _ = np.linalg.svd(Yd)
        K = np.abs((U.conj().T @ Dd)[::-1, ::-1])
        p = np.log10(np.maximum([s[1] / s[0], s[2] / s[1], t[1] / t[0], t[2] / t[1], K[0, 1], K[1, 2], K[0, 2]], 1e-30))
        hits += np.all(np.abs(p - OBS) < 0.5); Vm.append(10 ** p[4:])
    A[f"{lo}-{hi}"] = dict(P_all7=hits / nd, V_median=np.median(Vm, 0).round(4).tolist())
    print("A", lo, hi, A[f"{lo}-{hi}"], flush=True)
if A: res["quarks_displaced_wells"] = A
# (B)
def within(x, t, tol=0.5): return abs(np.log10(x / t)) < tol
B = {}
for perm in (itertools.permutations(range(3)) if "B" in PART else []):
    hits = 0; s12s = []; ue3 = []
    for _ in range(1500):
        y = rng.random((3, 4)); sL, se = shift(), shift()
        ce = np.array([1, lu(.03, .12) * ph(), 0j]); ce[2] = ce[1] * lu(.0024, .01) * ph()
        en = lu(.1, .3); cn = np.array([1, lu(.5, 2) * en * ph(), lu(.5, 2) * en ** 2 * ph()])[list(perm)]
        L = ev(y + sL)
        Ye = L.conj().T @ np.diag(ce) @ ev(y + se).conj()
        Mn = L.conj().T @ np.diag(cn) @ L.conj()
        Ue, sE, _ = np.linalg.svd(Ye); Un, sN, _ = np.linalg.svd(Mn)
        Um = np.abs(Ue.conj().T @ Un)  # rows e-basis (tau,mu,e), cols nu (3,2,1)
        s12 = Um[2, 1] ** 2 / (Um[2, 1] ** 2 + Um[2, 2] ** 2 + 1e-30); s23 = Um[1, 0] ** 2 / (Um[1, 0] ** 2 + Um[0, 0] ** 2 + 1e-30)
        ok = within(sE[2] / sE[1], 1 / 207) and within(sE[1] / sE[0], 1 / 16.8) and within(sN[1] / sN[0], 0.17)
        ok = ok and within(Um[2, 0], 0.149) and 0.2 < s12 < 0.45 and 0.35 < s23 < 0.65
        hits += ok; s12s.append(s12); ue3.append(Um[2, 0])
    B[str(perm)] = dict(P_all=hits / 1500, s12_median=float(np.median(s12s)), Ue3_median=float(np.median(ue3)))
    print("B", perm, B[str(perm)], flush=True)
res["leptons_three_centre"] = B
res["nulls"] = dict(FN_quarks=0.20, lepton_anarchy=0.009, lepton_FN_L001=0.027)
res["scope"] = ("Evaluation-formula texture (exact for coherent centres, b70f7d2fe) with supplied random centres, shifts, "
                "displacements, mass-informed coefficient bands and phases; fair-null priors; 0.5 dex windows.")
out = Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12957_three_center_wells.json")
old = json.loads(out.read_text()) if out.exists() else {}
old.update(res)
out.write_text(json.dumps(old, indent=1))
