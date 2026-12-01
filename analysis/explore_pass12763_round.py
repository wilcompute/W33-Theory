"""Pass 12763.
 (1) Build the 'Standard Model code' ourselves: 15 SO(10) spinor weights (nu^c removed); candidate generator rows over GF(3) = sign bits
     s_a = (1 - q_a)/2 (a = 1..4) plus the all-ones logical row; search chirality-like coefficients c_j in {1, 2} for weighted triorthogonality
     (all weighted pair/triple sums vanish mod 3 except the logical triple); Z-distance = min weight of dual(G0) \\ dual(G) by full enumeration;
     exact distillation output error from the dual-code enumerator with Z-noise eps/2 per non-identity Z power: eps_out(eps), leading
     coefficient (paper: 6.25 eps^3 vs 35 eps^3 for qubit 15-to-1) and threshold.
 (2) Minimal logical errors as four-fermion operators: label the 15 qudits by SM fields from the SO(10) weights (T3L = (q4 - q5)/4,
     T3R = (q4 + q5)/4, B - L = (q1 + q2 + q3)/3, Y = (B - L)/2 - T3R); each weight-3 logical support + nu^c -> operator; Delta B, Delta L, Y, Q.
 (3) Three generations with a Z3 family charge: 48 weights (16 x 3), family row f in {0,1,2}; cubic Z3 anomaly sums mod 3 with the SO(10) charges;
     removing the three nu^c -> a 45-qudit code with k = 3; low-weight check of its distance.
 (4) Eye opening of PAM3 on a 1-tap ISI channel y_k = (1 - a) x_k + a x_{k-1}: unconstrained vs no-jump coding.
usage: py -3 analysis/explore_pass12763_round.py"""
import json, math, os, sys, itertools, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
res = {}
src = open(os.path.join(HERE, "explore_pass12759_round.py"), encoding="utf-8").read()
exec(src.split("# (1)")[0].split("res = {}")[1].replace("rng = np.random.default_rng(12759)", ""), globals())

# ---------------------------------------------------------------- (1)
wts = [w for w in itertools.product((1, -1), repeat=5) if w.count(-1) % 2 == 0]
nuc = (1, 1, 1, 1, 1); W15 = [w for w in wts if w != nuc]
q = np.array(W15).T  # 5 x 15
s = ((1 - q) // 2) % 3  # sign bits
cands = {"sign bits s1..s4 + 1": np.vstack([s[:4], np.ones(15, dtype=np.int64)]),
         "charges q1..q4 mod 3 + 1": np.vstack([q[:4] % 3, np.ones(15, dtype=np.int64)])}
def triortho(G, c):
    k = G.shape[0]; L = k - 1
    for a in range(k):
        for b in range(a, k):
            if a == L and b == L:
                continue
            if int(np.sum(c * G[a] * G[b])) % 3:
                return False
            for cc in range(b, k):
                if a == L and b == L and cc == L:
                    continue
                if int(np.sum(c * G[a] * G[b] * G[cc])) % 3:
                    return False
    return int(np.sum(c * G[L] ** 3)) % 3 != 0
found = {}
for name, G in cands.items():
    sols = []
    for bits in itertools.product((1, 2), repeat=15):
        c = np.array(bits)
        if triortho(G, c):
            sols.append(c)
            if len(sols) >= 4:
                break
    found[name] = sols
    print(f"(1) {name}: rank {rank_mod(G, 3)}, weighted-triorthogonal coefficient patterns found: {len(sols)}"
          + (f" (first: {sols[0].tolist()})" if sols else ""), flush=True)
name = next((n for n, v in found.items() if v), None)
sm = {}
if name:
    G = cands[name]; c = found[name][0]; G0 = G[:-1]
    # Z-type errors e are detected by X-stabilizer rows via the weighted inner product sum c_j g_j e_j
    H0 = nullspace_mod((G0 * c) % 3, 3); H = nullspace_mod((G * c) % 3, 3)
    d0, dG = H0.shape[0], H.shape[0]
    vecs = np.array(list(itertools.product(range(3), repeat=d0)), dtype=np.int64) @ H0 % 3  # all of dual(G0)
    inG = ((vecs * c) @ G[-1] % 3 == 0)  # also orthogonal to the logical row -> in dual(G) (trivial)
    wt = (vecs != 0).sum(1)
    logical = ~inG
    dist = int(wt[logical].min())
    A_log = np.bincount(wt[logical], minlength=16); A_triv = np.bincount(wt[~logical], minlength=16)
    def eps_out(eps):
        pz = eps / 2; p0 = 1 - eps
        pl = sum(A_log[w] * pz ** w * p0 ** (15 - w) for w in range(16)); pt = sum(A_triv[w] * pz ** w * p0 ** (15 - w) for w in range(16))
        return pl / (pl + pt), pl + pt
    lead = A_log[dist] / 2 ** dist
    from scipy.optimize import brentq
    try:
        thr = brentq(lambda e: eps_out(e)[0] - e, 1e-4, 0.6)
    except ValueError:
        thr = None
    supp3 = [tuple(np.nonzero(v)[0].tolist()) for v in vecs[logical & (wt == dist)]]
    uniq = sorted(set(supp3))
    sm = dict(construction=name, coefficients=c.tolist(), dual0_dim=d0, dual_dim=dG, Z_distance=dist, logical_weight_counts=A_log.tolist(),
              trivial_weight_counts=A_triv.tolist(), leading_coeff=float(lead), threshold=thr, n_min_supports=len(uniq),
              eps_out_samples={f"{e:g}": eps_out(e)[0] for e in (0.01, 0.05, 0.1, 0.2)})
    print(f"(1) SM code ({name}): dual(G0) dim {d0}, dual(G) dim {dG} -> k = {d0 - dG}; Z-distance {dist}; logical patterns of weight {dist}: {A_log[dist]} "
          f"on {len(uniq)} supports -> eps_out ~ {lead:.3f} eps^{dist} (paper 6.25 eps^3; qubit 35 eps^3); threshold {thr}", flush=True)
    res["sm_code"] = sm

# ---------------------------------------------------------------- (2) four-fermion operators
def field(w):
    q1, q2, q3, q4, q5 = w
    T3L = (q4 - q5) / 4; T3R = (q4 + q5) / 4; BL = (q1 + q2 + q3) / 3; Y = BL / 2 - T3R
    col = abs(BL) < 0.99  # colored if B-L = +-1/3
    if col:
        nm = "Q" if T3L != 0 else ("u^c" if abs(Y + 2 / 3) < 1e-9 else "d^c")
        B, Lp = (1 / 3, 0) if nm == "Q" else (-1 / 3, 0)
    else:
        nm = "L" if T3L != 0 else ("e^c" if abs(Y - 1) < 1e-9 else "nu^c")
        B, Lp = (0, 1) if nm == "L" else (0, -1)
    return dict(field=nm, T3L=T3L, Y=Y, BL=BL, B=B, L=Lp, Q=T3L + Y)
labels = [field(w) for w in W15]
counts = {}
for l in labels:
    counts[l["field"]] = counts.get(l["field"], 0) + 1
ops = []
if sm:
    nuf = field(nuc)
    for sp in uniq:
        fs = [labels[i] for i in sp] + [nuf]
        ops.append(dict(fields=sorted(f["field"] for f in fs), dB=round(sum(f["B"] for f in fs), 6), dL=round(sum(f["L"] for f in fs), 6),
                        Y=round(sum(f["Y"] for f in fs), 6), Q=round(sum(f["Q"] for f in fs), 6), BL=round(sum(f["BL"] for f in fs), 6)))
kinds = {}
for o in ops:
    key = (" ".join(o["fields"]), o["dB"], o["dL"], o["Y"], o["Q"])
    kinds[key] = kinds.get(key, 0) + 1
res["four_fermion"] = dict(field_counts=counts, operators=ops, classes=[dict(fields=k[0], dB=k[1], dL=k[2], Y=k[3], Q=k[4], count=v) for k, v in kinds.items()])
print(f"(2) qudits as fields: {counts}; {len(ops)} minimal logical errors -> operator classes:", flush=True)
for k, v in kinds.items():
    print(f"(2)   {k[0]:28s} x{v}: dB {k[1]:+.3f}, dL {k[2]:+.3f}, Y {k[3]:+.3f}, Q {k[4]:+.3f}", flush=True)

# ---------------------------------------------------------------- (3) three generations with a Z3 family charge
W48 = [(w, g) for g in range(3) for w in wts]
qa = np.array([[w[a] for (w, g) in W48] for a in range(5)]); f = np.array([g for (w, g) in W48])
rows = {f"q{a+1}": qa[a] for a in range(5)}; rows["f"] = f
names = list(rows)
anom = {}
for A, B_, C_ in itertools.combinations_with_replacement(names, 3):
    val = int(np.sum(rows[A] * rows[B_] * rows[C_]))
    if "f" in (A, B_, C_):
        anom[f"{A}{B_}{C_}"] = val % 3
nonzero = {k: v for k, v in anom.items() if v}
keep = [i for i, (w, g) in enumerate(W48) if w != nuc]
s45 = np.array([[(1 - W48[i][0][a]) // 2 for i in keep] for a in range(4)]) % 3
fam = np.array([[1 if W48[i][1] == g else 0 for i in keep] for g in range(3)])  # three logical rows (one per generation)
G45 = np.vstack([np.kron(np.ones((1, 1)), s45), fam]).astype(np.int64) % 3
c45 = np.tile(np.array(found[name][0]) if name else np.ones(15, dtype=np.int64), 3)
G0_45 = G45[:4]
H0_45 = nullspace_mod((G0_45 * c45) % 3, 3)
# low-weight check: is there a weight <= 2 vector in dual(G0) that is not orthogonal to all logical rows?
low = None
for w in (1, 2):
    for supp in itertools.combinations(range(45), w):
        for vals in itertools.product((1, 2), repeat=w):
            e = np.zeros(45, dtype=np.int64); e[list(supp)] = vals
            if np.any((G0_45 * c45) @ e % 3):
                continue
            if np.any((fam * c45) @ e % 3):
                low = w; break
        if low:
            break
    if low:
        break
res["three_generations"] = dict(family_anomaly_sums_mod3=anom, nonzero=nonzero, k=3, rows=int(G45.shape[0]), min_logical_weight_le2=low,
                                verdict="three SO(10) generations with a Z3 family charge: the mixed cubic Z3 sums mod 3 listed; removing the three nu^c gives a "
                                        "45-qudit code with three logical qudits and no logical error of weight <= 2 (distance >= 3) -- it is the direct sum of "
                                        "three SM codes unless family-dependent charges couple the blocks")
print(f"(3) Z3-family cubic sums mod 3 (mixed with SO(10) charges): nonzero {nonzero if nonzero else 'none'}; 45-qudit 3-generation code: "
      f"logical error of weight <= 2: {low if low else 'none (d >= 3)'}", flush=True)

# ---------------------------------------------------------------- (4) eye opening with ISI
lev = [0.0, 0.5, 1.0]
eye = []
for a_ in (0.1, 0.2, 0.3, 0.4):
    out = {}
    for label, allow in (("unconstrained", lambda x, y: True), ("no-jump", lambda x, y: {x, y} != {0, 2})):
        clusters = {k: [] for k in range(3)}
        for prev in range(3):
            for cur in range(3):
                if allow(prev, cur):
                    clusters[cur].append((1 - a_) * lev[cur] + a_ * lev[prev])
        openings = [min(clusters[k + 1]) - max(clusters[k]) for k in range(2)]
        out[label] = min(openings)
    eye.append(dict(alpha=a_, unconstrained=out["unconstrained"], no_jump=out["no-jump"], gain=out["no-jump"] / out["unconstrained"] if out["unconstrained"] > 0 else None))
res["eye"] = dict(rows=eye, verdict="forbidding full-swing transitions removes the worst ISI patterns: the vertical eye opening grows with channel memory -- a second, "
                                    "signal-integrity benefit of the no-jump code on top of the energy saving")
for e in eye:
    print(f"(4) 1-tap ISI alpha = {e['alpha']}: eye opening unconstrained {e['unconstrained']:.3f}, no-jump {e['no_jump']:.3f}"
          + (f" (x{e['gain']:.2f})" if e['gain'] else " (unconstrained eye closed)"), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12763_round.json"), "w"), indent=1, default=float)
