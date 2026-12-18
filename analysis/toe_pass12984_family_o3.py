"""Pass 12984, part 1.  Exact parity and intact SO(10) multiplets.
 THEOREM.  Let P: psi_i -> U_ij psi_j^dagger act on three 16s (E6: 27s), P^2 = 1.  A family transformation psi -> g psi commutes with P iff g U g^T = U.  P^2 = 1 gives U U^* = 1, i.e.
 U = U^T for unitary U (the antisymmetric case needs an even number of families).  A symmetric unitary U is V V^T, so in the basis V every commuting g is real: G is a subgroup of O(3).
 Hence (i) the largest connected family group is SO(3), families are its vector; (ii) its Cartan charges are (a, 0, -a) for EVERY member of the multiplet; (iii) all gauge anomalies of G vanish.
 Pass 12983 missed this because it fixed the family labels (P: Q_i -> Q^c_i only) and kept only non-negative charges for equal charges on Q and Q^c.
 Below: exhaustive charge check; tomotope group; flavour fits with charges (1,0,-1); leptons with the same charges."""
import io, contextlib, itertools, json, math, os, sys
from collections import Counter
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
# --- fixed algebra of X -> -X^T inside su(3) (U = 1)
B = []
for i in range(3):
    for j in range(i + 1, 3):
        a = np.zeros((3, 3), complex); a[i, j] = a[j, i] = 1; B.append(a); b = np.zeros((3, 3), complex); b[i, j] = -1j; b[j, i] = 1j; B.append(b)
B += [np.diag([1., -1, 0]).astype(complex), np.diag([1., 1, -2]).astype(complex)]
A = np.array([np.r_[(x + x.T).real.ravel(), (x + x.T).imag.ravel()] for x in B]).T; res["commuting_algebra_dimension"] = 8 - int(np.linalg.matrix_rank(A)); assert res["commuting_algebra_dimension"] == 3
w = np.sort(np.linalg.eigvalsh(B[1])); assert np.allclose(w, [-1, 0, 1])
# --- exhaustive: charges -4..4, parity allowed to permute families
R = range(-4, 5); S3 = list(itertools.permutations(range(3))); cnt = Counter(); pats = set()
def pc(q, qc): return any(all(qc[s[i]] == -q[i] for i in range(3)) for s in S3)
for q in itertools.product(R, repeat=3):
    if q == (0, 0, 0): continue
    cnt["SO(10)/E6: all charge vectors"] += 1
    if pc(q, q):                                                       # intact 16: Q, Q^c, L, L^c all carry q_i
        cnt["SO(10)/E6: commute with P"] += 1; pats.add(tuple(sorted(q))); assert sum(q) == 0 and sum(x ** 3 for x in q) == 0
res["charges"] = dict(cnt); res["charge_patterns_intact_multiplets"] = sorted(map(list, pats)); assert all(p[1] == 0 and p[0] == -p[2] for p in pats)
print("(1) intact SO(10)/E6 multiplets: commuting algebra dimension", res["commuting_algebra_dimension"], "= so(3);", dict(cnt), "patterns", sorted(pats))
# trinification (3,3b,1) = Q, (3b,1,3) = Q^c, (1,3,3b) = L self-conjugate under L <-> R: L charges must be (a,0,-a); Q_i, -Q_i free; SU(3)^2 F: sum q = 0
tri = [q for q in itertools.combinations_with_replacement(range(-3, 4), 3) if sum(q) == 0 and len(set(q)) == 3]; res["trinification_quark_patterns"] = [list(t) for t in tri]; print("    trinification: quark patterns with sum 0:", tri, "; lepton charges again (a,0,-a)")
# --- tomotope group (Monson-Pellicer-Williams, Example 4.3)
def cyc(*c):
    p = list(range(12))
    for a, b in c: p[a - 1], p[b - 1] = b - 1, a - 1
    return tuple(p)
rho = [cyc((5, 10), (6, 9), (7, 12), (8, 11)), cyc((1, 6), (2, 5), (3, 8), (4, 7)), cyc((5, 9), (6, 10), (7, 11), (8, 12)), cyc((5, 8), (6, 7), (9, 12), (10, 11))]; mul = lambda a, b: tuple(b[x] for x in a); e = tuple(range(12))
def gen(g):
    s = {e}; f = [e]
    while f: f = [y for y in {mul(x, h) for x in f for h in g} if y not in s]; s |= set(f)
    return s
inv = lambda a: tuple(np.argsort(a).tolist()); T = gen(rho); tet = gen([rho[0], rho[1], rho[2]]); hemi = gen([rho[0], rho[1], rho[3]]); order = lambda g: next(k for k in range(1, 13) if (lambda x: x == e)(__import__("functools").reduce(mul, [g] * k)))
cl = set(); todo = set(T); classes = []
while todo:
    x = next(iter(todo)); c = {mul(mul(inv(g), x), g) for g in T}; classes.append(c); todo -= c
def normal_closure(x): return gen(list({mul(mul(inv(g), x), g) for g in T}))
V16 = [x for x in T if order(x) == 2 and len(normal_closure(x)) in (4, 8, 16)]; N4 = {frozenset(normal_closure(x)) for x in V16 if len(normal_closure(x)) == 4}
res["tomotope"] = dict(order=len(T), classes=len(classes), facet_group_orders=[len(tet), len(hemi)], shared=len(tet & hemi), normal_four_groups=len(N4), orders=dict(sorted(Counter(map(order, T)).items())))
# 2^4 = (2-dim S3 module) x F_2^2: 9 characters in 3 orbits of size 3 and one regular orbit of 6: irreps 1,1,2 + six triplets + one sextet, 6 + 54 + 36 = 96
assert len(T) == 96 and len(N4) == 3 and len(classes) == 10 and 6 + 6 * 9 + 36 == 96; inter = {len(set(a) & set(b)) for a, b in itertools.combinations(N4, 2)}; assert inter == {1}
res["tomotope"].update(triplets=6, sextets=1, normal_V4_pairwise_intersections=list(inter), facet_meets_normal={n: sorted(len(set(v) & s) for v in N4) for n, s in (("tetrahedral", tet), ("hemioctahedral", hemi))}); print("(2) tomotope group:", res["tomotope"])
# action on the four characters-orbits: a triplet of T with kernel K is the rotation (or signed) S4 triplet; realise it: T acts on the 3 nontrivial characters of 2^4 in one orbit by signed permutations
E16 = gen([x for v in N4 for x in v]); assert len(E16) == 16; El = sorted(E16); gens16 = []
for x in El:
    if x not in gen(gens16): gens16.append(x)
chars = []
for s in itertools.product((1, -1), repeat=4):
    if min(s) == 1: continue
    d = {e: 1}; 
    for g, v in zip(gens16, s): d.update({mul(x, g): c * v for x, c in list(d.items())})
    chars.append(d)
trans = None; S3c = [x for x in tet & hemi]; trip = []; seen = set()
for ci, c in enumerate(chars):
    if ci in seen: continue
    orb = []; 
    for g in S3c:
        d = {x: c[mul(mul(g, x), inv(g))] for x in El}; k = chars.index(d)
        if k not in orb: orb.append(k)
    seen |= set(orb)
    if len(orb) == 3: trip.append(orb)
    else: assert len(orb) == 6
def rep(g, orb, sgn):                                                      # g = t s with t in E16, s in the shared S3 (a complement)
    for s in S3c:
        t = mul(g, inv(s))
        if t in E16: break
    M = np.zeros((3, 3))
    for a, k in enumerate(orb):
        d = {x: chars[k][mul(mul(s, x), inv(s))] for x in El}; M[orb.index(chars.index(d)), a] = chars[k][mul(mul(inv(e), t), e)]
    odd = order(s) == 2
    return M * (-1 if odd and sgn < 0 else 1)
cols = {}; assert len(trip) == 3
for oi, orb in enumerate(trip):
    for g3 in [x for x in T if order(x) == 3][:1]:
        M3 = rep(g3, orb, 1); lam, U3 = np.linalg.eig(M3); assert np.allclose(np.linalg.matrix_power(M3, 3), np.eye(3))
        for name, pool in (("shared triangle group S3", tet & hemi), ("tetrahedral facet", tet), ("hemioctahedral facet", hemi), ("whole group", T)):
            z = next(x for x in tet & hemi if order(x) == 3); lam, U3 = np.linalg.eig(rep(z, orb, 1)); out = set()
            for x in pool:
                if order(x) != 2: continue
                Mx = rep(x, orb, 1); ev, vec = np.linalg.eigh((Mx + Mx.T) / 2); assert np.allclose(Mx, Mx.T)
                one = [i for i in range(3) if sum(abs(ev - ev[i]) < 1e-9) == 1]
                for i in one: out.add(tuple(sorted(np.round(np.abs(U3.conj().T @ vec[:, i]) ** 2, 4).tolist())))
            cols.setdefault(name, set()).update(out)
res["mixing_columns"] = {k: sorted(map(list, v)) for k, v in cols.items()}; print("    columns |U_alpha|^2 fixed by (shared Z3 for charged leptons, Z2 for neutrinos):", res["mixing_columns"])
s13 = .0220; tm1 = 1 - 2 / (3 * (1 - s13)); tm2 = 1 / (3 * (1 - s13)); J = (.3092, .0087); res["solar_angle"] = dict(TM1=tm1, TM2=tm2, JUNO=J, pull_TM1=(tm1 - J[0]) / J[1], pull_TM2=(tm2 - J[0]) / J[1]); print("    sin^2 theta_12:", {k: np.round(v, 4) for k, v in res["solar_angle"].items()})
# --- (3) quarks
src = open(os.path.join(ROOT, "analysis", "toe_pass12983_selection.py"), encoding="utf-8").read().split("out = {}; lc, hc")[0]; G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
est, m_vec, lo, hi = (G[k] for k in ("estimate", "m_vec", "lo", "hi")); old = json.load(open(os.path.join(ROOT, "data", "toe_pass12983_selection.json")))["flavour"]
rs = []
for r in range(3): rs.append(est(m_vec((2, 1, 0)), lo, hi, f"charges (1,0,-1), run {r}", N=1200000, seed=[-1.1, .1, 2.4, 2.8, 2., 1.7, 1.3] if r else None))
P = float(np.mean([x[0] for x in rs])); H = np.concatenate([x[2] for x in rs]); W = np.concatenate([x[3] for x in rs]); W /= W.sum(); rg = np.random.default_rng(1); idx = rg.choice(len(H), 60000, p=W); eps = 10 ** H[idx, 0]
res["quarks"] = dict(P=P, runs=[x[0] for x in rs], relative_to_no_parity=P / old["null"][0], previous_320=old["commuting_320"][0], eps=np.quantile(eps, [.16, .5, .84]).tolist()); print("(3)", res["quarks"])
np.savez_compressed(os.path.join(ROOT, "data", "toe_pass12984_models.npz"), H=H[idx].astype(np.float32))
# --- (4) leptons, same charges, same eps; Majorana operators (l H)^2 carry l_i + l_j, spurion charge s; s = 0 is the neutral (parity-symmetric) choice
n = 600000; C = lambda: np.exp(rg.normal(0, .5, (n, 3, 3))) * np.exp(1j * rg.uniform(0, 2 * np.pi, (n, 3, 3))); DM = 7.5e-5, 2.5e-3; res["leptons"] = {}
def lep(l, s, quasi=True):
    l = np.array(l, float); ee = eps[rg.integers(len(eps), size=n)][:, None, None]; D = np.abs(l[:, None] - l[None]); st = np.cumsum(rg.uniform(0, 4, (n, 3)), 1)[:, ::-1]; st = st - st[:, 2:]; x = C() * ee ** D; Y = np.einsum("nia,na,nja->nij", x, 10 ** -st * rg.choice([-1., 1.], (n, 3)), x.conj())
    U, sv, _ = np.linalg.svd(Y); c = C(); Nm = (c + c.transpose(0, 2, 1)) / 2 * ee ** np.abs(l[:, None] + l[None] - s); V, t, _ = np.linalg.svd(Nm); u = np.abs(np.einsum("nji,njk->nik", U.conj(), V)) ** 2; m = t[:, ::-1]; u = u[:, ::-1, ::-1]                # ascending: rows e mu tau, columns 1 2 3 by mass
    best = np.zeros(n, bool); S = np.full(n, np.nan); mee = np.full(n, np.nan); dg = np.full(n, np.nan); no = np.zeros(n, bool); Ue = np.einsum("nji,njk->nik", U.conj(), V)[:, ::-1, ::-1][:, 0, :]
    MM = np.abs(np.einsum("nij,ni,nj->n", Nm, U[:, :, 2].conj(), U[:, :, 2].conj()))
    for ordr, (a1, a2, a3) in (("NO", (0, 1, 2)), ("IO", (1, 2, 0))):
        d21 = m[:, a2] ** 2 - m[:, a1] ** 2; d31 = np.abs(m[:, a3] ** 2 - m[:, a1] ** 2); r = d21 / d31; e3 = u[:, 0, a3]; e2 = u[:, 0, a2] / (1 - e3); m3 = u[:, 1, a3] / (1 - e3); ok = (e2 > .2) & (e2 < .45) & (m3 > .35) & (m3 < .65) & (e3 > .011) & (e3 < .044) & (r > .015) & (r < .06); k = np.sqrt(DM[1] / d31)
        S = np.where(ok, m.sum(1) * k, S); mee = np.where(ok, MM * k, mee); best |= ok; no |= ok & (ordr == "NO")
        dg = np.where(ok, np.minimum(m[:, 1] / m[:, 0], m[:, 2] / m[:, 1]) - 1, dg)
    return dict(P=float(best.mean()), hits=int(best.sum()), normal=float(no.sum() / max(best.sum(), 1)), sum_mnu_eV=np.nanquantile(S, [.16, .5, .84]).tolist() if best.any() else None, mee_eV=np.nanquantile(mee, [.16, .5, .84]).tolist() if best.any() else None, degeneracy=np.nanquantile(dg, [.16, .5, .84]).tolist() if best.any() else None)
for l, tag in (((1, -1, 0), "electron neutral: L_mu - L_tau"), ((1, 0, -1), "muon neutral"), ((0, 1, -1), "tau neutral"), ((0, 0, 0), "no family charge")):
    for s in ((0, 1, 2) if any(l) else (0,)):
        q = lep(l, s); q2 = lep(l, -s) if s else q; q = max(q, q2, key=lambda z: z["P"]); res["leptons"][f"{tag}, |s|={s}"] = q; print("(4)", tag, "|s| =", s, {k: (np.round(v, 4).tolist() if isinstance(v, list) else v) for k, v in q.items()})
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12984_family_o3.json"), "w"), indent=1, default=float)
