r"""Pass 12855f -- Galois reduction of cubic surfaces seen through Frobenius traces (Chebotarev).
#X(F_p) = 1 + p Tr(Frob | Pic) + p^2 and Tr(Frob | Pic) = 1 + a_p with a_p the trace on the E6 root lattice.  So the
distribution of a_p over primes equals the trace distribution of the Galois group in the 6-dim reflection representation.
Group predictions (exact, from W(E6) integer matrices): W(E6) (51840), stabiliser of a root = setwise sixer (W(A5), 720),
stabiliser of an A2 subsystem = trihedral pair (432), stabiliser of A2^3 = trinification / Steiner triad (1296).
Surfaces over Z: generic random cubic; Cayley-Salmon L1L2L3 + M1M2M3 (rational trihedral pair); determinantal det(3x3 linear
forms) (rational sixer).  Point counts for primes 11 <= p <= P_MAX (affine chart x3 = 1 by vectorised evaluation + plane
x3 = 0); bad/singular primes dropped when |a_p| > 6 or non-integer.  Compare empirical a_p histograms with the groups by
log-likelihood."""
import json, os, io, contextlib, itertools, sys
import numpy as np
from collections import Counter
from math import log
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12848e_A5_27lines.py')).read().split("res['A5_classes'] = out")[0])
# group trace distributions
def dist(mats):
    c = Counter(int(round(np.trace(M))) for M in mats); n = sum(c.values()); return {k: v / n for k, v in sorted(c.items())}
r0 = np.array(roots[-1])
G_E6 = [M for M, _ in W]
G_sixer = [M for M in G_E6 if tuple(M @ r0) == tuple(r0)]
a2 = None
for b_ in roots:
    if int(r0 @ A @ np.array(b_)) == -1: a2 = [r0, np.array(b_), r0 + np.array(b_)]; break
A2set = {tuple(x) for v in a2 for x in (v, -v)}
G_tri = [M for M in G_E6 if {tuple(M @ np.array(x)) for x in A2set} == A2set]
groups = {'W(E6)': dist(G_E6), 'sixer W(A5)': dist(G_sixer), 'trihedral pair': dist(G_tri)}
res = {'group_orders': {'W(E6)': len(G_E6), 'sixer W(A5)': len(G_sixer), 'trihedral pair': len(G_tri)}, 'group_trace_distributions': groups}
# surfaces
rng = np.random.default_rng(11)
def lin(): return rng.integers(-5, 6, size=4)
def poly_from_linear_products(terms):
    # terms: list of (coeff, [lin, lin, lin]) -> dict exponent -> coeff (integers)
    out = Counter()
    for c, Ls in terms:
        for idx in itertools.product(range(4), repeat=3):
            co = c * Ls[0][idx[0]] * Ls[1][idx[1]] * Ls[2][idx[2]]
            if co:
                e = [0, 0, 0, 0]
                for i in idx: e[i] += 1
                out[tuple(e)] += int(co)
    return {k: v for k, v in out.items() if v}
def generic():
    out = {}
    for e in itertools.product(range(4), repeat=4):
        if sum(e) == 3: out[e] = int(rng.integers(-5, 6))
    return out
def cayley_salmon():
    return poly_from_linear_products([(1, [lin(), lin(), lin()]), (1, [lin(), lin(), lin()])])
def determinantal():
    Lm = [[lin() for _ in range(3)] for _ in range(3)]
    terms = []
    for perm in itertools.permutations(range(3)):
        sgn = np.linalg.det(np.eye(3)[list(perm)])
        terms.append((int(round(sgn)), [Lm[0][perm[0]], Lm[1][perm[1]], Lm[2][perm[2]]]))
    return poly_from_linear_products(terms)
def count(poly, p):
    xs = np.arange(p, dtype=np.int64)
    X0, X1, X2 = np.meshgrid(xs, xs, xs, indexing='ij')
    val = np.zeros_like(X0)
    for e, c in poly.items():
        term = (c % p) * np.ones_like(X0)
        for var, k in zip((X0, X1, X2), e[:3]):
            for _ in range(k): term = (term * var) % p
        val = (val + term) % p
    aff = int(np.sum(val == 0))
    # plane x3 = 0: projective plane curve F(x0,x1,x2,0)
    Y0, Y1 = np.meshgrid(xs, xs, indexing='ij')
    def ev(a, b, cc):
        v = np.zeros_like(a)
        for e, co in poly.items():
            if e[3]: continue
            t = (co % p) * np.ones_like(a)
            for var, k in zip((a, b, cc), e[:3]):
                for _ in range(k): t = (t * var) % p
            v = (v + t) % p
        return v
    pc = int(np.sum(ev(Y0, Y1, np.ones_like(Y0)) == 0))            # x2 = 1
    pc += int(np.sum(ev(xs[:, None] * 0 + xs[:, None], np.ones((p, 1), dtype=np.int64), np.zeros((p, 1), dtype=np.int64)) == 0))  # x2=0, x1=1
    pc += int(ev(np.array([1]), np.array([0]), np.array([0]))[0] == 0)   # (1:0:0)
    return aff + pc
primes = [p for p in range(11, int(os.environ.get('PMAX', '160'))) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
surfaces = {'generic': generic(), 'cayley_salmon': cayley_salmon(), 'determinantal': determinantal()}
res['primes'] = primes
for name, poly in surfaces.items():
    aps = []
    for p in primes:
        n = count(poly, p)
        a = (n - 1 - p * p) / p - 1
        if abs(a - round(a)) < 1e-9 and abs(a) <= 6: aps.append(int(round(a)))
    h = Counter(aps)
    ll = {g: sum(cnt * log(groups[g].get(k, 1e-9)) for k, cnt in h.items()) for g in groups}
    best = max(ll, key=ll.get)
    res[name] = dict(n_good_primes=len(aps), a_p_histogram=dict(sorted(h.items())), loglik=ll, best_group=best,
                     mean=float(np.mean(aps)), second_moment=float(np.mean(np.array(aps) ** 2)))
    print(name, res[name]['a_p_histogram'], best, {k: round(v, 1) for k, v in ll.items()}, flush=True)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855f_galois_frobenius.json'), 'w'), indent=1)
