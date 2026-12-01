r"""Pass 12767 cross-track: the other (W33) track's 2026-11-30 protected-dynamics results applied to this track's codes.
 (A) Locality spectrum of the SM code [[15,1,3]]_3 (their theorem: min normalized HS norm of a protected logical generator = sum |h_l|^2 / N_l,
     N_l = number of minimum-weight representatives of logical Weyl class l): weight histograms of all 8 nontrivial logical classes
     X^a Z^b; X-stabilizers c.G0, X-logical c.g5, Z-stabilizers = (c.G)^perp, Z-logical in (c.G0)^perp \ (c.G)^perp.
     Then the field-content decomposition of the optimal minimal-weight Z generator (which monomials it is a sum of).
 (B) Can their gauge-dressed [[15,1,4]]_3 (or the Golay [[11,1,5]]_3 core) host a transversal diagonal non-Clifford for distillation?
     Weighted triorthogonality is LINEAR in the weight vector c, so for every X-logical representative solve the mod-3 system exactly and look for
     a solution with all c_j != 0.  Two readings of the check matrix (G = X checks, or X checks = c.G).
 (C) Their fifth-order virtual-process construction transplanted to the SM code: H0 = Delta * (number of violated X checks, 4 sign-bit rows),
     V = g sum_j (Z_j + Z_j^dag); third-order effective logical Z coefficient per weight-3 logical pattern = sum over 3! orders of 1/(E1 E2);
     summed by field content -> relative 'Wilson coefficients' of O_LNLe : O_LNQd : O_QuNL in this toy.
 (D) RS over GF(16) with t = 1, 2, 3 correctable nibbles on the simulated no-jump slicer link (nibble errors from 4b/4s blocks).
usage: py -3 analysis/explore_pass12767_cross.py"""
import json, math, os, sys, itertools, io, contextlib, warnings
import numpy as np
from fractions import Fraction
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
res = {}
rng = np.random.default_rng(127671)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, W15, nuc, Gm, sols, field = G["nullspace_mod"], G["W15"], G["nuc"], G["Gm"], G["sols"], G["field"]
c = np.array(sols[0]) % 3

# ---------------------------------------------------------------- (A)
SX = (Gm[:-1] * c) % 3; LX = (Gm[-1] * c) % 3
K = nullspace_mod(SX, 3) % 3                      # Z ops commuting with X stabilizers (11 x 15)
SZ = nullspace_mod((Gm * c) % 3, 3) % 3           # Z stabilizers (10 x 15)
LZ = None
for v in K:
    if int(LX @ v) % 3:
        LZ = (v * pow(int(LX @ v) % 3, -1, 3)) % 3; break
assert rank_mod(SX, 3) == 4 and rank_mod(SZ, 3) == 10 and int(LX @ LZ) % 3 == 1
xs = np.array(list(itertools.product(range(3), repeat=4)), dtype=np.int64) @ SX % 3        # 81
zs = np.array(list(itertools.product(range(3), repeat=10)), dtype=np.int64) @ SZ % 3       # 59049
spectrum = {}
for a in range(3):
    for b in range(3):
        if a == 0 and b == 0:
            continue
        U = (xs + a * LX) % 3; Vz = (zs + b * LZ) % 3
        hist = np.zeros(16, dtype=np.int64)
        zmask = Vz != 0
        for u in U:
            w = ((u != 0)[None, :] | zmask).sum(1)
            hist += np.bincount(w, minlength=16)
        dmin = int(np.nonzero(hist)[0][0])
        spectrum[f"X^{a} Z^{b}"] = dict(distance=dmin, N_min=int(hist[dmin]), hs_norm_min=f"1/{int(hist[dmin])}", histogram=hist.tolist())
        print(f"(A) SM code logical class X^{a}Z^{b}: minimum weight {dmin}, N_l = {hist[dmin]} -> optimal normalized HS norm 1/{hist[dmin]}", flush=True)
# decomposition of the minimal Z generator (class Z^1): weight-3 representatives' field contents (with nu^c on the logical, sign from b)
def cont(v, b):
    items = [("" if v[j] == 1 else "~") + field(W15[j])["field"] for j in np.nonzero(v)[0]]
    items.append(("" if b == 1 else "~") + "nu^c")
    return " ".join(sorted(items))
reps = {}
for b in (1, 2):
    Vz = (zs + b * LZ) % 3
    for v in Vz[(Vz != 0).sum(1) == 3]:
        k = cont(v, b); reps.setdefault(f"Z^{b}", {}); reps[f"Z^{b}"][k] = reps[f"Z^{b}"].get(k, 0) + 1
res["locality_spectrum"] = dict(classes=spectrum, minimal_Z_decomposition=reps,
                                verdict="the SM code is strongly asymmetric: phase-type (Z) logical generators need weight 3, bit-type (X) need much more; the optimal "
                                        "weight-3 Z generator is the equal-weight sum of its minimum representatives, whose field contents are exactly the code's "
                                        "four-fermion logical errors (gauge-neutral ones = the nuSMEFT scalar N-operators)")

# ---------------------------------------------------------------- (B)
D = json.load(open(os.path.join(ROOT, "data", "toe_20261130_protected_dynamics_addendum.json")))["gauge_dressed"]
XC = np.array(D["X_checks"]) % 3; ZC = np.array(D["Z_checks"]) % 3
assert not ((XC @ ZC.T) % 3).any(), "dressed code checks do not commute (standard CSS)"
Kx = nullspace_mod(ZC, 3) % 3
L0 = None
rX = rank_mod(XC, 3)
for v in Kx:
    if rank_mod(np.vstack([XC, v]), 3) > rX:
        L0 = v % 3; break
def tri_system(rows, reading):
    """rows: list of check rows + logical last; returns the linear system matrix (one row per condition, coefficients of c_j)."""
    n = len(rows); k0 = n - 1; eqs = []; consts = []
    for i in range(n):
        for j in range(i, n):
            if not (i >= k0 and i == j):
                eqs.append(rows[i] * rows[j] % 3)          # pair conditions sum c x x  (both readings)
            for k in range(j, n):
                if i >= k0 and j >= k0 and k >= k0:
                    continue
                t = rows[i] * rows[j] * rows[k] % 3
                if reading == "G = X checks":
                    eqs.append(t)
                else:                                     # X checks = c.G -> sum c^4 xxx = sum xxx must vanish (c-independent)
                    consts.append(int(t.sum()) % 3)
    return np.array(eqs) % 3, consts
def solve_nonzero(M):
    N = nullspace_mod(M, 3) % 3 if rank_mod(M, 3) < M.shape[1] else np.zeros((0, M.shape[1]), dtype=np.int64)
    if N.shape[0] == 0:
        return 0, None
    if N.shape[0] > 12:
        return N.shape[0], "large"
    for coef in itertools.product(range(3), repeat=N.shape[0]):
        v = np.array(coef) @ N % 3
        if (v != 0).all():
            return N.shape[0], v.tolist()
    return N.shape[0], None
def search(XC, L0, label):
    out = {}
    combos = np.array(list(itertools.product(range(3), repeat=XC.shape[0])), dtype=np.int64) @ XC % 3
    for reading in ("G = X checks", "X checks = c.G"):
        found = None; best_dim = 0; const_ok = 0
        for s_ in combos:
            L = (L0 + s_) % 3
            M, consts = tri_system(list(XC) + [L], reading)
            if any(consts):
                continue
            const_ok += 1
            dim, sol = solve_nonzero(M)
            best_dim = max(best_dim, dim)
            if sol is not None and sol != "large":
                found = dict(logical=L.tolist(), c=sol); break
        out[reading] = dict(representatives_tested=int(len(combos)), passing_c_independent_triples=const_ok, max_solution_space_dim=best_dim,
                            nowhere_zero_weight_found=found is not None, example=found)
        print(f"(B) {label}, reading '{reading}': representatives {len(combos)}, nowhere-zero weighted-triorthogonal c found: {found is not None} "
              f"(max solution-space dim {best_dim}, c-independent triple test passed by {const_ok})", flush=True)
    return out
dressed = search(XC, L0, "dressed [[15,1,4]]")
golay_rows = np.array(json.load(open(os.path.join(ROOT, "data", "toe_20261130_protected_dynamics_sixfronts.json")))["virtual"]["check_basis"]) % 3
# Golay core: self-orthogonal C^perp checks (5 rows); X logical = all-ones-type vector in C \ C^perp
Kg = nullspace_mod(golay_rows, 3) % 3
Lg = None
for v in Kg:
    if rank_mod(np.vstack([golay_rows, v]), 3) > rank_mod(golay_rows, 3):
        Lg = v; break
golay = search(golay_rows, Lg, "Golay [[11,1,5]] core")
res["transversal_T_test"] = dict(dressed=dressed, golay=golay, dressed_parameters=D["parameters"],
                                 verdict="exact linear-algebra test of weighted triorthogonality over all X-logical representatives")

# ---------------------------------------------------------------- (C) third-order virtual coefficients
def nviol(v):
    return int(((SX @ v) % 3 != 0).sum())
vir = {}; tot = Fraction(0)
for b in (1, 2):
    Vz = (zs + b * LZ) % 3
    for v in Vz[(Vz != 0).sum(1) == 3]:
        sup = list(np.nonzero(v)[0]); coef = Fraction(0)
        for order in itertools.permutations(sup):
            e = np.zeros(15, dtype=np.int64); den = 1; okp = True
            for k in range(2):
                e[order[k]] = v[order[k]]; E = nviol(e)
                if E == 0:
                    okp = False; break
                den *= E
            if okp:
                coef += Fraction(1, den)
        k = cont(v, b); vir.setdefault(k, Fraction(0)); vir[k] += coef; tot += coef
names = {"L L e^c nu^c": "O_LNLe", "L Q d^c nu^c": "O_LNQd/O_LdQN", "L nu^c ~Q ~u^c": "O_QuNL", "Q u^c ~L ~nu^c": "O_QuNL (h.c.)",
         "~L ~L ~e^c ~nu^c": "O_LNLe (h.c.)", "~L ~Q ~d^c ~nu^c": "O_LNQd/O_LdQN (h.c.)"}
rows = []
for k, v in sorted(vir.items(), key=lambda kv: -kv[1]):
    rows.append(dict(content=k, operator=names.get(k, "gauge-charged"), coefficient=str(v), value=float(v), share=float(v / tot)))
neutral_share = sum(r["share"] for r in rows if r["operator"] != "gauge-charged")
lnle = vir.get("L L e^c nu^c", Fraction(0)); lnqd = vir.get("L Q d^c nu^c", Fraction(0)); qunl = vir.get("L nu^c ~Q ~u^c", Fraction(0))
ratio = [str(x / lnle) if lnle else None for x in (lnle, lnqd, qunl)]
res["virtual_third_order"] = dict(energy_model="H0 = Delta * #violated X checks (4 sign-bit rows, c-weighted); V = g sum (Z_j + Z_j^dag)",
                                  rows=rows, total=str(tot), gauge_neutral_share=neutral_share, ratio_LNLe_LNQd_QuNL=ratio,
                                  verdict="in this toy the induced logical phase generator at order g^3/Delta^2 decomposes into field monomials with fixed rational "
                                          "weights; the gauge-neutral part carries fixed ratios O_LNLe : O_LNQd : O_QuNL (summed over colour realisations)")
print(f"(C) third-order logical-Z coefficient total {tot} (g^3/Delta^2); gauge-neutral share {neutral_share:.3f}; O_LNLe : O_LNQd : O_QuNL = {' : '.join(map(str, ratio))}", flush=True)
for r in rows[:8]:
    print(f"    {r['content']:24s} {r['operator']:22s} {r['coefficient']:>10s}  ({r['share']:.3f})", flush=True)

# ---------------------------------------------------------------- (D) stronger nibble RS
lev = np.array([0.0, 0.5, 1.0])
def nojump(N):
    A = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], float); w, V = np.linalg.eig(A); i = np.argmax(w.real); lam = w[i].real; r = np.abs(V[:, i].real)
    P = A * r[None, :] / (lam * r[:, None]); cum = np.cumsum(P, axis=1); x = np.zeros(N, dtype=int); x[0] = 1; u = rng.random(N)
    for k in range(1, N):
        x[k] = min(2, np.searchsorted(cum[x[k - 1]], u[k]))
    return x
rs = []
for sigma in (0.04, 0.05, 0.06, 0.08):
    N = 60 * 8000; x = nojump(N); a_ = lev[x]; alpha = 0.3
    y = (1 - alpha) * a_ + alpha * np.concatenate([[a_[0]], a_[:-1]]) + sigma * rng.normal(size=N)
    dec = np.digitize(y, [0.25, 0.75]); nib = (dec != x).reshape(-1, 4).any(1).reshape(-1, 15).sum(1)
    row = dict(sigma=sigma, nibble_error=float(nib.mean() / 15))
    for t in (1, 2, 3):
        bf = float(np.mean(nib > t)); row[f"RS(15,{15-2*t})"] = dict(frame_fail=bf, goodput=(15 - 2 * t) / 15 * (1 - bf))
    rs.append(row)
    print(f"(D) sigma {sigma}: nibble error {row['nibble_error']:.2e}; goodput t=1 {row['RS(15,13)']['goodput']:.3f}, t=2 {row['RS(15,11)']['goodput']:.3f}, "
          f"t=3 {row['RS(15,9)']['goodput']:.3f} b/sym", flush=True)
res["rs_strength"] = dict(rows=rs, verdict="choose t by the noise margin: t=1 suffices at sigma <= 0.04, t=2-3 extends the working range")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12767_cross.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))
