r"""Pass 12884b -- Z3 quotient of the singlet cubic and the F-flatness of the cyclic D-flat ray.

The singlet divisors Z12, Z23, Z31 of 12884a are g-invariant, so g = diag(1,1,w,w^2) acts by pull-back:
  S -> (q |-> chi_q^{-1} g^* S(q))   (H^2(Sy,-3H) = H^0(Sy,2H)^*),   phi -> g^* phi,   (theta_n) -> (chi_n g^* theta_n).
Each matrix is normalised to M^3 = 1 (the cube-root ambiguity = the flat twists s_i - s_j of L_i - L_j).  Quotient
(8,2,8) tensors: the character blocks (r12, r31, r23) with r12 + r31 + r23 = tau (invariance), 9 blocks.
Superpotential W = lambda(a, c, b), a in 1_12, c in 1_31 (2-dim), b in 1_23.  With M(c) = c0 M0 + c1 M1 (8x8):
F_b = M(c)^T a = 0, F_a = M(c) b = 0, F_c = (a^T M0 b, a^T M1 b) = 0.  At a simple root of det M(c) with corank 1, a^T M' b != 0
(Jacobi), so F_c != 0.  Hence an F-flat point with a, b, c all nonzero (needed for the D-flat cyclic ray) requires det M(c)
to have a repeated root or corank >= 2 somewhere.  Test: det(M0 + t M1) interpolated mod p, squarefree?  (also t = infinity)."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
import explore_pass12884a_singlet_cubic as A
CHI = [1, 1, W, W * W % P]
def pull(f):
    out = {}
    for e, c in f.items():
        s = c
        for l in range(4): s = s * pow(CHI[l], e[l], P) % P
        out[e] = s
    return out
def pull_cochain(c, N):
    out = {}
    for J, f in c.items():
        s = 1
        for l in J: s = s * pow(CHI[l], N, P) % P
        out[J] = {e: v * pow(s, P - 2, P) % P for e, v in pull(f).items()} if f else {}
    return out
def cech_action(C, i, reps, N2):
    D = Cech(C.Z, C.m, N2)
    Bb = D.delta(i - 1) if i > 0 else np.zeros((len(SUBSETS[i]) * D.amb[i], 0), np.int64)
    L = np.array([lift_cochain(C, i, C.amb_vec(i, reps[:, t]), D)[0] for t in range(reps.shape[1])]).T
    Aug = np.concatenate([L, Bb], 1)
    M = np.zeros((reps.shape[1], reps.shape[1]), np.int64)
    for t in range(reps.shape[1]):
        gc = pull_cochain(C.split(i, C.amb_vec(i, reps[:, t])), C.N)
        v = np.concatenate([to_vec(gc[J], C.deg[i]) if gc.get(J) else np.zeros(C.amb[i], np.int64) for J in SUBSETS[i]])
        lv, _ = lift_cochain(C, i, v, D)
        x = solve(Aug, lv); assert x is not None, 'action: not in span'
        M[:, t] = x[:reps.shape[1]]
    return M
def matpow(A_, k):
    R = np.eye(A_.shape[0], dtype=np.int64)
    for _ in range(k): R = R @ A_ % P
    return R
def cube_normalise(M):
    M3 = matpow(M, 3); c = int(M3[0, 0])
    assert np.array_equal(M3, c * np.eye(M.shape[0], dtype=np.int64) % P), 'M^3 not scalar'
    r = next(x for x in range(1, P) if pow(x, 3, P) == c)
    return M * pow(r, P - 2, P) % P
def eig(M):
    cols, labs = [], []
    for lab, lam in enumerate((1, W, W * W % P)):
        Nn = nullspace((M - lam * np.eye(M.shape[0], dtype=np.int64)) % P)
        for t in range(Nn.shape[1]): cols.append(Nn[:, t]); labs.append(lab)
    return np.array(cols).T, np.array(labs)
def det_mod(Mx):
    Mx = Mx.copy() % P; n = Mx.shape[0]; d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if Mx[r, c]), None)
        if piv is None: return 0
        if piv != c: Mx[[c, piv]] = Mx[[piv, c]]; d = -d
        d = d * int(Mx[c, c]) % P
        inv = pow(int(Mx[c, c]), P - 2, P)
        f = Mx[c + 1:, c] * inv % P
        Mx[c + 1:] = (Mx[c + 1:] - np.outer(f, Mx[c])) % P
    return d % P
def interp(xs, ys):
    """Lagrange interpolation mod P -> coefficient list (low to high)"""
    n = len(xs); coef = [0] * n
    for i in range(n):
        num = [1]; den = 1
        for j in range(n):
            if j == i: continue
            num = [(a - xs[j] * b) % P for a, b in zip([0] + num, num + [0])]
            den = den * (xs[i] - xs[j]) % P
        f = ys[i] * pow(den, P - 2, P) % P
        coef = [(c + f * a) % P for c, a in zip(coef, num)]
    while len(coef) > 1 and coef[-1] == 0: coef.pop()
    return coef
def pdiv(a, b):
    a = a[:]; q = [0] * max(1, len(a) - len(b) + 1); inv = pow(b[-1], P - 2, P)
    while len(a) >= len(b) and any(a):
        f = a[-1] * inv % P; s = len(a) - len(b); q[s] = f
        for i in range(len(b)): a[s + i] = (a[s + i] - f * b[i]) % P
        while a and a[-1] == 0: a.pop()
    return q, a
def pgcd(a, b):
    while b and any(b):
        _, r = pdiv(a, b); a, b = b, r
    return a
def deriv(a): return [(i * a[i]) % P for i in range(1, len(a))] or [0]
def fflat_witness(T, rng):
    """explicit a, b, c (all nonzero) with all F-terms of W = sum T[a,c,b] a_i c_k b_j vanishing, or None.
    Strategy: for c in {e0, e1, random}, take a in left kernel of M(c), b in right kernel of M(c) and in (M0^T a, M1^T a)^perp."""
    M0, M1 = T[:, 0, :], T[:, 1, :]
    cands = [(1, 0), (0, 1)] + [(1, int(rng.integers(1, P))) for _ in range(6)]
    for c0, c1 in cands:
        Mc = (c0 * M0 + c1 * M1) % P
        KL = nullspace(Mc.T); KR = nullspace(Mc)
        if KL.shape[1] == 0 or KR.shape[1] == 0: continue
        for t in range(KL.shape[1]):
            a = KL[:, t]
            cons = np.vstack([a @ M0 % P, a @ M1 % P])
            Bs = KR[:, :]
            sol = nullspace(cons @ Bs % P)
            if sol.shape[1]:
                b = Bs @ sol[:, 0] % P
                if b.any():
                    c = np.array([c0, c1])
                    Fa = (c0 * M0 + c1 * M1) @ b % P; Fb = a @ (c0 * M0 + c1 * M1) % P; Fc = np.array([a @ M0 @ b % P, a @ M1 @ b % P])
                    assert not Fa.any() and not Fb.any() and not Fc.any()
                    return dict(c=[int(c0), int(c1)], kernel_dims=[int(KL.shape[1]), int(KR.shape[1])], _a=a, _b=b)
    return None

def analyse():
    t0 = time.time()
    Lam, out, ctx = A.run(log=lambda *a: None)
    res = dict(prime=P, cover=out)
    # ---- actions ----
    b12 = ideal_deg_gen(A.Z12, 4)
    G12 = np.zeros((10, 10), np.int64)
    for u in range(10):
        x = solve(b12, to_vec(pull(vec_poly(b12[:, u], 4)), 4)); assert x is not None; G12[:, u] = x
    # S as 100-vector S[q*10+u]; (gS)(q) = chi_q^{-1} G12 S(q)
    Sfull = np.zeros((100, 100), np.int64)
    for qi, (a, b) in enumerate(A.QUAD):
        cq = pow(CHI[a] * CHI[b] % P, P - 2, P)
        Sfull[qi * 10:(qi + 1) * 10, qi * 10:(qi + 1) * 10] = G12 * cq % P
    Sk = ctx['Sker']; AS = np.zeros((Sk.shape[1], Sk.shape[1]), np.int64)
    for t in range(Sk.shape[1]):
        x = solve(Sk, Sfull @ Sk[:, t] % P); assert x is not None, 'kernel not invariant'; AS[:, t] = x
    Cphi = Cech(A.Z31, -2, 4); Rphi, _, _ = stable_reps(Cphi, 2, 6)
    Gphi = cech_action(Cphi, 2, Rphi, 6)
    pk = ctx['phik']; Aphi = np.zeros((pk.shape[1], pk.shape[1]), np.int64)
    for t in range(pk.shape[1]):
        x = solve(pk, Gphi @ pk[:, t] % P); assert x is not None, 'phi kernel not invariant'; Aphi[:, t] = x
    Cth = Cech(A.Z23, 2, 2); Rth = ctx['Rth']
    Gth = cech_action(Cth, 1, Rth, 4); nt = Rth.shape[1]
    G32 = np.zeros((4 * nt, 4 * nt), np.int64)
    for n in range(4): G32[n * nt:(n + 1) * nt, n * nt:(n + 1) * nt] = Gth * CHI[n] % P
    img, comp = ctx['img'], ctx['comp']
    Ecomp = np.zeros((4 * nt, len(comp)), np.int64)
    for i, c in enumerate(comp): Ecomp[c, i] = 1
    Aug = np.concatenate([Ecomp, img], 1)
    Ath = np.zeros((len(comp), len(comp)), np.int64)
    for i in range(len(comp)):
        x = solve(Aug, G32 @ Ecomp[:, i] % P); assert x is not None; Ath[:, i] = x[:len(comp)]
    # image invariant?
    res['p_image_invariant'] = bool(rank(np.concatenate([img, G32 @ img % P], 1)) == rank(img))
    M1, M2, M3 = cube_normalise(AS), cube_normalise(Aphi), cube_normalise(Ath)
    Lg = tcontract(Lam, [M1, M2, M3])
    nz = np.argwhere(Lam % P)[0]; tau_val = int(Lg[tuple(nz)]) * pow(int(Lam[tuple(nz)]), P - 2, P) % P
    res['invariant_up_to_scalar'] = bool(np.array_equal(Lg, tau_val * Lam % P))
    lab = {1: 0, W: 1, W * W % P: 2}; tau = lab.get(tau_val); res['tau'] = tau
    E1, l1 = eig(M1); E2, l2 = eig(M2); E3, l3 = eig(M3)
    res['character_multiplicities'] = [np.bincount(l, minlength=3).tolist() for l in (l1, l2, l3)]
    Le = tcontract(Lam, [E1, E2, E3])
    blocks = []; rng = np.random.default_rng(12884)
    for r12 in range(3):
        for r31 in range(3):
            r23 = (tau - r12 - r31) % 3
            T = Le[np.ix_(l1 == r12, l2 == r31, l3 == r23)]
            M0, Mi = T[:, 0, :], T[:, 1, :]
            xs = list(range(1, T.shape[0] + 3)); ys = [det_mod((M0 + x * Mi) % P) for x in xs]
            poly = interp(xs, ys)
            deg = len(poly) - 1
            g = pgcd(poly, deriv(poly)) if deg > 0 else poly
            sqfree = (len(g) == 1)
            inf_ok = det_mod(Mi) != 0                              # root at t = infinity iff det M1 = 0
            other = [rank(T[:, 0, :]), rank(T[:, 1, :])]
            # corank >= 2 anywhere would force a repeated root of det; squarefree + deg 8 + det M1 != 0 excludes it
            blocks.append(dict(chars=(r12, r31, r23), shape=list(T.shape), det_degree=deg, squarefree=bool(sqfree),
                               det_M1_nonzero=bool(inf_ok), rank_M0_M1=other, nonzero=int((T % P != 0).sum()),
                               fflat_cyclic_excluded=bool(sqfree and deg == T.shape[0] and inf_ok),
                               generic_rank=int(max(rank((M0 + int(rng.integers(1, P)) * Mi) % P) for _ in range(5))),
                               fflat_witness=fflat_witness(T, rng)))
    res['blocks'] = blocks
    res['blocks_fflat_excluded'] = sum(b['fflat_cyclic_excluded'] for b in blocks)
    res['blocks_with_fflat_witness'] = sum(1 for b in blocks if b['fflat_witness'])
    res['blocks_zero'] = sum(1 for b in blocks if b['nonzero'] == 0)
    res['time'] = round(time.time() - t0, 1)
    return res, dict(Le=Le, E3=E3, l1=l1, l2=l2, l3=l3, tau=tau, comp=ctx['comp'], img=ctx['img'], nt=nt)

if __name__ == '__main__':
    res, _ = analyse()
    for bl in res['blocks']:
        if bl['fflat_witness']: bl['fflat_witness'] = {k: v for k, v in bl['fflat_witness'].items() if not k.startswith('_')}
    print(json.dumps(res, indent=1, default=str))
    json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12884b_singlet_pencil_fflat_p{P}.json'), 'w'), indent=1, default=str)
