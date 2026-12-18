"""Pass 12986, part 2 (exact): (a) which two-loop Yukawa diagrams can feed theta when the coupling is universal; (b) real multiplets and CP; (c) where can SO(3) x SO(10) come from; (d) perturbativity with doubled partners;
 (e) Dirac operator on the sphere with flux 3."""
import io, contextlib, itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
# (a) a quark line through heavy partners: each partner U or D has an entry and an exit vertex.  Entry of D emits H^(L/R) number +1, exit -1; for U entry -1, exit +1.  The doublet between partners is L (couples to H) or R (couples to H').
#     Mass operator for up quarks: external entry-type charge (-1, L) and (+1, R); down: (+1, L), (-1, R).  Remaining vertices are contracted in pairs of opposite charge and equal chirality.  A diagram is 1PI if no partner or doublet line can be cut.
def chains(word, ext):
    n = len(word); res = []
    for ch in itertools.product("LR", repeat=n - 1):
        q = ("L",) + ch + ("R",); vs = []
        for i, w in enumerate(word): s = 1 if w == "D" else -1; vs += [(2 * i, s, q[i]), (2 * i + 1, -s, q[i + 1])]
        for e1, e2 in itertools.permutations(range(2 * n), 2):
            if vs[e1][1:] != (ext[0], "L") or vs[e2][1:] != (ext[1], "R"): continue
            rest = [v for k, v in enumerate(vs) if k not in (e1, e2)]
            def match(r):
                if not r: yield []; return
                a = r[0]
                for k in range(1, len(r)):
                    if r[k][1] == -a[1] and r[k][2] == a[2]:
                        for m in match(r[1:k] + r[k + 1:]): yield [(a[0], r[k][0])] + m
            for m in match(rest):
                pi = all(any(a <= cut < b for a, b in m) for cut in range(2 * n - 1)); res.append(dict(chir="".join(q), ext=(e1, e2), loops=m, one_particle_irreducible=pi))
    return res
tab = {}
for nm, ext in (("up", (-1, 1)), ("down", (1, -1))):
    for w in itertools.product("UD", repeat=3):
        r = chains(w, ext)
        if r: tab[f"{nm}: {''.join(w)}"] = dict(diagrams=len(r), one_particle_irreducible=sum(x["one_particle_irreducible"] for x in r))
out["two_loop_chains"] = tab; print("(a)", tab)
alt = {"up": "DUD", "down": "UDU"}; out["alternating_irreducible"] = {k: tab.get(f"{k}: {w}", dict(one_particle_irreducible=0))["one_particle_irreducible"] for k, w in alt.items()}; print("    chains that alternate and could give a Jarlskog-type invariant with Y^-1:", out["alternating_irreducible"])
# (b) partners in ONE real multiplet per family (45, 10): mass 45_a 45_b M_ab is symmetric; parity makes it hermitian -> real.  Then Y_u, Y_d are real and delta_CKM = 0.  SO(10)-adjoint vev couples antisymmetrically (f_xyz) -> i A_ab: allowed.
rng = np.random.default_rng(0)
def jar(im):
    o = []
    for _ in range(200):
        M = []
        for q in range(2): S = rng.normal(size=(3, 3)); S = S + S.T; A = rng.normal(size=(3, 3)); M.append(S + im * 1j * (A - A.T) + 8 * np.diag([4, 2, 1]))
        Vv = np.linalg.eigh(M[0])[1].conj().T @ np.linalg.eigh(M[1])[1]; o.append(abs((Vv[0, 0] * Vv[1, 1] * Vv[0, 1].conj() * Vv[1, 0].conj()).imag))
    return max(o)
out["jarlskog_real_multiplets"] = jar(0.); out["jarlskog_with_adjoint_vev"] = jar(.5); print("(b) max Jarlskog: real multiplets", out["jarlskog_real_multiplets"], "with antisymmetric adjoint coupling", round(out["jarlskog_with_adjoint_vev"], 3))
# (c) dimensions
assert 45 + 15 + 10 * 6 + 2 * 16 * 4 == 248 and 30 * 29 // 2 == 45 * (1 + 5) + 54 * 3 + 3; out["origins"] = {"E8 -> SO(10)xSU(4)": "248 = (45,1)+(1,15)+(10,6)+(16,4)+(16bar,4bar): SO(3) triplets of 16 and 10, only one 45", "SO(30) -> SO(10)xSO(3)": "435 = (45,1)+(45,5)+(54,3)+(1,3): a triplet of 54, no 16"}
# (d) one-loop 1/alpha_G: one 45 + one 10 per family against doubled (Dirac) partners, median masses of Pass 12985
mu, md = np.array([.7587, 493.7, 145314.]), np.array([79.1, 2941., 11871.]); vp, MG = 9e10, 5e16; Lg = lambda m: np.log(MG / (m * vp)).clip(0); base = 46.4
for nm, f in (("one real multiplet", 1), ("doubled", 2)): out[f"inverse_alpha_{nm}"] = float(base - f * (2 / 3 * 8 * Lg(mu).sum() + 2 / 3 * Lg(md).sum()) / (2 * math.pi)); print("(d)", nm, "1/alpha_G =", round(out[f"inverse_alpha_{nm}"], 1))
# (e) lattice-free check: Dirac operator on S^2 with monopole flux n in the spin-weighted basis: D = [[0, a],[a^+, 0]], a lowers spin weight s = (n+1)/2 -> (n-1)/2; kernel = states with j = (n-1)/2
def zero(n): jm = (n - 1) / 2; return int(2 * jm + 1), jm
for n in (1, 2, 3, 4): z = zero(n); out[f"sphere_flux_{n}"] = dict(families=z[0], spin=z[1], real_representation=float(z[1]).is_integer()); print("(e) flux", n, out[f"sphere_flux_{n}"])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12986_structure.json"), "w"), indent=1, default=float)
