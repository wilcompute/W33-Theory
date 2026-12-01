r"""Pass 12773 round.
 (1) Derive the matter on-site (charge-gap) coupling g_m of the SM-code vertex gauge theory (Pass 12769 construction, roles swapped so the
     matter-gauge hopping J uses the weight-3 phase-type logical).  The on-site term -g_m (P_v + P_v^dag) shifts the matter charge: it is the
     conjugate (shift-type) logical acting on ONE vertex code, generated at order w (minimum weight of that logical) by the single-site
     perturbation of strength g with check gap Delta:  g_m = C_m g^w / Delta^(w-1),  C_m = sum over minimum-weight representatives implementing
     L (not L^dag) of sum over the w! orders of prod_{k=1}^{w-1} 1 / (number of violated checks after k steps).  Compare with J = C_J g^3/Delta^2
     (C_J per representative as in Pass 12769) and with the deconfinement threshold g_m > 1.5 J found in Pass 12772.
 (3) Charge selection rule across twists and embeddings: for twist k = 1..5 and the standard (logical nu^c) / flipped (logical e^c) labels,
     the weight-3 logical supports that carry a fully gauge-neutral operator (hypercharge, T3, colour, with conjugations; Pass 12769 test)
     and their K/J classes.  Is the gauge-neutral set always the top K/J class?
usage: py -3 analysis/explore_pass12773_round.py"""
import json, math, os, sys, itertools, io, contextlib
import numpy as np
from fractions import Fraction
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
Gm, sols, nullspace_mod, W15, nuc, field, colour = (G[k] for k in ("Gm", "sols", "nullspace_mod", "W15", "nuc", "field", "colour"))
W = np.array(W15); c = np.array(sols[0]) % 3; out = {}
# ---------------------------------------------------------------- (1) matter on-site coupling
SX = (Gm[:-1] * c) % 3; SZ = nullspace_mod((Gm * c) % 3, 3) % 3; GB = (Gm * c) % 3
LX = (Gm[-1] * c) % 3; Kn = nullspace_mod(SX, 3) % 3
LZ = next((v * pow(int(LX @ v) % 3, -1, 3)) % 3 for v in Kn if int(LX @ v) % 3)


def amp(rep, checks, scale=1):
    sup = list(np.nonzero(rep)[0]); tot = Fraction(0)
    for order in itertools.permutations(sup):
        e = np.zeros(15, dtype=np.int64); den = 1
        for k in range(len(sup) - 1):
            e[order[k]] = rep[order[k]]; den *= scale * int(((checks @ e) % 3 != 0).sum())
        tot += Fraction(1, den)
    return tot


repsB = {}
for a in itertools.product(range(3), repeat=5):
    if a[-1] == 0:
        continue
    f = (np.array(a) @ GB) % 3
    repsB.setdefault(int((f != 0).sum()), []).append((a[-1], f))
wB = min(repsB)
Cm = sum(amp(f, SZ) for lead, f in repsB[wB] if lead == 1)
Cm_dag = sum(amp(f, SZ) for lead, f in repsB[wB] if lead == 2)
zs = np.array(list(itertools.product(range(3), repeat=10)), dtype=np.int64) @ SZ % 3
repsA = (zs + LZ) % 3; repsA = repsA[(repsA != 0).sum(1) == 3]
CJ = sorted(set(str(amp(r, SX, scale=2)) for r in repsA))
CJ_vals = sorted(set(amp(r, SX, scale=2) for r in repsA))
thr = {}
PH = os.path.join(ROOT, "data", "explore_pass12773_phase.json")
gsJ = float(np.mean([v["gstar_over_J"] for v in json.load(open(PH))["gstar"].values()])) if os.path.exists(PH) else 1.5
for cj in CJ_vals:
    # g_m / J = (Cm / CJ) (g/Delta)^4 = g*/J  ->  g/Delta
    thr[str(cj)] = float((gsJ * cj / Cm) ** 0.25)
out["matter_onsite"] = dict(conjugate_logical_min_weight=wB, n_min_weight_reps=len(repsB[wB]), weight_spectrum={k: len(v) for k, v in sorted(repsB.items())},
                            C_m=str(Cm), C_m_float=float(Cm), C_m_dag=str(Cm_dag), C_J_values=CJ,
                            ratio="g_m / J = (C_m / C_J) (g/Delta)^4", gstar_over_J_used=gsJ, g_over_Delta_at_crossover=thr,
                            verdict="the conjugate logical has weight 7, so the matter charge gap is generated only at order g^7/Delta^6 while hopping is "
                                    "g^3/Delta^2: g_m / J ~ (g/Delta)^4 << 1.5 throughout the perturbative regime. SM-code vertices therefore sit on the "
                                    "Higgs side (deconfined needs g_m >~ g* = 2.34 J, Pass 12773 phase scan) -- the Pass 12770 verdict is derived, not an artefact of g = 0")
print(f"(1) conjugate logical: min weight {wB} ({len(repsB[wB])} reps; spectrum {out['matter_onsite']['weight_spectrum']}); C_m = {float(Cm):.4g} "
      f"(L) / {float(Cm_dag):.4g} (L^dag); C_J values {CJ}; g_m = g* needs g/Delta = {thr} (g*/J = {gsJ:.3f})", flush=True)
# ---------------------------------------------------------------- (3) selection rule across twists and embeddings


def KJ(s):
    a = sum(Fraction(1, x * x) for x in s); b = sum(Fraction(1, s[i] * s[j]) for i, j in itertools.combinations(range(3), 2))
    return 3 * a / b


def sigma_flip(w):
    return (w[0], w[1], w[2], -w[4], -w[3])


sel = {}
for ename, labeler in (("standard", lambda w: w), ("flipped", sigma_flip)):
    allw = [tuple(w) for w in W15] + [tuple(nuc)]; lab = [labeler(w) for w in allw]
    def gq(j, n):
        f = field(lab[j]); return np.array([n * f["Y"], n * f["T3L"]] + list(n * colour(allw[j])))
    neutral = [(supp, ns, nn) for supp in itertools.combinations(range(15), 3) for ns in itertools.product((1, -1), repeat=3) for nn in (1, -1)
               if np.allclose(gq(15, nn) + sum(gq(j, n) for j, n in zip(supp, ns)), 0)]
    for k in range(5):
        others = [a for a in range(5) if a != k]
        G0 = ((1 - W[:, others].T) // 2) % 3; cc = (-W[:, k]) % 3; SXk = (G0 * cc) % 3; Lk = cc % 3; s0 = (SXk != 0).sum(0)
        cls = defaultdict(lambda: [0, 0]); ok_neutral = set()
        for supp, ns, nn in neutral:
            v = np.array([1 if n == 1 else 2 for n in ns])
            if not (SXk[:, supp] @ v % 3).any():
                lp = int(Lk[list(supp)] @ v % 3)
                if lp and (1 if lp == 1 else -1) == nn:
                    ok_neutral.add(supp)
        for supp in itertools.combinations(range(15), 3):
            if any(not (SXk[:, supp] @ np.array(v) % 3).any() and int(Lk[list(supp)] @ np.array(v)) % 3 for v in itertools.product((1, 2), repeat=3)):
                kj = KJ([int(s0[i]) for i in supp]); cls[str(kj)][1 if supp in ok_neutral else 0] += 1
        classes = {kk: dict(charged=v[0], neutral=v[1]) for kk, v in sorted(cls.items(), key=lambda t: Fraction(t[0]))}
        top = max(classes, key=lambda t: Fraction(t))
        ncls = [kk for kk, v in classes.items() if v["neutral"]]
        rule = (ncls == [top] and classes[top]["charged"] == 0) if ncls else None
        sel[f"{ename} w{k+1}"] = dict(logical=field(lab[15])["field"], classes=classes, neutral_classes=ncls, top=top, neutral_equals_top_class=rule)
        print(f"(3) {ename:8s} twist w{k+1} (logical {field(lab[15])['field']}): classes {classes}; neutral in {ncls}; rule (neutral = top class): {rule}", flush=True)
out["selection_rule"] = sel
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12773_round.json"), "w"), indent=1, default=str)
