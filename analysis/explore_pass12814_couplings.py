r"""Pass 12814 -- renormalisable couplings of the explicit three-generation Z3 trinification model (pass 12813).

Families: one 27 = (3,3b,1)+(1,3,3b)+(3b,1,3) at each fixed point (0,0,n), n = 0,1,2.  A T1 T1 T1 coupling is allowed iff
(i) the space-group rule holds -- fixed points equal or all distinct along the line (n1+n2+n3 = 0 mod 3), and
(ii) the full 16-dimensional gauge momentum is conserved, w1 + w2 + w3 = 0 (this includes every extra U(1) of the model).
We enumerate all triples of the 81 weights and classify the surviving SU(3)^3 invariants:
   Yukawa  (3,3b,1)(1,3,3b)(3b,1,3)   -> quark/lepton masses, D couplings to leptoquark channels
   [CL]^3  (3,3b,1)^3                 -> QQD-type (baryon violating with the next)
   [LR]^3  (1,3,3b)^3                 -> lepton/Higgs self couplings (mu terms, e^c L H_d)
   [RC]^3  (3b,1,3)^3                 -> u^c d^c D^c-type
E6 would allow all four with one coefficient.  Forbidding [CL]^3 or [RC]^3 removes renormalisable proton decay via D.
"""
import json, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
e6 = None
g0, _, _ = m.spectrum(V, (z, z, z)); e6 = [c for c in m.components(g0) if len(c) == 72][0]
a2s = [c for c in m.components(g) if len(c) == 6 and np.linalg.norm(c[:, 8:]) < 1e-6]
tri = [c for c in a2s if np.linalg.matrix_rank(np.vstack([e6[:, :8], c[:, :8]])) == 6]
fr = [m.su3_frame(c) for c in tri]
states = []   # (fixed point n, block, weight)
for n in range(3):
    s0, s1 = tw[(0, 0, n)]
    for w in s0:
        lab = tuple(m.label(w, f) for f in fr)
        nz = [i for i in range(3) if lab[i] != "1"]
        if len(nz) == 2: states.append((n, tuple(nz), lab, w))
blocks = sorted({s[1] for s in states})
res = dict(n_states=len(states), blocks={str(b): sum(1 for s in states if s[1] == b) for b in blocks})
W = np.array([s[3] for s in states]); Nfp = np.array([s[0] for s in states]); B = [s[1] for s in states]
counts = {}; fp_pattern = {}
n = len(states)
for i in range(n):
    S = W[i] + W
    for j in range(i, n):
        r = -(S[j])
        hit = np.where(np.all(np.abs(W[j:] - r) < 1e-6, axis=1))[0] + j
        for k in hit:
            fps = (Nfp[i], Nfp[j], Nfp[k])
            if (sum(fps) % 3) != 0: continue
            typ = tuple(sorted([B[i], B[j], B[k]]))
            counts[str(typ)] = counts.get(str(typ), 0) + 1
            pat = "same" if len(set(fps)) == 1 else "distinct"
            fp_pattern[str(typ) + "|" + pat] = fp_pattern.get(str(typ) + "|" + pat, 0) + 1
# momentum-conserving triples that FAIL only the space-group rule (to see which rule does the work)
viol = {}
for i in range(n):
    S = W[i] + W
    for j in range(i, n):
        hit = np.where(np.all(np.abs(W[j:] + S[j]) < 1e-6, axis=1))[0] + j
        for k in hit:
            if (Nfp[i] + Nfp[j] + Nfp[k]) % 3:
                typ = str(tuple(sorted([B[i], B[j], B[k]]))); viol[typ] = viol.get(typ, 0) + 1
res.update(allowed_invariants=counts, by_fixed_point_pattern=fp_pattern, momentum_ok_but_spacegroup_forbidden=viol)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12814_couplings.json"), "w"), indent=1)
