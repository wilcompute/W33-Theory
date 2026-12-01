r"""Pass 12777 (1c): consistent couplings.  Representatives of one logical class differ by stabilizers and act as the same logical operator,
so their amplitudes add: C_m = sum over the B-class (penalty Delta), C_J = sum over the A-class (penalty 2 Delta) -- Pass 12769 summed C_m but
took C_J per representative.  Leading-order ratio R = C_m / C_J (balanced codes) for: Pass 12774 codes (Golay, qutrit Shor both ways), the
balanced SM code, the local 8+6 code, and ancilla-chain partitions (random, pieces 3-7) searched for the largest R.  Self-dual CSS codes:
R = 2^(d-1) exactly.
usage: py -3 analysis/explore_pass12777_classratio.py"""
import json, os, io, contextlib, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, amp = G["nullspace_mod"], G["rowspace"], G["amp"]
gsrc = open(os.path.join(HERE, "explore_pass12776_gadget.py"), encoding="utf-8").read().split("rng = np.random")[0]
GG = {"__file__": os.path.join(HERE, "explore_pass12776_gadget.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(gsrc, GG)
gadget, supp, holv, r, GX, c = (GG[k] for k in ("gadget", "supp", "holv", "r", "GX", "c"))


def class_ratio(SA, SB):
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
    rA = [v for v in lA if (v != 0).sum() == dA]; rB = [v for v in lB if (v != 0).sum() == dB]
    LA = rA[0]; LB = next(v for v in rB if int(LA @ v) % 3 == 1)
    cA = [v for v in rA if int(LB @ v) % 3 == 1]; cB = [v for v in rB if int(LA @ v) % 3 == 1]
    CJ = float(sum(amp(v, SA, scale=2) for v in cA)); Cm = float(sum(amp(v, SB) for v in cB))
    return dict(dA=int(dA), dB=int(dB), n_classA=len(cA), n_classB=len(cB), C_J_class=CJ, C_m_class=Cm,
                R=(Cm / CJ) if dA == dB else None)


out = {}
gpoly = [2, 0, 1, 2, 1, 1]
Gg = np.array([[0] * i + gpoly + [0] * (11 - 6 - i) for i in range(6)]) % 3
H = nullspace_mod(Gg, 3) % 3
SZs = []
for b_ in range(3):
    for i in range(2):
        v = np.zeros(9, dtype=np.int64); v[3 * b_ + i] = 1; v[3 * b_ + i + 1] = 2; SZs.append(v)
SXs = [np.array([1, 1, 1, 2, 2, 2, 0, 0, 0]), np.array([0, 0, 0, 1, 1, 1, 2, 2, 2])]
SA5 = np.vstack([GX, r]) % 3
tests = {"Golay [[11,1,5]]": (H, H), "qutrit Shor (hopping = block phase)": (np.array(SZs), np.array(SXs)),
         "qutrit Shor (swapped)": (np.array(SXs), np.array(SZs)), "SM original": (GX, nullspace_mod(np.vstack([GX, c]) % 3, 3) % 3),
         "balanced SM (r = c - a)": (SA5, nullspace_mod(np.vstack([SA5, c]) % 3, 3) % 3)}
SX86, SZ86, _ = gadget([[1, 3, 6, 7, 10, 12, 13, 14], [2, 4, 5, 8, 9, 11]]); tests["local 8+6"] = (SX86, SZ86)
for k, (SA, SB) in tests.items():
    out[k] = class_ratio(SA, SB)
    print(f"{k}: {out[k]}", flush=True)
rng = np.random.default_rng(11); search = []
t0 = time.time()
for p in (7, 6, 5, 4, 3):
    m = -(-len(supp) // p)
    for _ in range(40):
        perm = list(rng.permutation(supp)); parts = [perm[i * p:(i + 1) * p] for i in range(m)]
        SX, SZ, _ = gadget(parts); cr = class_ratio(SX, SZ)
        nh = sum(1 for v in holv if all(((r[list(P)] * v[list(P)]).sum()) % 3 == 0 for P in parts))
        search.append(dict(p=p, parts=[list(map(int, P)) for P in parts], holomorphic_weight3=nh, max_X_weight=int((SX != 0).sum(1).max()), **cr))
    bal = [s for s in search if s["p"] == p and s["R"]]
    print(f"p={p}: balanced {len(bal)}/40, R range {min(s['R'] for s in bal):.2f}-{max(s['R'] for s in bal):.2f}, R>2.61: {sum(s['R'] > 2.61 for s in bal)} ({time.time()-t0:.0f}s)", flush=True)
best = max((s for s in search if s["R"]), key=lambda s: s["R"])
print("best partition:", best, flush=True)
out["search"] = search; out["best"] = best
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12777_classratio.json"), "w"), indent=1)
