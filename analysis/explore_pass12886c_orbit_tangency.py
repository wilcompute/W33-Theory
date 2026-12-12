r"""Pass 12886c (step 2) -- is the supersymmetric deformation tangent to the determinant orbit?

The family cubic on H^1(V) = U1 + U2 + U3 (cover, 9 variables) is f0 = sum Y[a,b,t] u_a v_b w_t, GL3^3-equivalent to
eps (12884f), i.e. f0 ~ det[u|v|w], whose GL9-stabiliser is SL3 x SL3 (dim 16).  The singlet VEV Theta in 1_23 deforms it at
first order by f1(Theta) = sum C(Theta)[i,j,s] u_s w_i w_j (12884c 4-point tensor; family mixing changes f1 by tangent terms).
If f1 lies in T_f0 (GL9 . f0) = span{ x_l d_k f0 }, the deformed cubic stays GL9-equivalent to det to first order, so every
mass matrix keeps rank <= 2 (exact protection at this order, for all Higgs directions, independent of Kaehler data).
Test for F-flat Theta (sampled from 12884b/12885b) versus generic Theta in the physical block; mod p."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'explore_pass12884d_first_generation_mass.py')).read()
src = src.split("res = dict(prime=P, witnesses=wit,")[0]
exec(src)
MON = list(itertools.combinations_with_replacement(range(9), 3)); MIX = {m: i for i, m in enumerate(MON)}
def cubic_vec(terms):
    v = np.zeros(len(MON), np.int64)
    for (i, j, k), c in terms: v[MIX[tuple(sorted((i, j, k)))]] = (v[MIX[tuple(sorted((i, j, k)))]] + c) % P
    return v
# variables: u = 0..2 (nu1), v = 3..5 (nu2), w = 6..8 (nu3)
f0 = [((a, 3 + b, 6 + t), int(Y[a, b, t])) for a in range(3) for b in range(3) for t in range(3) if Y[a, b, t] % P]
f0d = {}
for (i, j, k), c in f0:
    key = tuple(sorted((i, j, k))); f0d[key] = (f0d.get(key, 0) + c) % P
def x_dk(l, k):
    out = []
    for mono, c in f0d.items():
        m = mono.count(k)
        if m == 0: continue
        rest = list(mono); rest.remove(k); out.append((tuple(rest + [l]), c * m % P))
    return cubic_vec(out)
Tan = np.array([x_dk(l, k) for l in range(9) for k in range(9)]).T % P
res = dict(prime=P, tangent_dim=int(rank(Tan)), expected_tangent_dim=81 - 16)
def f1_of(Theta):
    C = tcontract(T32, [Theta[:, None], np.eye(3, dtype=np.int64), np.eye(3, dtype=np.int64), np.eye(3, dtype=np.int64)])[0]
    terms = [((6 + i, 6 + j, s), int(C[i, j, s])) for i in range(3) for j in range(3) for s in range(3) if C[i, j, s] % P]
    v = np.zeros(len(MON), np.int64)
    for (i, j, k), c in terms: v[MIX[tuple(sorted((i, j, k)))]] = (v[MIX[tuple(sorted((i, j, k)))]] + c) % P
    return v
def tangent(Theta):
    v = f1_of(Theta)
    return rank(np.concatenate([Tan, v[:, None]], 1)) == rank(Tan), bool(v.any())
out = {}
rng3 = np.random.default_rng(5)
B0 = blocksTheta[0]
gen = [tangent(B0 @ rng3.integers(1, P, B0.shape[1]) % P) for _ in range(6)]
out['generic_block0'] = dict(tangent=[g_[0] for g_ in gen], f1_nonzero=[g_[1] for g_ in gen])
for k_, Bk in enumerate(blocksTheta[1:], 1):
    gk = [tangent(Bk @ rng3.integers(1, P, Bk.shape[1]) % P) for _ in range(3)]
    out[f'generic_block{k_}'] = dict(tangent=[g_[0] for g_ in gk], f1_nonzero=[g_[1] for g_ in gk])
ff = []; perblock = {}
for bl in bres['blocks']:
    r12, r31, r23 = bl['chars']
    if r23 != 0: continue
    Tb = bx['Le'][np.ix_(bx['l1'] == r12, bx['l2'] == r31, bx['l3'] == r23)]
    for cc, a, b in random_fflat(Tb, rng3, tries=25):
        Th = Ecomp @ (bx['E3'][:, bx['l3'] == r23] @ b % P) % P
        t_ = tangent(Th); ff.append(t_)
        pb = perblock.setdefault(str(bl['chars']), dict(n=0, f1_zero=0, tangent_nonzero=0))
        pb['n'] += 1; pb['f1_zero'] += int(not t_[1]); pb['tangent_nonzero'] += int(t_[0] and t_[1])
out['fflat_per_block'] = perblock
out['fflat_physical'] = dict(n=len(ff), tangent=sum(1 for t_ in ff if t_[0]), f1_nonzero=sum(1 for t_ in ff if t_[1]))
img_t = [tangent(img[:, k]) for k in range(img.shape[1])]
out['p_image'] = dict(tangent=sum(1 for t_ in img_t if t_[0]), n=len(img_t))
res['results'] = out
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12886c_orbit_tangency_p{P}.json'), 'w'), indent=1, default=str)
