r"""Pass 12791 (5): the qutrit Pauli group Delta(27) = <X, Z> (shift, clock on a qutrit) as a minimal non-abelian colour group.
(i) Characters: every non-central element omega^a X^b Z^c has tr = 0 on the 3 and on Lambda^2 = 3-bar.
(ii) As a colour holonomy on the balanced code's hopping class.  For U = omega^a X^b Z^c, the shift X^b permutes colour orientations, and every
orientation of a coloured representative is itself a class member of equal amplitude, so X^b leaves the class sum invariant; only the clock
part omega^a Z^c acts, giving each representative the product of its fields' diagonal phases.  Result: filtering iff c != 0 -- trace zero
(true of all non-central elements) is NOT sufficient for non-diagonal holonomies; the Pass 12782 lemma implicitly assumed diagonal ones.  C_J(U) for all 27
elements: every non-central U should reduce C_J to the neutral core exactly.
usage: py -3 analysis/explore_pass12791_delta27.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w * w])
els = [(a, b, c, (w ** a) * np.linalg.matrix_power(X, b) @ np.linalg.matrix_power(Z, c)) for a in range(3) for b in range(3) for c in range(3)]
chars = []
for a, b, c, U in els:
    t3 = np.trace(U); tL2 = 0.5 * (t3 ** 2 - np.trace(U @ U))
    chars.append(dict(a=a, b=b, c=c, central=(b == 0 and c == 0), tr3=complex(np.round(t3, 12)), trLambda2=complex(np.round(tL2, 12))))
ok_chars = all(abs(x["tr3"]) < 1e-9 and abs(x["trLambda2"]) < 1e-9 for x in chars if not x["central"])
print("Delta(27): every non-central element has tr_3 = tr_Lambda2 = 0:", ok_chars, flush=True)
src = open(os.path.join(HERE, "explore_pass12779_families.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12779_families.py"), "__name__": "f"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, rowspace, GX, r, c, amp, q = (G[k] for k in ("nullspace_mod", "rowspace", "GX", "r", "c", "amp", "q"))
SA = np.vstack([GX, r]) % 3; SB = nullspace_mod(np.vstack([SA, c]) % 3, 3) % 3
KA = nullspace_mod(SA, 3) % 3; KB = nullspace_mod(SB, 3) % 3
RA = {tuple(x) for x in rowspace(SA)}; RB = {tuple(x) for x in rowspace(SB)}
lA = [v for v in rowspace(KA) if v.any() and tuple(v) not in RB]; lB = [v for v in rowspace(KB) if v.any() and tuple(v) not in RA]
vA = next(v for v in lA if (v != 0).sum() == 3); vB = next(v for v in lB if (v != 0).sum() == 3 and int(vA @ v) % 3 == 1)
cA = [v for v in lA if (v != 0).sum() == 3 and int(vB @ v) % 3 == 1]
a = np.array([float(amp(v, SA, scale=2)) for v in cA])
Sg = [np.where(v == 1, 1, np.where(v == 2, -1, 0))[:15] for v in cA]
Wt = [tuple(np.round(s_ @ q[:, 2:], 6)) for s_ in Sg]
# fundamental colour weights from the quark Q sites
names = G["names"]; fund = sorted({tuple(np.round(q[i, 2:], 6)) for i in range(15) if names[i] == "Q"})
res = []
for a_, b_, c_, U in els:
    U = (w ** a_) * np.linalg.matrix_power(Z, c_)          # colour permutation X^b maps each orientation onto another class member of equal amplitude: only the clock part acts on the class sum
    tot = 0
    for amp_v, s_ in zip(a, Sg):
        f = 1.0 + 0j
        for i in range(15):
            if s_[i] == 0 or names[i] not in ("Q", "u^c", "d^c"): continue
            cw = tuple(np.round(q[i, 2:], 6))
            if names[i] == "Q": k = fund.index(cw); quark = s_[i] > 0
            else: k = fund.index(tuple(-x for x in cw)); quark = s_[i] < 0          # u^c, d^c carry anticolour
            f *= U[k, k] if quark else np.conj(U[k, k])
        tot += amp_v * f
    res.append(dict(a=a_, b=b_, c=c_, central=(b_ == 0 and c_ == 0), C_J=float(abs(tot))))
nc = [x["C_J"] for x in res if not x["central"]]; cen = [x["C_J"] for x in res if x["central"]]
clock = [x["C_J"] for x in res if x["c"] != 0]; shift_only = [x["C_J"] for x in res if x["c"] == 0 and x["b"] != 0]
print(f"clock part c != 0 ({len(clock)} elements): C_J in [{min(clock):.4f}, {max(clock):.4f}]; pure shifts ({len(shift_only)}): {sorted(set(round(v,4) for v in shift_only))}", flush=True)
core = float(sum(amp_v for amp_v, wv in zip(a, Wt) if all(abs(x) < 1e-9 for x in wv)))
print(f"balanced code: C_J no holonomy {a.sum():.4f}; neutral core {core:.4f}; non-central Delta(27) holonomies give C_J in [{min(nc):.4f}, {max(nc):.4f}]; central give {sorted(set(round(x,4) for x in cen))}", flush=True)
json.dump(dict(filtering_iff_clock=bool(max(clock) - core < 1e-9 and min(shift_only) > core + 0.5), clock_CJ=[min(clock), max(clock)], shift_only_CJ=sorted(set(round(v, 6) for v in shift_only)), characters_ok=ok_chars, neutral_core=core, C_nophase=float(a.sum()), elements=res), open(os.path.join(ROOT, "data", "explore_pass12791_delta27.json"), "w"), indent=1)
