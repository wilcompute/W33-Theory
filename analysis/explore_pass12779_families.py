r"""Pass 12779 (addendum): is the two-family structure of the hopping class universal?  For the original SM code (25 minimal hopping
representatives), the balanced 15-qutrit code (16) and the local 8+6 code (4, on the 15 SM sites + 1 ancilla): split the class into
gauge-neutral and coloured representatives (charges summed over SM sites; the ancilla is neutral), and compute the leading |C_J| under the
best colour-Cartan holonomy (and colour + centre + lepton + global), i.e. how much of the hopping SM colour flux alone can cage.
usage: py -3 analysis/explore_pass12779_families.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12778_cage.py"), encoding="utf-8").read().split("\ndef disc_search")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12778_cage.py"), "__name__": "c"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, code_8p6, GX, r, c, amp = (G[k] for k in ("nullspace_mod", "rowspace", "code_8p6", "GX", "r", "c", "amp"))
bsrc = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
B = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(bsrc, B)
q, B3, Lnum, names = B["q"], B["B3"], B["Lnum"], B["names"]
W3 = np.exp(2j * np.pi / 3) ** np.arange(3)
out = {}
for name, (SA, cc) in (("original", (GX % 3, c)), ("balanced15", (np.vstack([GX, r]) % 3, c)), ("local_8p6", code_8p6())):
    n = SA.shape[1]; SB = nullspace_mod(np.vstack([SA, cc]) % 3, 3) % 3
    KA = nullspace_mod(SA % 3, 3) % 3; KB = nullspace_mod(SB % 3, 3) % 3
    RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
    lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
    dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
    vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
    cA = [v for v in lA if (v != 0).sum() == dA and int(vB @ v) % 3 == 1]
    aA = np.array([float(amp(v, SA, scale=2)) for v in cA])
    Sg = np.array([np.where(v == 1, 1, np.where(v == 2, -1, 0)) for v in cA])
    S15 = Sg[:, :15]
    col = S15 @ q[:, 2:]; neutral = np.all(np.abs(S15 @ q) < 1e-9, axis=1); coloured = np.abs(col).sum(1) > 1e-9
    fam = dict(neutral=dict(n=int(neutral.sum()), amp=float(aA[neutral].sum()),
                            content=sorted({" ".join(sorted(("~" if s < 0 else "") + names[i] for i, s in enumerate(row) if s)) for row in S15[neutral]})),
               coloured=dict(n=int(coloured.sum()), amp=float(aA[coloured].sum())),
               other=dict(n=int((~neutral & ~coloured).sum()), amp=float(aA[~neutral & ~coloured].sum())))
    basis = np.column_stack([np.round(6 * q[:, 0]), np.round(2 * q[:, 1])] + [np.round(q[:, j]) for j in range(2, q.shape[1])] + [B3, Lnum, np.ones(15)]).astype(int) % 3
    basis = np.vstack([basis, np.zeros((n - 15, basis.shape[1]), int)])      # ancilla sites carry no SM charge
    labels = ["6Y", "2T3"] + [f"colour{j}" for j in range(q.shape[1] - 2)] + ["3B", "L", "1"]
    cols = [i for i, l in enumerate(labels) if l.startswith("colour")]
    def best(idx):
        b = None
        for co in itertools.product(range(3), repeat=len(idx)):
            full = np.zeros(basis.shape[1], int); full[idx] = co
            v = abs((aA * W3[(Sg % 3 @ ((basis @ full) % 3)) % 3]).sum())
            if b is None or v < b[0]: b = (float(v), {labels[i]: int(x) for i, x in zip(idx, co) if x})
        return b
    bc = best(cols); ba = best(list(range(len(labels))))
    out[name] = dict(n_reps=len(cA), C_nophase=float(aA.sum()), families=fam, colour_holonomy=dict(C=bc[0], h=bc[1]), all_SM_holonomy=dict(C=ba[0], h=ba[1]))
    print(f"{name}: {len(cA)} reps, C {aA.sum():.4f}; neutral {fam['neutral']['n']} (amp {fam['neutral']['amp']:.4f}) {fam['neutral']['content']}; "
          f"coloured {fam['coloured']['n']} (amp {fam['coloured']['amp']:.4f}); other {fam['other']['n']}", flush=True)
    print(f"   colour holonomy -> |C| {bc[0]:.4f} ({aA.sum()/bc[0]:.2f}x) {bc[1]};  all SM holonomy -> {ba[0]:.4f} ({aA.sum()/ba[0]:.2f}x) {ba[1]}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12779_families.json"), "w"), indent=1)
# exact two-block ratios for the original code under its best colour-only and all-SM holonomies
levels_phase, matter_levels = G["levels_phase"], G["matter_levels"]
SA = GX % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
dA = min((v != 0).sum() for v in lA); dB = min((v != 0).sum() for v in lB)
vA = next(v for v in lA if (v != 0).sum() == dA); vB = next(v for v in lB if (v != 0).sum() == dB and int(vA @ v) % 3 == 1)
gs = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3]
_, lm = matter_levels(SA, SB, gs, vB); gm = (0.5 * (lm[:, 1] + lm[:, 2]) - lm[:, 0]) / 3
basis = np.column_stack([np.round(6 * q[:, 0]), np.round(2 * q[:, 1])] + [np.round(q[:, j]) for j in range(2, q.shape[1])] + [B3, Lnum, np.ones(15)]).astype(int) % 3
labels = ["6Y", "2T3"] + [f"colour{j}" for j in range(q.shape[1] - 2)] + ["3B", "L", "1"]
for key in ("colour_holonomy", "all_SM_holonomy"):
    h = out["original"][key]["h"]; coef = np.array([h.get(l, 0) for l in labels]); k = (basis @ coef) % 3
    J = 2 * np.abs(levels_phase(SB, SA, [g / 2 for g in gs], vA, 2 * np.pi * k / 3) @ W3) / 3
    out["original"][key]["exact_ratio"] = (gm / J).tolist()
    print(f"original, {key} {h}: exact g_m/|J| " + ", ".join(f"{g}:{x:.3g}" for g, x in zip(gs, gm / J)), flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12779_families.json"), "w"), indent=1)
