r"""Pass 12870a.
(1) Where are the parallel 8 reference frames?  Lift the embedded copy of the parallel order-48 group (pass 12869a) to its
    preimage in the tritangent-plane stabiliser W(F4) and list its orbits (with stabiliser orders) on: the 27 lines, the
    24 D4 roots, the 72 E6 roots, the 45 tritangent planes, the 40 trinifications.  An 8-orbit with stabiliser image C6/C3 is
    the candidate for the parallel 8-frame orbit (commit 0018ed9be, 1ce46c081).
(2) Two Higgs for the up sector: Y_u = u u^T + eps A_doublet + eps^2 B + rho w w^T with a second rank-one direction w
    (random unit vector); median c_u versus rho.
(4) Systematic sign errors at infinite photon number: fraction of triangles whose ideal-statistics Y-sign is wrong under
    static miscalibration eps (unitary e^{i eps H} on every element) -> the eps at which it crosses the decoding threshold."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
_keep = {}
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12869a_up_clebsch_iso48.py')).read().split("print(json.dumps(res, indent=1))")[0])
res = {}
Hkeys = set(H.keys())
stabMN = [(M, N) for M, N in W if frozenset(img(N, i) for i in pl) == frozenset(pl)]
def mod2key(M):
    return key(np.rint(np.linalg.lstsq(Bm, (M @ Bm).astype(float), rcond=None)[0]).astype(int) % 2)
pre = [(M, N) for M, N in stabMN if mod2key(M) in Hkeys]
res['preimage_order'] = len(pre)
def orbits(objs, act):
    seen, out = set(), []
    for o in objs:
        if o in seen: continue
        orb = {act(g, o) for g in pre}; seen |= orb; out.append(len(orb))
    return sorted(out)
lines = list(range(27))
res['orbits_on_27_lines'] = orbits(lines, lambda g, i: img(g[1], i))
D4t = [tuple(r) for r in D4]
res['orbits_on_24_D4_roots'] = orbits(D4t, lambda g, r: tuple(g[0] @ np.array(r)))
res['orbits_on_72_roots'] = orbits([tuple(r) for r in roots], lambda g, r: tuple(g[0] @ np.array(r)))
planes = [frozenset(t) for t in itertools.combinations(range(27), 3) if meet(t[0], t[1]) and meet(t[0], t[2]) and meet(t[1], t[2])]
res['orbits_on_45_planes'] = orbits(planes, lambda g, P: frozenset(img(g[1], i) for i in P))
res['orbits_on_40_trinifications'] = orbits(iso, lambda g, q: ptkey(g[0] @ np.array(q)))
# stabiliser of a point in an 8-orbit (if any), its order and its action on the plane's 3 lines
cand = {}
for name, objs, act in (('lines', lines, lambda g, i: img(g[1], i)), ('roots', [tuple(r) for r in roots], lambda g, r: tuple(g[0] @ np.array(r))),
                        ('trinifications', iso, lambda g, q: ptkey(g[0] @ np.array(q)))):
    for o in objs:
        orb = {act(g, o) for g in pre}
        if len(orb) == 8:
            st = [g for g in pre if act(g, o) == o]
            lp = Counter(tuple(pl.index(img(N, i)) for i in pl) for M, N in st)
            cand[name] = dict(stabiliser_order=len(st), stabiliser_image_on_3_lines=len(lp)); break
res['eight_orbits'] = cand
# the 16-orbit of trinifications: does the mod-2 kernel pair it into 8 pairs (= 8 frames for the 48-group)?
I4k = key(np.eye(4, dtype=int))
zs = [(M, N) for M, N in pre if mod2key(M) == I4k and not np.array_equal(M, np.eye(6, dtype=np.int64))]
res['mod2_kernel_nontrivial_elements'] = len(zs)
orb16 = None
for q in iso:
    o = {ptkey(g[0] @ np.array(q)) for g in pre}
    if len(o) == 16: orb16 = sorted(o); break
if zs and orb16:
  if True:
    z = zs[0][0]
    pairs = {frozenset([q, ptkey(z @ np.array(q))]) for q in orb16}
    res['kernel_pairs_16_orbit'] = len(pairs)
    res['pairs_are_2_element'] = all(len(pp) == 2 for pp in pairs)
    res['kernel_fixes_16_orbit_pointwise'] = all(len(pp) == 1 for pp in pairs)
  if zs and orb16 and not res['kernel_fixes_16_orbit_pointwise']:
    P0 = next(iter(pairs))
    st = [g for g in pre if frozenset(ptkey(g[0] @ np.array(q)) for q in P0) == P0]
    res['pair_stabiliser_order_in_preimage'] = len(st)
    imgs = {}
    for M, N in st: imgs.setdefault(mod2key(M), tuple(pl.index(img(N, i)) for i in pl))
    res['pair_stabiliser_order_in_48'] = len(imgs)
    def ord2(Xk):
        X = np.array(Xk).reshape(4, 4); k, Y = 1, X.copy()
        while not np.array_equal(Y, np.eye(4, dtype=int)): Y = (Y @ X) % 2; k += 1
        return k
    res['pair_stabiliser_cyclic'] = any(ord2(k_) == len(imgs) for k_ in imgs)
    res['pair_stabiliser_image_on_3_lines'] = len(set(imgs.values()))
    # are the two trinifications of a pair perpendicular or opposite?
    a_, b_ = tuple(P0)
    res['pair_relation'] = 'perpendicular' if B(a_, b_) == 0 else 'opposite'
# (2) two Higgs
rng = np.random.default_rng(128701)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
def cval(Y):
    s = np.linalg.svd(Y, compute_uv=False); return s[2] * s[0] / s[1] ** 2
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
u = np.ones(3) / np.sqrt(3)
two = {}
for rho in (0.0, 0.01, 0.03, 0.1, 0.3):
    cs = []
    for _ in range(8000):
        a = cg(4) / np.sqrt(2); A = a[0] * D1 + a[1] * D2 + a[2] * O1 + a[3] * O2
        w = cg(3); w /= np.linalg.norm(w)
        cs.append(cval(np.outer(u, u) + 0.2 * A + 0.04 * cg(3, 3) / np.sqrt(2) + rho * np.outer(w, w)))
    lc = np.log10(cs)
    two[rho] = dict(median=round(float(10 ** np.median(lc)), 3), pct_of_cu=round(float(np.mean(lc < np.log10(0.569))), 3))
res['two_higgs_up'] = {str(k): v for k, v in two.items()}
# (4) systematic sign errors at infinite statistics
src = open(os.path.join(HERE, 'explore_pass12866b_protocol_simulation.py')).read().split('rows = []')[0]
_r = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = _r
sysr = {}
for eps in (0.05, 0.1, 0.15, 0.2, 0.25):
    rates = []
    for _ in range(6):
        prep = [ru(eps) @ Vr[k] for k in range(40)]; post = [ru(eps) @ Vr[k] for k in range(40)]; refl = [ru(eps) for _ in range(40)]
        wrong = 0
        for t, (a, b, c) in enumerate(tris):
            Rb = refl[b] @ (np.eye(4) - 2 * np.outer(Vr[b], Vr[b].conj())) @ refl[b].conj().T
            a0, a1 = np.vdot(post[c], prep[a]), np.vdot(post[c], Rb @ prep[a])
            sgn = np.sign(np.real(np.conj(a0) * (-1j) * a1))
            wrong += sgn != ideal_sign[t]
        rates.append(wrong / len(tris))
    sysr[eps] = round(float(np.mean(rates)), 4)
res['systematic_sign_error_rate'] = {str(k): v for k, v in sysr.items()}
ks = sorted(sysr); vs = [sysr[k] for k in ks]
res['eps_at_16pct_threshold'] = round(float(np.interp(0.16, vs, ks)), 3)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12870a_frames_twohiggs_systematic.json'), 'w'), indent=1, default=str)
