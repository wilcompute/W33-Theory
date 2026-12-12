r"""Pass 12895c (novel idea N3) -- the neutral-lepton spectrum of the class-B vacuum, from the single LLL coupling.
L_f = (1,3,3b) 3x3 matrices; electric charge of entry (i,j) is q_L(i) - q_R(j) with q = (2/3,-1/3,-1/3) (standard trinification
embedding), so the neutral entries are (1,1), (2,2), (2,3), (3,2), (3,3): five per family (H_u^0, H_d^0-like, nu, N, S).
W = y_L D(L_1, L_2, L_3) with D the mixed determinant (each family once).  Fermion mass matrix between neutral components:
M[(a,p),(b,q)] = y_L D(E_p, E_q, <L_c>) for {a,b,c} = {1,2,3}, zero for a = b.  VEVs (pass 12894b vacuum + electroweak):
heavy  <L_a> = n E33, <L_b> = s E32 (n, s ~ mu_*), light electroweak VEVs v at (1,1), (2,2), (2,3) in the families.
Gaugino (D-term) mixing is not included.  Output: singular values grouped as heavy (~n), electroweak (~v), seesaw (~v^2/n), zero."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NEU = [(0, 0), (1, 1), (1, 2), (2, 1), (2, 2)]
def E(i, j):
    M = np.zeros((3, 3)); M[i, j] = 1; return M
perms = list(itertools.permutations(range(3)))
sgn = {p: round(np.linalg.det(np.eye(3)[list(p)])) for p in perms}
def D(A, B, C):
    tot = 0.0
    for p in perms:
        for q in perms:
            tot += sgn[p] * sgn[q] * A[p[0], q[0]] * B[p[1], q[1]] * C[p[2], q[2]]
    return tot
def spectrum(vev):
    idx = [(f, e) for f in range(3) for e in NEU]
    M = np.zeros((15, 15))
    for x, (a, p) in enumerate(idx):
        for y_, (b, q) in enumerate(idx):
            if a == b: continue
            c = 3 - a - b
            M[x, y_] = D(E(*p), E(*q), vev[c])
    return np.sort(np.linalg.svd(M, compute_uv=False))
rng = np.random.default_rng(12895)
n, s, v = 1.0, 0.7, 1e-4
out = []
for trial in range(6):
    vev = [np.zeros((3, 3)) for _ in range(3)]
    a, b = 0, 1                                                   # heavy VEV families
    vev[a][2, 2] = n; vev[b][2, 1] = s
    for f in range(3):
        for (i, j) in [(0, 0), (1, 1), (1, 2)]: vev[f][i, j] += v * rng.normal()
    sv = spectrum(vev)
    groups = dict(zero=int((sv < 1e-14).sum()), seesaw=int(((sv >= 1e-14) & (sv < 1e-6)).sum()),
                  electroweak=int(((sv >= 1e-6) & (sv < 1e-2)).sum()), heavy=int((sv >= 1e-2).sum()))
    out.append(dict(groups=groups, lightest_nonzero=float(sv[sv > 1e-14].min()) if (sv > 1e-14).any() else None))
res = dict(params=dict(n=n, s=s, v=v), trials=out,
           pattern=sorted({tuple(sorted(o['groups'].items())) for o in out}))
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895c_neutral_lepton_spectrum.json'), 'w'), indent=1, default=str)
# ---- scaling of the light states and identity of the electroweak-scale states ----
def light3(n_, v_, seed=7):
    r = np.random.default_rng(seed)
    vev = [np.zeros((3, 3)) for _ in range(3)]; vev[0][2, 2] = n_; vev[1][2, 1] = 0.7 * n_
    for f in range(3):
        for (i, j) in [(0, 0), (1, 1), (1, 2)]: vev[f][i, j] += v_ * r.normal()
    return spectrum(vev)
base = light3(1.0, 1e-4)
sc_v = light3(1.0, 2e-4); sc_n = light3(2.0, 1e-4)
res['light_scaling_v_exponent'] = float(np.log(sc_v[:3].mean() / base[:3].mean()) / np.log(2))
res['light_scaling_n_exponent'] = float(np.log(sc_n[:3].mean() / base[:3].mean()) / np.log(2))
res['ew_scaling_v_exponent'] = float(np.log(sc_v[3:9].mean() / base[3:9].mean()) / np.log(2))
# eigenvectors of the electroweak-scale block: which neutral components dominate
vev = [np.zeros((3, 3)) for _ in range(3)]; vev[0][2, 2] = 1.0; vev[1][2, 1] = 0.7
r0 = np.random.default_rng(7)
for f in range(3):
    for (i, j) in [(0, 0), (1, 1), (1, 2)]: vev[f][i, j] += 1e-4 * r0.normal()
idx = [(f, e) for f in range(3) for e in NEU]
Mfull = np.zeros((15, 15))
for x, (a, p) in enumerate(idx):
    for y_, (b, q) in enumerate(idx):
        if a != b: Mfull[x, y_] = D(E(*p), E(*q), vev[3 - a - b])
U, S_, Vt = np.linalg.svd(Mfull)
order = np.argsort(S_)
comp_names = {(0, 0): 'H_u0', (1, 1): 'H_d0', (1, 2): 'nu-like(2,3)', (2, 1): 'N/S(3,2)', (2, 2): 'S/N(3,3)'}
def content(vecs):
    w = {}
    for col in vecs.T:
        for k, (f, e) in enumerate(idx):
            w[comp_names[e]] = w.get(comp_names[e], 0) + abs(col[k]) ** 2
    tot = sum(w.values()); return {k: round(v_ / tot, 3) for k, v_ in w.items()}
res['light3_content'] = content(Vt.T[:, order[:3]])
res['ew6_content'] = content(Vt.T[:, order[3:9]])
print(json.dumps({k: res[k] for k in ('light_scaling_v_exponent', 'light_scaling_n_exponent', 'ew_scaling_v_exponent', 'light3_content', 'ew6_content')}, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895c_neutral_lepton_spectrum.json'), 'w'), indent=1, default=str)
# ---- variant: heavy VEVs in all three families ----
def classify(vev):
    idx_ = [(f, e) for f in range(3) for e in NEU]
    M = np.zeros((15, 15))
    for x, (a, p) in enumerate(idx_):
        for y_, (b, q) in enumerate(idx_):
            if a != b: M[x, y_] = D(E(*p), E(*q), vev[3 - a - b])
    U, S_, Vt = np.linalg.svd(M); order = np.argsort(S_)
    light = Vt.T[:, order[:3]]; nu_w = sum(abs(light[k, :]) ** 2 for k, (f, e) in enumerate(idx_) if e == (1, 2)).sum() / 3
    groups = dict(zero=int((S_ < 1e-14).sum()), seesaw=int(((S_ >= 1e-14) & (S_ < 1e-6)).sum()),
                  electroweak=int(((S_ >= 1e-6) & (S_ < 1e-2)).sum()), heavy=int((S_ >= 1e-2).sum()))
    return groups, float(nu_w)
variants = {}
r1 = np.random.default_rng(11)
for name, heavy in (('two families (12894b)', {0: [(2, 2, 1.0)], 1: [(2, 1, 0.7)]}),
                    ('three families', {0: [(2, 2, 1.0)], 1: [(2, 1, 0.7)], 2: [(2, 2, 0.5), (2, 1, 0.4)]}),
                    ('three families, N and S in each', {f: [(2, 2, 0.6 + 0.2 * f), (2, 1, 0.3 + 0.1 * f)] for f in range(3)})):
    vev = [np.zeros((3, 3)) for _ in range(3)]
    for f, lst in heavy.items():
        for (i, j, val) in lst: vev[f][i, j] += val
    for f in range(3):
        for (i, j) in [(0, 0), (1, 1), (1, 2)]: vev[f][i, j] += 1e-4 * r1.normal()
    gr, nu_w = classify(vev)
    variants[name] = dict(groups=gr, active_nu_weight_in_lightest3=round(nu_w, 3))
res['variants'] = variants
print(json.dumps(variants, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895c_neutral_lepton_spectrum.json'), 'w'), indent=1, default=str)
