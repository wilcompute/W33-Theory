r"""Pass 12854d -- S3 wr S3 (= Aut(Gray) = W(3,3) line stabiliser) as a flavour group.
GAP: character degrees 1^4, 2^2, 3^4, 6^4, 8^2, 12^5, 16^1; all four 3-dimensional irreps are real signed-permutation
matrices, so their images are subgroups of the cube group O_h (order 48).  Residual-symmetry scan in each 3-dim irrep:
G_l = cyclic subgroup with three distinct eigenvalues (charged leptons), G_nu = Klein four subgroup (Majorana neutrinos);
U = U_l^dagger U_nu, all row/column orderings, scored by the NuFIT 6.1 one-dimensional Delta chi^2 of sin^2 th12, th13, th23
(sum of 1-D profiles, NO, without atmospheric tables)."""
import json, os, sys, lzma, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
txt = open(os.path.join(HERE, 'gap', 'pass12854_s3wrs3_irreps3.txt')).read().split('REP')[1:]
reps = []
for block in txt:
    mats = []
    for g in block.split('GEN')[1:]:
        rows = [[float(x) for x in ln.replace('[', '').replace(']', '').replace('"', '').replace(',', ' ').split()] for ln in g.strip().splitlines() if '[' in ln]
        mats.append(np.array(rows))
    reps.append(mats)
def closure(gens):
    key = lambda M: tuple(np.round(M, 6).flatten())
    I = np.eye(3); S = {key(I): I}; fr = [I]
    while fr:
        nx = []
        for X in fr:
            for g in gens:
                Y = g @ X; k = key(Y)
                if k not in S: S[k] = Y; nx.append(Y)
        fr = nx
    return list(S.values())
def section(fn, header):
    out = []; on = False
    for l in lzma.open(fn, 'rt'):
        if l.startswith('#'): on = l.startswith('# ' + header); continue
        if on and l.strip(): out.append([float(x) for x in l.split()])
    return np.array(out)
fn = sys.argv[1]
p12, p13, p23 = section(fn, 'T12 projection'), section(fn, 'T13 projection'), section(fn, 'T23 projection')
def chi(s12, s13, s23):
    f = lambda t, x: float(np.interp(x, t[:, 0], t[:, 1], left=1e4, right=1e4))
    return f(p12, s12) + f(p13, s13) + f(p23, s23)
res = {'character_degrees': '1^4 2^2 3^4 6^4 8^2 12^5 16^1', 'irreps': []}
for k, gens in enumerate(reps):
    G = closure(gens)
    order = len(G)
    def eigvecs(M):
        w, V = np.linalg.eig(M); return w, V
    cyc = [M for M in G if len({np.round(x, 6) for x in np.linalg.eigvals(M)}) == 3]
    inv = [M for M in G if np.allclose(M @ M, np.eye(3)) and not np.allclose(M, np.eye(3))]
    klein = []
    for a, b in itertools.combinations(inv, 2):
        if np.allclose(a @ b, b @ a) and not np.allclose(a @ b, np.eye(3)) and not np.allclose(a, b):
            klein.append((a, b))
    patterns = {}
    for g in cyc:
        w, Ul = np.linalg.eig(g); Ul = Ul / np.linalg.norm(Ul, axis=0)
        for a, b in klein:
            # common eigenbasis of a, b
            H = a + 2 * b; wv, Un = np.linalg.eigh((H + H.T) / 2)
            if len({np.round(x, 6) for x in wv}) < 3: continue
            U = Ul.conj().T @ Un; P = np.round(np.abs(U) ** 2, 6)
            key = tuple(sorted(tuple(sorted(r)) for r in P))
            if key in patterns: continue
            best = None
            for rp in itertools.permutations(range(3)):
                for cp in itertools.permutations(range(3)):
                    Q = P[np.ix_(rp, cp)]; s13 = Q[0, 2]
                    if s13 > 0.99: continue
                    s12 = Q[0, 1] / (1 - s13); s23 = Q[1, 2] / (1 - s13); c = chi(s12, s13, s23)
                    if best is None or c < best[0]: best = (c, round(s12, 4), round(s13, 4), round(s23, 4))
            patterns[key] = dict(abs_U_sq=P.tolist(), best_dchi2=round(best[0], 2), s12=best[1], s13=best[2], s23=best[3])
    res['irreps'].append(dict(image_order=order, cyclic_with_distinct_eigs=len(cyc), klein_pairs=len(klein),
                              patterns=sorted(patterns.values(), key=lambda p: p['best_dchi2'])[:4]))
    print(k, order, len(cyc), len(klein), [(p['best_dchi2'], p['s12'], p['s13'], p['s23']) for p in sorted(patterns.values(), key=lambda p: p['best_dchi2'])[:3]], flush=True)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854d_s3wrs3_flavour.json'), 'w'), indent=1)
