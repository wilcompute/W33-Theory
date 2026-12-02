r"""Pass 12779 (E8 dictionary test): is the caging SU(3) colour or family?  In the 45-qutrit three-generation code (Pass 12764: universal
rows s x (1,1,1), family-weighted rows s x (0,1,2), one logical per generation), enumerate the weight-3 hopping representatives, their
logical action and the generations they touch, and test whether a family-SU(3) Cartan holonomy (phase omega^{t g} on generation g) cages the
single-generation class (1,0,0) or the cross-generation class (1,1,1); compare with unrestricted Z3 phases.
usage: py -3 analysis/explore_pass12779_family.py"""
import os, io, json, contextlib, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("variants = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "f"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
rows_univ, rows_fam, fam, c45, cells = G["rows_univ"], G["rows_fam"], G["fam"], G["c45"], G["cells"]
FG = {"__file__": os.path.join(HERE, "explore_pass12778_frontier.py"), "__name__": "q"}
fsrc = open(os.path.join(HERE, "explore_pass12778_frontier.py"), encoding="utf-8").read().split("def evaluate")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(fsrc, FG)
nullspace_mod, rank3, amp = FG["G"]["nullspace_mod"], FG["_rank3"], FG["amp"]
OUT = {}
SA = np.vstack([rows_univ, rows_fam]) % 3
LX = (fam * c45) % 3
SB = nullspace_mod(np.vstack([SA, LX]) % 3, 3) % 3
n = SA.shape[1]; rB = rank3(SB); gen = np.array([g for (w, g) in cells])
print("n", n, "rank SA", rank3(SA), "rank SB", rB, "logical X rows", LX.shape[0])
found = []
for w in (1, 2, 3):
    for sup in itertools.combinations(range(n), w):
        for vals in itertools.product((1, 2), repeat=w):
            v = np.zeros(n, int); v[list(sup)] = vals
            if ((SA @ v) % 3).any(): continue
            if rank3(np.vstack([SB, v])) == rB: continue
            found.append(v)
    if found: print("min hopping weight", w, "reps", len(found)); break
pair = np.array([[int(LX[g] @ v) % 3 for g in range(3)] for v in found])
from collections import Counter
print("logical action (pairing with LX per generation):", Counter(map(tuple, pair)).most_common(8))
spread = Counter(tuple(sorted(set(gen[np.nonzero(v)[0]]))) for v in found)
print("generations touched by reps:", spread.most_common())
for target in ((1, 0, 0),):
    cls = [v for v, p in zip(found, pair) if tuple(p) == target]
    a = np.array([float(amp(v, SA, scale=2)) for v in cls])
    print(f"class {target}: {len(cls)} reps, C_J no phase {a.sum():.4f}"); OUT.setdefault(str(target), {})["C_nophase"] = float(a.sum()); OUT[str(target)]["n_reps"] = len(cls)
    Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cls])
    W3 = np.exp(2j*np.pi/3) ** np.arange(3)
    for t in range(3):
        k = (t * gen) % 3
        fv = float(abs((a * W3[(Sg @ k) % 3]).sum())); OUT[str(target)].setdefault("family_holonomy", []).append(fv); print(f"   family holonomy t={t}: |C_J| = {fv:.4f}")
for target in ((1, 1, 1),):
    cls = [v for v, p in zip(found, pair) if tuple(p) == target]
    a = np.array([float(amp(v, SA, scale=2)) for v in cls])
    Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cls])
    OUT.setdefault(str(target), {})["C_nophase"] = float(a.sum()); OUT[str(target)]["n_reps"] = len(cls); print(f"class {target}: {len(cls)} reps, amps {sorted(set(np.round(a,4)))}, C_J no phase {a.sum():.4f}")
    W3 = np.exp(2j*np.pi/3) ** np.arange(3)
    for t in range(3):
        k = (t * gen) % 3
        fv = float(abs((a * W3[(Sg @ k) % 3]).sum())); OUT[str(target)].setdefault("family_holonomy", []).append(fv); print(f"   family holonomy t={t}: |C_J| = {fv:.4f}")
    sup = sorted(set(np.nonzero(np.abs(Sg).sum(0))[0])); print("   support size", len(sup))
    best = None
    for ks in itertools.product(range(3), repeat=min(len(sup), 12)):
        k = np.zeros(n, int); k[sup[:12]] = ks
        val = abs((a * W3[(Sg @ k) % 3]).sum())
        if best is None or val < best[0]: best = (val, ks)
    OUT[str(target)]["best_Z3_first12"] = float(best[0]); print(f"   best Z3 pattern on first 12 support sites: |C_J| = {best[0]:.4f}")

OUT["generations_touched"] = {str(k): v for k, v in spread.items()}
json.dump(OUT, open(os.path.join(ROOT, "data", "explore_pass12779_family.json"), "w"), indent=1)
