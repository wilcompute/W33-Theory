r"""Pass 12864b -- the W(3,3) reconstruction is an error-correcting code.  The 3240 triangle equations x_ab + x_bc + x_ac = y_abc
over F_2 for the 540 edge signs have rank 501: the measured sign vector y lies in a binary [3240, 501] code (image of the edge
map).  Flipping one edge flips the t triangles through it (t = triangles per edge), so d <= t.  Lower-weight codewords?  Check
edge pairs.  Then simulate a noisy experiment: every triangle measured with sign-error probability p, decode by iterative
bit flipping (Gallager) on the edge variables, success = the recovered form equals the truth up to gauge (all equations
satisfied with the true y).  Photon cost: per-triangle error p from the single-photon KD interferometer (bias 0.866 / 0.693,
postselection 2/9 / 5/9) with N prepared photons per triangle."""
import json, os, io, contextlib, itertools
import numpy as np
from math import erfc, sqrt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
Vr = [rays[r] / np.linalg.norm(rays[r]) for r in range(40)]
Gm = np.array([[np.vdot(Vr[a], Vr[b]) for b in range(40)] for a in range(40)])
orth = np.abs(Gm) < 1e-9
res = {}
edges = [(a, b) for a in range(40) for b in range(a + 1, 40) if not orth[a, b]]
eid = {e: i for i, e in enumerate(edges)}
tris = [(a, b, c) for a, b, c in itertools.combinations(range(40), 3) if not (orth[a, b] or orth[b, c] or orth[a, c])]
inc = [[eid[(a, b)], eid[(b, c)], eid[(a, c)]] for a, b, c in tris]
edge_tris = [[] for _ in edges]
for t, es in enumerate(inc):
    for e in es: edge_tris[e].append(t)
tpe = sorted({len(x) for x in edge_tris}); res['triangles_per_edge'] = tpe
pair_w = min(len(set(edge_tris[e]) ^ set(edge_tris[f])) for e in range(len(edges)) for f in range(e + 1, min(len(edges), e + 60)))
res['min_weight_two_edge_flips_sampled'] = pair_w
# vertex gauge flips (all edges at a vertex) are invisible: weight 0 -> consistent with rank deficit 39
vert_w = []
for v in range(40):
    s = set()
    for e, (a, b) in enumerate(edges):
        if v in (a, b): s ^= set(edge_tris[e])
    vert_w.append(len(s))
res['vertex_gauge_flip_weights'] = sorted(set(vert_w))
# true y from phases
Dv = [Gm[a, b] * Gm[b, c] * Gm[c, a] for a, b, c in tris]
ytrue = np.array([(0 if np.sign(D.imag) * (-1 if abs(abs(np.degrees(np.angle(D))) - 90) < 1 else 1) == 1 else 1) ^ 1 for D in Dv], dtype=np.uint8)
rng = np.random.default_rng(128642)
tri_of = {}
for t, (a, b, c) in enumerate(tris): tri_of[(a, b, c)] = t
def tidx(a, b, c): return tri_of[tuple(sorted((a, b, c)))]
def eidx(a, b): return eid[(min(a, b), max(a, b))]
def init(y):
    # gauge-fixing build-up: vertices in order; for v, its edges to processed neighbours S by majority over triangles
    x = np.zeros(len(edges), dtype=np.uint8); done = []
    for v in range(40):
        S = [u for u in done if not orth[u, v]]
        if S:
            known = {S[0]: 0}
            x[eidx(v, S[0])] = 0
            changed = True
            while changed:
                changed = False
                for s_ in S:
                    if s_ in known: continue
                    votes = [known[u] ^ x[eidx(u, s_)] ^ y[tidx(v, u, s_)] for u in known if not orth[u, s_]]
                    if votes:
                        known[s_] = int(round(np.mean(votes) + 1e-9)) if len(votes) % 2 else int(np.mean(votes) > 0.5)
                        x[eidx(v, s_)] = known[s_]; changed = True
            # one refinement sweep with all votes
            for s_ in S[1:]:
                votes = [x[eidx(v, u)] ^ x[eidx(u, s_)] ^ y[tidx(v, u, s_)] for u in S if u != s_ and not orth[u, s_]]
                if votes: x[eidx(v, s_)] = int(np.mean(votes) > 0.5)
        done.append(v)
    return x
def decode(y, iters=60):
    x = init(y)
    A = np.array(inc)
    for _ in range(iters):
        unsat = (x[A[:, 0]] ^ x[A[:, 1]] ^ x[A[:, 2]] ^ y).astype(bool)
        if not unsat.any(): break
        score = np.zeros(len(edges))
        for k in range(3): np.add.at(score, A[unsat, k], 1)
        tot = np.array([len(t) for t in edge_tris])
        flip = score > tot / 2
        if not flip.any(): break
        x ^= flip.astype(np.uint8)
    return x
A = np.array(inc)
def success(x): return not ((x[A[:, 0]] ^ x[A[:, 1]] ^ x[A[:, 2]] ^ ytrue).astype(bool)).any()
sim = []
res['noise_free_success'] = success(decode(ytrue))
for p in (0.01, 0.03, 0.05, 0.08, 0.12, 0.16, 0.2):
    ok = 0
    for _ in range(40):
        y = ytrue ^ (rng.random(len(ytrue)) < p).astype(np.uint8)
        ok += success(decode(y))
    sim.append(dict(p=p, success_rate=ok / 40))
res['bit_flip_decoding'] = sim
# photon cost: per-triangle error p(N) for the KD interferometer
def p_err(N, bias, post):
    """exact: N prepared photons, outcomes (c,+) with prob post(1+bias)/2, (c,-) with post(1-bias)/2, else lost;
    error = P(n+ < n-) + P(tie)/2.  (Supersedes a Gaussian approximation that ignored ties and small counts.)"""
    from math import comb
    pp, pm = post * (1 + bias) / 2, post * (1 - bias) / 2; pl = 1 - pp - pm
    err = 0.0
    for npl in range(N + 1):
        for nm in range(N + 1 - npl):
            n0 = N - npl - nm
            pr = comb(N, npl) * comb(N - npl, nm) * pp ** npl * pm ** nm * pl ** n0
            if npl < nm: err += pr
            elif npl == nm: err += pr / 2
    return err
frac90 = 360 / 3240
cost = []
for N in (5, 10, 20, 40):
    pe = (1 - frac90) * p_err(N, 0.866, 2 / 9) + frac90 * p_err(N, 0.693, 5 / 9)
    cost.append(dict(photons_per_triangle=N, per_triangle_error=float(f'{pe:.3e}'), total_photons_all_3240=3240 * N))
res['photon_cost'] = cost
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12864b_error_corrected_reconstruction.json'), 'w'), indent=1)
