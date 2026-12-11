r"""Pass 12869a.
(2) Up-quark edge: under triality-doublet corrections (u = (1,1,1)/sqrt3, first order in the S3 doublet, generic second
    order, eps = 0.2) c_u = 0.569 sits at the 5% edge.  Scan a Clebsch k on the first-order term (Y = u u^T + k eps A + eps^2 B)
    and find the k that puts c_u at the median; same for down (no Clebsch needed?) and leptons (k = 3 GJ).
(3) Explicit isomorphism between the parallel D4 order-48 group (D4/2D4 image of the passive 96, commit 202bc04e0) and a
    subgroup of the mod-2 image of the tritangent-plane stabiliser W(F4) (pass 12868a): two-generator presentation matching
    and a verified homomorphism by breadth-first extension."""
import json, os, io, contextlib, itertools, sys
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
rng = np.random.default_rng(128691)
res = {}
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
def cval(Y):
    s = np.linalg.svd(Y, compute_uv=False); return s[2] * s[0] / s[1] ** 2
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
u = np.ones(3) / np.sqrt(3)
def med(k, eps=0.2, n=8000):
    cs = []
    for _ in range(n):
        a = cg(4) / np.sqrt(2); A = a[0] * D1 + a[1] * D2 + a[2] * O1 + a[3] * O2
        cs.append(cval(np.outer(u, u) + k * eps * A + eps ** 2 * cg(3, 3) / np.sqrt(2)))
    return float(10 ** np.median(np.log10(cs)))
scan = {k: round(med(k), 3) for k in (0.5, 1, 1.5, 2, 2.5, 3, 4)}
res['median_c_vs_clebsch_k'] = scan
obs = {'up': 0.569, 'down': 2.771, 'lepton': 0.0806}
ks = np.array(list(scan)); ms = np.log10(list(scan.values()))
res['k_putting_sector_at_median'] = {s: round(float(np.interp(-np.log10(v), -ms, ks)), 2) if ms.min() <= np.log10(v) <= ms.max() else None for s, v in obs.items()}
# (3) isomorphism
_keep = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
res = _keep
Ainv_ = np.linalg.inv(A.astype(float))
meet = lambda i, j: i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6
pl = next(t for t in itertools.combinations(range(27), 3) if meet(t[0], t[1]) and meet(t[0], t[2]) and meet(t[1], t[2]))
D4 = [np.array(r) for r in roots if all(int(np.array(wts[i]) @ np.array(r)) == 0 for i in pl)]
ipr = lambda a, b: int(a @ A @ b)
simple = None
for c in D4:
    nb = [a for a in D4 if ipr(a, c) == -1]
    for x, y, z in itertools.combinations(nb, 3):
        if ipr(x, y) == 0 and ipr(x, z) == 0 and ipr(y, z) == 0: simple = [c, x, y, z]; break
    if simple: break
Bm = np.array(simple).T.astype(float)
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
stab = [M for M, N in W if frozenset(img(N, i) for i in pl) == frozenset(pl)]
ours = {}
for M in stab:
    Yi = np.rint(np.linalg.lstsq(Bm, (M @ Bm).astype(float), rcond=None)[0]).astype(int) % 2
    ours[tuple(Yi.flatten())] = Yi
ours = list(ours.values())
sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    from toe_20261211_exceptional_geometry_qec import S as S_, B as B_
theirs = list({tuple((np.rint(np.linalg.solve(B_, a @ B_ / 2)).astype(int) % 2).flatten()): np.rint(np.linalg.solve(B_, a @ B_ / 2)).astype(int) % 2 for a in S_}.values())
I4 = np.eye(4, dtype=int)
key = lambda X: tuple(X.flatten())
def order(X):
    k, Y = 1, X % 2
    while not np.array_equal(Y, I4): Y = (Y @ X) % 2; k += 1
    return k
def gen(gs, cap=10 ** 6):
    S = {key(I4): I4}; fr = [I4]
    while fr:
        nx_ = []
        for X in fr:
            for g in gs:
                Y = (g @ X) % 2
                if key(Y) not in S:
                    S[key(Y)] = Y; nx_.append(Y)
                    if len(S) > cap: return None
        fr = nx_
    return S
Tset = {key(x) for x in theirs}
# a generating pair of theirs
pair = None
for a in theirs:
    for b in theirs:
        if order(a) == 4 and order(b) == 3:
            G = gen([a, b], 48)
            if G is not None and len(G) == 48: pair = (a, b); break
    if pair: break
a, b = pair
words = {'ab': lambda x, y: (x @ y) % 2, 'ab2': lambda x, y: (x @ y @ y) % 2, 'a2b': lambda x, y: (x @ x @ y) % 2,
         'comm': lambda x, y: (x @ y @ np.linalg.matrix_power(x, 3) @ np.linalg.matrix_power(y, 2)) % 2}
sig = {k: order(f(a, b)) for k, f in words.items()}
res['their_generators_orders'] = dict(a=order(a), b=order(b), **sig)
def try_iso(a, b, a2, b2):
    """extend generator map to a homomorphism by BFS over words; return True if well defined and bijective onto a 48-group."""
    phi = {key(I4): I4}; fr = [(I4, I4)]
    while fr:
        nx_ = []
        for X, Xp in fr:
            for g, gp in ((a, a2), (b, b2)):
                Y, Yp = (g @ X) % 2, (gp @ Xp) % 2
                k = key(Y)
                if k in phi:
                    if not np.array_equal(phi[k], Yp): return False
                else:
                    phi[k] = Yp; nx_.append((Y, Yp))
        fr = nx_
    return len(phi) == 48 and len({key(v) for v in phi.values()}) == 48
found = None
c4 = [x for x in ours if order(x) == 4]; c3 = [x for x in ours if order(x) == 3]
for a2 in c4:
    for b2 in c3:
        if all(order(f(a2, b2)) == sig[k] for k, f in words.items()):
            if try_iso(a, b, a2, b2): found = (a2, b2); break
    if found: break
res['explicit_isomorphism_found'] = found is not None
if found:
    H = gen(list(found), 48)
    res['image_subgroup_order'] = len(H)
    # how does the image sit: does it contain the mod-2 image of the kernel W(D4) part acting trivially on the 3 lines?
    stabMN = [(M, N) for M, N in W if frozenset(img(N, i) for i in pl) == frozenset(pl)]
    lineperm = {}
    for M, N in stabMN:
        Yi = np.rint(np.linalg.lstsq(Bm, (M @ Bm).astype(float), rcond=None)[0]).astype(int) % 2
        lineperm.setdefault(key(Yi), set()).add(tuple(pl.index(img(N, i)) for i in pl))
    res['line_action_well_defined_on_mod2_image'] = all(len(v) == 1 for v in lineperm.values())
    Himg = {k: next(iter(lineperm[k])) for k in H}
    res['embedded_48_image_on_3_lines'] = len(set(Himg.values()))
    # split?  an order-2 element mapping to a transposition and an order-3 element mapping to a 3-cycle with S3 relation
    Hm = {k: v for k, v in H.items()}
    ident = (0, 1, 2)
    sec = False
    for ka, xa in Hm.items():
        if order(xa) != 2 or Himg[ka] == ident: continue
        for kb, xb in Hm.items():
            if order(xb) != 3 or Himg[kb] == ident: continue
            if np.array_equal((xa @ xb @ xa) % 2, (xb @ xb) % 2): sec = True; break
        if sec: break
    res['embedded_48_triality_splits'] = sec
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12869a_up_clebsch_iso48.json'), 'w'), indent=1)
