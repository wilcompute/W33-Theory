r"""Pass 12849g -- H_1(Q) of the 11-cell and 57-cell manifold covers as G-modules via harmonic 1-cochains.
Harmonic space = ker of the Hodge Laplacian D1^T D1 + D2 D2^T on the edge space (sparse, shift-invert eigsh); b1 = its dimension;
G acts by signed edge permutations, characters = traces on the harmonic basis.  Conjugacy classes by conjugating with generators.
Restriction to the icosahedral A5 at a vertex (rotations in <r1,r2,r3>) decomposed with the A5 character table.
"""
import json, os, sys
import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12849f_hyperbolic_H1.py')).read().split('def rank_mod')[0]
exec(src)
def run(ms, ell):
    for ph in [x for x in range(ell) if (x * x - x - 1) % ell == 0]:
        b = build(ms, ell, ph)
        if b is not None: break
    gens, npts = b
    L, S, gl = closure(gens); N = len(L); e = S[tuple(range(len(L[0]) - 1)) + (1,)]
    mult = np.array([[S[compose(L[g], gl[i])] for i in range(4)] for g in range(N)])
    lmult = np.array([[S[compose(gl[i], L[g])] for i in range(4)] for g in range(N)])
    eid = {}; E = 0
    for g in range(N):
        for i in range(4):
            h = mult[g][i]
            if (min(g, h), i) not in eid: eid[(min(g, h), i)] = E; E += 1
    def edge(g, i):
        h = mult[g][i]; return eid[(min(g, h), i)], (1 if g < h else -1)
    m = {(0, 1): ms[0], (1, 2): ms[1], (2, 3): ms[2], (0, 2): 2, (0, 3): 2, (1, 3): 2}
    cells = set(); rows = []; cols = []; vals = []; nc = 0
    for (i, j), mm in m.items():
        for g in range(N):
            v = {}; cur = g
            for k in [i, j] * mm:
                kk, s = edge(cur, k); v[kk] = v.get(kk, 0) + s; cur = mult[cur][k]
            key = tuple(sorted((k, s) for k, s in v.items() if s)); neg = tuple(sorted((k, -s) for k, s in key))
            if not key or key in cells or neg in cells: continue
            cells.add(key)
            for k, s in key: rows.append(k); cols.append(nc); vals.append(s)
            nc += 1
    D2 = sps.csr_matrix((vals, (rows, cols)), shape=(E, nc), dtype=float)
    r1 = []; c1 = []; v1 = []
    for (g, i), k in eid.items():
        h = mult[g][i]; r1 += [h, g]; c1 += [k, k]; v1 += [1, -1]
    D1 = sps.csr_matrix((v1, (r1, c1)), shape=(N, E), dtype=float)
    Lap = (D1.T @ D1 + D2 @ D2.T).tocsc()
    k = int(os.environ.get("NEIG", "150"))
    w, V = spla.eigsh(Lap, k=k, sigma=-0.05, which='LM')
    order = np.argsort(w); w = w[order]; V = V[:, order]
    b1 = int((w < 1e-7).sum()); H = V[:, :b1]
    out = dict(diagram=ms, ell=ell, image_order=N, edges=E, two_cells=nc, b1=b1, smallest_nonzero_eigenvalue=float(w[b1]) if b1 < k else None)
    # left action on edges
    def compose_idx(a, b): return S[compose(L[a], L[b])]
    def left_word(h_word, g):
        for i in reversed(h_word): g = lmult[g][i]
        return g
    def trace_on_H(x_word):
        img = np.zeros(E, dtype=np.int64); sg = np.zeros(E)
        for (g, i), kk in eid.items():
            k2, s2 = edge(left_word(x_word, g), i); img[kk] = k2; sg[kk] = s2
        hH = np.zeros_like(H); hH[img] = sg[:, None] * H
        return float(np.trace(H.T @ hH))
    # words for elements: BFS tree from identity
    word = {e: []}; fr = [e]
    while fr:
        nx = []
        for x in fr:
            for i in range(4):
                y = mult[x][i]
                if y not in word: word[y] = word[x] + [i]; nx.append(y)
        fr = nx
    # conjugacy classes via generator conjugation  r_i x r_i
    seen = np.zeros(N, dtype=bool); classes = []
    for x in range(N):
        if seen[x]: continue
        cl = {x}; fr = [x]
        while fr:
            nx = []
            for y in fr:
                for i in range(4):
                    z = mult[lmult[y][i]][i]
                    if z not in cl: cl.add(z); nx.append(z)
            fr = nx
        for y in cl: seen[y] = True
        classes.append(sorted(cl))
    def order(x):
        kk, y = 1, x
        while y != e: y = compose_idx(y, x); kk += 1
        return kk
    chars = []
    for cl in classes:
        x = cl[0]; chars.append(dict(size=len(cl), order=order(x), parity=L[x][-1], trace=round(trace_on_H(word[x]), 5)))
    out['G_classes'] = chars
    out['character_norm'] = round(sum(c['size'] * c['trace'] ** 2 for c in chars) / N, 5)
    out['trivial_multiplicity'] = round(sum(c['size'] * c['trace'] for c in chars) / N, 5)
    out['central_involution_trace'] = [c['trace'] for c in chars if c['size'] == 1 and c['order'] == 2]
    # A5 restriction (rotations of the vertex stabiliser)
    sub = closure_from([gl[1], gl[2], gl[3]])[0]
    A5 = [S[x] for x in sub if x[-1] == 1]
    cnt = {}
    for x in A5:
        key = (order(x), round(trace_on_H(word[x]), 4)); cnt[key] = cnt.get(key, 0) + 1
    r5 = (1 + 5 ** 0.5) / 2
    t5 = sorted({t for (o, t) in cnt if o == 5})
    tab = {'1': [1, 1, 1, 1, 1], '3': [3, -1, 0, r5, 1 - r5], "3'": [3, -1, 0, 1 - r5, r5], '4': [4, 0, 1, -1, -1], '5': [5, 1, -1, 0, 0]}
    def best_dec():
        # try both assignments of the order-5 traces to 5A/5B; choose the integral one
        for flip in (False, True):
            dec = {}
            for name, ch in tab.items():
                s = 0
                for (o, t), c in cnt.items():
                    col = {1: 0, 2: 1, 3: 2}.get(o)
                    if o == 5:
                        isA = (t == t5[-1]) ^ flip if len(t5) == 2 else None
                        val = (ch[3] + ch[4]) / 2 if isA is None else (ch[3] if isA else ch[4])
                    else: val = ch[col]
                    s += c * t * val
                dec[name] = round(s / 60, 4)
            if all(abs(v - round(v)) < 1e-6 for v in dec.values()): return dec
        return dec
    out['A5_class_traces'] = {str(k): v for k, v in cnt.items()}
    out['A5_decomposition'] = best_dec()
    return out
res = {}
for name, ms, ell in [('11-cell', [3, 5, 3], 11), ('57-cell', [5, 3, 5], 19)]:
    if sys.argv[1:] and name[:2] not in sys.argv[1:]: continue
    res[name] = run(ms, ell)
    print(name, {k: v for k, v in res[name].items() if k != 'G_classes'}, flush=True)
path = os.path.join(ROOT, 'data', 'explore_pass12849g_harmonic_H1.json')
old = json.load(open(path)) if os.path.exists(path) else {}
old.update(res); json.dump(old, open(path, 'w'), indent=1)
