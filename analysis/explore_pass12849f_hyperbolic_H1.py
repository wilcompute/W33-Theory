r"""Pass 12849f -- H_1 of the orientation covers H^3/K of the 11-cell and 57-cell from cellular chains (independent of GAP).
G = image of the Coxeter group [p,q,r] in PSL(2,ell) x C2 (radical reduction, projective, times word-length parity); the
cover of the presentation complex of W with fundamental group K = ker(W -> G) has vertices G, edges G x {r_i} (with
e(g r_i, r_i) = -e(g, r_i) from the r_i^2 cells) and 2-cells for (r_i r_j)^{m_ij}.  H_1(K) = Z_1 / B_1.
Betti number over Q (float SVD rank, cross-checked mod large primes) and torsion primes from ranks mod small primes.
Parabolics must inject into G (=> K torsion-free).  Then the G-character on H_1(Q) restricted to the C2-even part etc.
"""
import json, os, sys, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def build(ms, ell, phi):
    n = 4; c = {2: 0, 3: -1, 5: -phi}
    A = 2 * np.eye(n, dtype=np.int64)
    for i, m in enumerate(ms): A[i, i + 1] = A[i + 1, i] = c[m] % ell
    A %= ell
    refl = []
    for i in range(n):
        M = np.eye(n, dtype=np.int64); M[i, :] = (M[i, :] - A[i, :]) % ell; refl.append(M)
    # radical
    # nullspace mod ell by brute force (dimension 4, ell small)
    rad = None
    for v in itertools.product(range(ell), repeat=n):
        if any(v) and not ((A @ np.array(v)) % ell).any(): rad = np.array(v); break
    if rad is None: return None
    piv = next(i for i in range(n) if rad[i]); keep = [i for i in range(n) if i != piv]
    inv = lambda x: pow(int(x), ell - 2, ell)
    def canon(v):
        v = v % ell
        if v[piv]: v = (v - v[piv] * inv(rad[piv]) * rad) % ell
        w = v[keep]
        nz = np.nonzero(w)[0]
        if len(nz) == 0: return None
        return tuple(int(x) for x in (w * inv(w[nz[0]])) % ell)
    pts = sorted({canon(np.array(v)) for v in itertools.product(range(ell), repeat=n)} - {None})
    pidx = {p: i for i, p in enumerate(pts)}
    def lift(p): w = np.zeros(n, dtype=np.int64); w[keep] = p; return w
    gens = [tuple(pidx[canon(M @ lift(p))] for p in pts) + (1,) for M in refl]   # last entry: parity flip
    return gens, len(pts)
def compose(a, b):  # apply a then b  (right action: x -> x a b)
    return tuple(b[x] for x in a[:-1]) + ((a[-1] * b[-1]),)
def closure(gens):
    e = tuple(range(len(gens[0]) - 1)) + (0,)
    gl = [g[:-1] + (1,) for g in gens]   # parity encoded multiplicatively: store as +-1
    gl = [g[:-1] + (-1,) for g in gens]
    e = tuple(range(len(gens[0]) - 1)) + (1,)
    S = {e: 0}; L = [e]; fr = [e]
    while fr:
        nx = []
        for x in fr:
            for g in gl:
                y = compose(x, g)
                if y not in S: S[y] = len(L); L.append(y); nx.append(y)
        fr = nx
    return L, S, gl
def subgroup_order(gl, idx):
    L, S, _ = closure_from([gl[i] for i in idx]); return len(L)
def closure_from(gs):
    e = tuple(range(len(gs[0]) - 1)) + (1,)
    S = {e: 0}; L = [e]; fr = [e]
    while fr:
        nx = []
        for x in fr:
            for g in gs:
                y = compose(x, g)
                if y not in S: S[y] = len(L); L.append(y); nx.append(y)
        fr = nx
    return L, S, gs
def rank_mod(M, p):
    """rank of integer matrix M (rows x cols, small) mod prime p, dense elimination with numpy int64."""
    A = (M % p).astype(np.int64); r = 0; rows, cols = A.shape
    for c in range(cols):
        if r == rows: break
        nzr = np.nonzero(A[r:, c])[0]
        if len(nzr) == 0: continue
        k = r + nzr[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r] = (A[r] * pow(int(A[r, c]), p - 2, p)) % p
        col = A[:, c].copy(); col[r] = 0
        nz = np.nonzero(col)[0]
        if len(nz): A[nz] = (A[nz] - np.outer(col[nz], A[r])) % p
        r += 1
    return r
def homology(ms, ell, phi, primes=(2, 3, 5, 7, 11, 13, 19, 31, 1000003)):
    b = None
    for ph in [x for x in range(ell) if (x * x - x - 1) % ell == 0]:   # both Galois choices of the golden ratio
        b = build(ms, ell, ph)
        if b is not None: phi = ph; break
    gens, npts = b
    L, S, gl = closure(gens)
    N = len(L)
    out = dict(diagram=ms, ell=ell, phi=phi, image_order=N)
    out['parabolic_orders'] = {str(idx): len(closure_from([gl[i] for i in idx])[0]) for idx in ([0, 1, 2], [1, 2, 3], [0, 1, 3], [0, 2, 3])}
    mult = [[S[compose(L[g], gl[i])] for i in range(4)] for g in range(N)]
    # edges: e(g,i) ~ -e(g r_i, i): canonical representative g < g r_i
    eid = {}; E = 0
    for g in range(N):
        for i in range(4):
            h = mult[g][i]
            if (min(g, h), i) not in eid: eid[(min(g, h), i)] = E; E += 1
    def edge(g, i):
        h = mult[g][i]; k = eid[(min(g, h), i)]
        return k, (1 if g < h else -1)
    # boundary of a path word starting at g
    def path(g, word):
        vec = {}; cur = g
        for i in word:
            k, s = edge(cur, i); vec[k] = vec.get(k, 0) + s; cur = mult[cur][i]
        assert cur == g
        return vec
    m = {(0, 1): ms[0], (1, 2): ms[1], (2, 3): ms[2], (0, 2): 2, (0, 3): 2, (1, 3): 2}
    cells = set(); cols = []
    for (i, j), mm in m.items():
        word = [i, j] * mm
        for g in range(N):
            v = path(g, word); key = tuple(sorted((k, s) for k, s in v.items() if s))
            # identify rotations / reversals: use frozenset of +-orientation
            neg = tuple(sorted((k, -s) for k, s in v.items() if s))
            if key in cells or neg in cells or not key: continue
            cells.add(key); cols.append(key)
    D2 = np.zeros((E, len(cols)), dtype=np.int64)
    for c, key in enumerate(cols):
        for k, s in key: D2[k, c] = s
    D1 = np.zeros((N, E), dtype=np.int64)
    for (g, i), k in eid.items():
        h = mult[g][i]; D1[h, k] += 1; D1[g, k] -= 1
    out.update(vertices=N, edges=E, two_cells=len(cols))
    # rank D1 = N - 1 (connected)
    rD1 = np.linalg.matrix_rank(D1.astype(float)); out['rank_D1'] = int(rD1)
    rD2_float = np.linalg.matrix_rank(D2.astype(float)); out['rank_D2_Q'] = int(rD2_float)
    out['b1'] = int(E - rD1 - rD2_float)
    out['H1_dim_mod_p'] = {}
    for p in primes:
        if p > 1000: 
            continue
        r2 = rank_mod(D2, p); r1 = rank_mod(D1, p)
        out['H1_dim_mod_p'][str(p)] = int(E - r1 - r2)
    out['torsion_primes'] = [p for p, d in out['H1_dim_mod_p'].items() if d > out['b1']]
    if out['b1'] > 0 and CHAR:
        out.update(character(L, S, gl, mult, eid, edge, D2, N, E, out['b1']))
    return out
def character(L, S, gl, mult, eid, edge, D2, N, E, b1):
    import scipy.linalg as sl
    Ub = sl.orth(D2.astype(float))                  # orthonormal basis of B_1 (rank columns)
    def left(h, x): return S[compose(L[h], L[x])]
    def edge_action(h):                             # signed permutation of edges under left multiplication by h
        img = np.zeros(E, dtype=np.int64); sg = np.zeros(E)
        for (g, i), k in eid.items():
            k2, s2 = edge(left(h, g), i); img[k] = k2; sg[k] = s2
        return img, sg
    def trace_H1(h):
        img, sg = edge_action(h)
        trC1 = float(sum(sg[k] for k in range(E) if img[k] == k))
        # trace on B_1: tr(Ub^T h Ub);  (h Ub)[img[k]] = sg[k] * Ub[k]
        hU = np.zeros_like(Ub); hU[img] = (sg[:, None] * Ub)
        trB1 = float(np.trace(Ub.T @ hU))
        trB0 = (N if h == S[tuple(range(len(L[0]) - 1)) + (1,)] else 0) - 1
        return trC1 - trB1 - trB0
    # conjugacy classes
    inv = {}
    for x in range(N):
        for y in range(N):
            if left(x, y) == S[tuple(range(len(L[0]) - 1)) + (1,)]: inv[x] = y; break
    seen = set(); classes = []
    for x in range(N):
        if x in seen: continue
        cl = {left(left(g, x), inv[g]) for g in range(N)}; seen |= cl; classes.append(sorted(cl))
    def order(x):
        k, y = 1, x; e = S[tuple(range(len(L[0]) - 1)) + (1,)]
        while y != e: y = left(y, x); k += 1
        return k
    chars = []
    for cl in classes:
        chars.append(dict(size=len(cl), order=order(cl[0]), parity=L[cl[0]][-1], trace=round(trace_H1(cl[0]), 6)))
    norm2 = sum(c['size'] * c['trace'] ** 2 for c in chars) / N
    triv = sum(c['size'] * c['trace'] for c in chars) / N
    # restriction to the rotation group A5 of the vertex stabiliser <r1,r2,r3> (even words)
    sub = closure_from([gl[1], gl[2], gl[3]])[0]
    A5 = [S[x] for x in sub if x[-1] == 1]
    a5cl = {}
    for x in A5:
        o = order(x); t = round(trace_H1(x), 6); a5cl.setdefault((o, t), 0); a5cl[(o, t)] += 1
    # A5 character table: classes 1, (2)15, (3)20, (5A)12, (5B)12; irreps 1,3,3',4,5
    r5 = (1 + 5 ** 0.5) / 2
    table = {'1': {1: 1, 2: 1, 3: 1, '5A': 1, '5B': 1}, '3': {1: 3, 2: -1, 3: 0, '5A': r5, '5B': 1 - r5},
             "3'": {1: 3, 2: -1, 3: 0, '5A': 1 - r5, '5B': r5}, '4': {1: 4, 2: 0, 3: 1, '5A': -1, '5B': -1}, '5': {1: 5, 2: 1, 3: -1, '5A': 0, '5B': 0}}
    # assign order-5 traces to 5A/5B by value pairing (5A, 5B are the two order-5 classes)
    o5 = sorted({t for (o, t) in a5cl if o == 5})
    def cls(o, t):
        if o != 5: return o
        return '5A' if (len(o5) == 1 or t == o5[-1]) else '5B'
    mult = {}
    for name, ch in table.items():
        mult[name] = round(sum(cnt * t * ch[cls(o, t)] for (o, t), cnt in a5cl.items()) / 60, 4)
    return dict(G_classes=chars, character_norm=round(norm2, 6), trivial_multiplicity=round(triv, 6),
                A5_class_traces={str(k): v for k, v in a5cl.items()}, A5_decomposition_guess=mult)
CHAR = True
res = {}
which = sys.argv[1:] or ['11', '57']
if '11' in which: res['11-cell'] = homology([3, 5, 3], 11, 8); print(res['11-cell'], flush=True)
if '57' in which: res['57-cell'] = homology([5, 3, 5], 19, 5, primes=(2, 3, 5)); print(res['57-cell'], flush=True)
path = os.path.join(ROOT, 'data', 'explore_pass12849f_hyperbolic_H1.json')
old = json.load(open(path)) if os.path.exists(path) else {}
old.update(res); json.dump(old, open(path, 'w'), indent=1)
