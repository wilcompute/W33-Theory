r"""Pass 12882d -- decide the last cohomology: is the multiplication map H^0(S, a-H) (x) H^0(S, H) -> H^0(S, a) surjective on the
Fermat cubic surface for the undetermined line bundle of the near-winning balanced triples (pass 12882c)?  By the Koszul analysis
the third line bundle has cover cohomology (0,3,0,0) iff this map (12 -> 9) is onto.
Method: write a = k H - E and a - H = (k-1) H - E with E a reduced union of lines (searched), represent sections as degree-k
polynomials vanishing on E (sampled points on the lines), modulo the cubic F (evaluate on sampled points of S), check the
dimensions against the del Pezzo algorithm, and compute the rank of all products s * x_i on S."""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py')).read().split('rows = []')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
res = {}
rng = np.random.default_rng(128824)
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882c_balanced_cohomology_bianchi.json')))
# undetermined line bundles in the near-winning triples
targets = []
for n in d['near']:
    for L in n['L']:
        Lf = np.array(L, float)
        lo, hi = X_cohom(Lf)[2:]
        if list(map(int, lo)) != list(map(int, hi)): targets.append(Lf)
res['undetermined_count'] = len(targets)
lines_geo = fermat_lines()
def decompose(a7, S):
    lc = S['line_cls']
    for k in range(1, 5):
        rest = k * Hcls - a7          # = E, must be a sum of distinct lines
        # greedy exact search over subsets up to size 9 using orbits for speed: try all subsets of size m via meet-in-middle is
        # too big; instead solve: find 0/1 vector over 27 lines with sum = rest (7-dim) by small ILP-like DFS
        target = rest
        m_needed = int(target @ Q @ Hcls)      # degree of E = number of lines
        if m_needed < 0 or m_needed > 9: continue
        found = None
        def dfs(start, cur, chosen):
            nonlocal found
            if found is not None: return
            if len(chosen) == m_needed:
                if np.array_equal(cur, target): found = list(chosen)
                return
            for t in range(start, 27):
                dfs(t + 1, cur + lc[t], chosen + [t])
                if found is not None: return
        dfs(0, np.zeros(7, int), [])
        if found is not None: return k, found
    return None
def surface_points(n):
    pts = []
    while len(pts) < n:
        x0, x1, x2 = rng.normal(size=3) + 1j * rng.normal(size=3)
        c = x0 ** 3 + x1 ** 3 + x2 ** 3
        for r in np.roots([1, 0, 0, c]): pts.append(np.array([x0, x1, x2, r]))
    return np.array(pts[:n])
def monos(k): return [m for m in itertools.combinations_with_replacement(range(4), k)]
def evalm(P, ms): return np.array([[np.prod([p[i] for i in m]) for m in ms] for p in P])
def sections(k, E, Spts):
    ms = monos(k)
    # vanishing on the lines of E: sample 2k+2 points on each line
    cons = []
    for t in E:
        A = lines_geo[t]
        for s in np.linspace(0.1, 2.3, 2 * k + 3):
            p = A[0] + (s + 0.37j * s) * A[1]
            cons.append(p)
    C = evalm(np.array(cons), ms) if cons else np.zeros((0, len(ms)))
    if len(C):
        _, sv, vh = np.linalg.svd(C); ns = vh[(sv > 1e-9 * sv[0]).sum():].conj().T
    else:
        ns = np.eye(len(ms))
    V = evalm(Spts, ms) @ ns          # values on S of a basis of polys vanishing on E
    # quotient by F automatically: rank on S points
    u, sv, vh = np.linalg.svd(V, full_matrices=False)
    r = int((sv > 1e-8 * sv[0]).sum())
    return V @ vh[:r].conj().T, r       # independent section values on S
Spts = surface_points(400)
out = []
for Lf in targets[:4]:
    a7 = lift7(Lf[:3], X)
    if np.array_equal(lift7(Lf[3:], Y), -Hcls): side, cls7, S = 'x', a7, X
    else: side, cls7, S = 'y', lift7(Lf[3:], Y), Y
    dec = decompose(cls7, S); dec1 = decompose(cls7 - Hcls, S)
    ent = dict(L=list(map(int, Lf)), side=side, h0_a=int(surf_h(cls7, S)[0]), h0_a_minus_H=int(surf_h(cls7 - Hcls, S)[0]), decomposition_a=dec)
    if dec is not None and side == 'x':
        k, E = dec
        Va, ra = sections(k, E, Spts); Vb, rb = sections(k - 1, E, Spts)
        prods = np.hstack([Vb * Spts[:, i:i + 1] for i in range(4)])
        rp = int((np.linalg.svd(prods, compute_uv=False) > 1e-8 * np.linalg.norm(prods, 2)).sum())
        ent.update(h0_a_numeric=ra, h0_a_minus_H_numeric=rb, product_rank=rp, multiplication_surjective=bool(rp == ra))
    out.append(ent)
res['tests'] = out
res['all_surjective'] = all(e.get('multiplication_surjective') for e in out if 'product_rank' in e) and any('product_rank' in e for e in out)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12882d_multiplication_map.json'), 'w'), indent=1, default=str)
