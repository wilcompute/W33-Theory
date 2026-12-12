r"""Pass 12886d (step 3, extension of 12885c) -- do 27bar pairs appear away from conifold points once the cubic surfaces are deformed?

12884e: on the Z3-invariant bilinear family with Fermat Sx, Sy, h^1(X,L1) jumps only on loci where X has Z3-fixed ODPs.
Here Sx is deformed by invariant cubics, F_t = sum x_i^3 + t1 x0 x2 x3 + t2 x0^2 x1 (both g-invariant; t2 moves the fixed
points on x2 = x3 = 0), Sy stays Fermat.  Numerics over C:
 * the three lines of Z1 (l10, l11, l13) are continued from Fermat by Newton on the 4 coefficients of F_t restricted to the line;
 * sections of O(dH - Z1) are represented by degree-d polynomials vanishing on the lines, as functions sampled on S_t;
 * Phi_c : H^0(a1-H) (x) C^4 -> H^0(a1), (s_j) -> sum c_ij x_i s_j  (c_ij on the 6 invariant monomials);
 * minimise sigma_9(Phi_c)/sigma_1 over c (random restarts): a zero = a vector-like jump h^*(L1) = (0,4,1,0);
 * at each jump point: are the 9 g-fixed pairs on X (|p| = 0)?  is X singular there (Jacobian rank)?  and a Newton search for
   singular points of X elsewhere (from many random starts).  Free + smooth + jump = a genuine 27bar source."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
LINES = []
for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    (i, j), (k, l) = pairing
    for a in range(3):
        for b in range(3): LINES.append(((i, j, a), (k, l, b)))
MONS = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 3), (3, 2)]
def F(x, t):
    return x[0] ** 3 + x[1] ** 3 + x[2] ** 3 + x[3] ** 3 + t[0] * x[0] * x[2] * x[3] + t[1] * x[0] ** 2 * x[1] + t[2] * x[1] * x[2] * x[3] + t[3] * x[2] ** 3
def line_points(alpha, n, npts, rng):
    (i, j, a), (k, l, b) = LINES[n]
    pts = []
    for _ in range(npts):
        s, u = rng.normal(size=2) + 1j * rng.normal(size=2)
        x = np.zeros(4, complex); x[j] = s; x[l] = u; x[i] = alpha[0] * s + alpha[1] * u; x[k] = alpha[2] * s + alpha[3] * u
        pts.append(x)
    return np.array(pts)
def line_eqs(alpha, n, t):
    (i, j, a), (k, l, b) = LINES[n]
    vals = []
    for s, u in ((1, 0), (0, 1), (1, 1), (1, -1)):
        x = np.zeros(4, complex); x[j] = s; x[l] = u; x[i] = alpha[0] * s + alpha[1] * u; x[k] = alpha[2] * s + alpha[3] * u
        vals.append(F(x, t))
    return np.array(vals)
def continue_line(n, t, steps=40):
    (i, j, a), (k, l, b) = LINES[n]
    alpha = np.array([-w ** a, 0, 0, -w ** b], complex)
    for st in range(1, steps + 1):
        tt = np.array(t) * st / steps
        for _ in range(50):
            f = line_eqs(alpha, n, tt)
            J = np.zeros((4, 4), complex); h = 1e-7
            for c in range(4):
                e = np.zeros(4, complex); e[c] = h; J[:, c] = (line_eqs(alpha + e, n, tt) - f) / h
            d = np.linalg.solve(J, -f); alpha = alpha + d
            if np.linalg.norm(d) < 1e-13: break
    return alpha, float(np.abs(line_eqs(alpha, n, t)).max())
def sample_surface(t, N, rng):
    pts = []
    while len(pts) < N:
        x123 = rng.normal(size=3) + 1j * rng.normal(size=3)
        # cubic in x0: x0^3 + t2 x1 x0^2 + t1 x2 x3 x0 + (x1^3+x2^3+x3^3)
        r = np.roots([1, t[1] * x123[0], t[0] * x123[1] * x123[2], x123[0] ** 3 + x123[1] ** 3 + x123[2] ** 3 + t[2] * x123[0] * x123[1] * x123[2] + t[3] * x123[1] ** 3])
        pts.append(np.array([r[rng.integers(3)], *x123]))
    return np.array(pts)
def monos(d): return [e for e in itertools.product(range(d + 1), repeat=4) if sum(e) == d]
def evalm(pts, d):
    E = monos(d); return np.array([[np.prod(p ** np.array(e)) for e in E] for p in pts])
def run(t, rng, restarts=30):
    alphas = []; lres = []
    for n in (10, 11, 13):
        al, r = continue_line(n, t); alphas.append((n, al)); lres.append(r)
    S = sample_surface(t, 160, rng)
    def ideal_funcs(d):
        Lp = np.vstack([line_points(al, n, d + 4, rng) for n, al in alphas])
        Nul = np.linalg.svd(evalm(Lp, d))[2].conj().T
        rk = np.linalg.matrix_rank(evalm(Lp, d), tol=1e-8)
        V = Nul[:, rk:]                                                   # coefficient vectors vanishing on Z1
        Fv = evalm(S, d) @ V                                              # as functions on S
        U, sv, _ = np.linalg.svd(Fv, full_matrices=False)
        r = int((sv > 1e-8 * sv[0]).sum())
        return U[:, :r] * sv[:r], r, V
    s2, r2, _ = ideal_funcs(2); s3, r3, _ = ideal_funcs(3)
    # basis of the target space H^0(a1) as functions: s3 (r3 columns)
    Qt, _ = np.linalg.qr(s3)
    PhiM = []
    for (i, jj) in MONS:
        cols = []
        for j in range(4):
            for q in range(r2):
                cols.append(S[:, i] * s2[:, q] if jj == j else np.zeros(len(S), complex))
        PhiM.append(np.array(cols).T)
    PhiQ = [Qt.conj().T @ Mm for Mm in PhiM]
    def Phi(c):
        M = sum(cm * Mm for cm, Mm in zip(c, PhiM))
        return sum(cm * Mq for cm, Mq in zip(c, PhiQ)), np.linalg.norm(M - Qt @ (Qt.conj().T @ M))
    res = dict(t=list(map(complex, t)), line_residuals=lres, h0_a1mH=r2, h0_a1=r3)
    c_ty = np.array([1, 0, 0, 2, 3, 4], complex)
    M, resid = Phi(c_ty); sv = np.linalg.svd(M, compute_uv=False)
    res['TY_point_sv_ratio'] = float(sv[r3 - 1] / sv[0]); res['target_residual'] = float(resid / np.linalg.norm(M))
    fixed_x = []
    for k in range(3):
        r = np.roots([1, t[1], 0, 1])                                       # x0^3 + t2 x0^2 x1 + x1^3 = 0 at x1 = 1 ... solve in x0
    rx = np.roots([1, t[1], 0, 1]); fixed_x = [np.array([z, 1, 0, 0]) for z in rx]
    fixed_y = [np.array([1, -w ** k, 0, 0]) for k in range(3)]
    def objective(v):
        c = v[:6] + 1j * v[6:]; nc = np.linalg.norm(c)
        if not np.isfinite(nc) or nc < 1e-12: return 1.0
        c = c / nc
        M = sum(cm * Mq for cm, Mq in zip(c, PhiQ))
        if not np.all(np.isfinite(M)): return 1.0
        s = np.linalg.svd(M, compute_uv=False); return float(s[r3 - 1] / s[0])
    jumps = []
    for rs in range(restarts):
        v0 = rng.normal(size=12)
        try:
            r = minimize(objective, v0, method='Nelder-Mead', options=dict(maxiter=6000, xatol=1e-12, fatol=1e-15))
            r = minimize(objective, np.clip(r.x, -5, 5), method='Powell', bounds=[(-5, 5)] * 12, options=dict(maxiter=20000, xtol=1e-12, ftol=1e-16))
        except Exception:
            continue
        if r.fun < 1e-9:
            c = r.x[:6] + 1j * r.x[6:]; c = c / np.linalg.norm(c)
            pfix = [abs(sum(cm * x[i] * y[jj] for cm, (i, jj) in zip(c, MONS))) / (np.linalg.norm(x) * np.linalg.norm(y)) for x in fixed_x for y in fixed_y]
            # factorisation test of the 2x2 block
            det2 = abs(c[0] * c[3] - c[1] * c[2]) / np.linalg.norm(c[:4]) ** 2
            jumps.append(dict(sv_ratio=float(r.fun), min_fixed_pair_p=float(min(pfix)), det2x2=float(det2), c4c5=[float(abs(c[4])), float(abs(c[5]))]))
    # targeted search on the stratum c4 c5 != 0 (fix c4 = 1, c5 random nonzero; optimise c0..c3)
    c5fix = complex(*rng.normal(size=2)); c5fix = 0.8 * c5fix / abs(c5fix)
    def obj4(v):
        c = np.array([*(v[:4] + 1j * v[4:]), 1.0, c5fix]); M = sum(cm * Mq for cm, Mq in zip(c, PhiQ))
        if not np.all(np.isfinite(M)): return 1.0
        sv_ = np.linalg.svd(M, compute_uv=False); return float(sv_[r3 - 1] / sv_[0])
    def jac_rank(c, x, y):
        dFx = np.array([3 * x[0] ** 2 + t[0] * x[2] * x[3] + 2 * t[1] * x[0] * x[1], 3 * x[1] ** 2 + t[1] * x[0] ** 2 + t[2] * x[2] * x[3], 3 * x[2] ** 2 + t[0] * x[0] * x[3] + t[2] * x[1] * x[3] + 3 * t[3] * x[2] ** 2, 3 * x[3] ** 2 + t[0] * x[0] * x[2] + t[2] * x[1] * x[2]])
        dFy = 3 * y ** 2
        dpx = np.zeros(4, complex); dpy = np.zeros(4, complex)
        for cm, (i, jj) in zip(c, MONS): dpx[i] += cm * y[jj]; dpy[jj] += cm * x[i]
        J = np.array([np.r_[dFx, np.zeros(4)], np.r_[np.zeros(4), dFy], np.r_[dpx, dpy]])
        sv_ = np.linalg.svd(J, compute_uv=False); return int((sv_ > 1e-7 * sv_[0]).sum())
    fac = []
    for rs in range(restarts):
        try:
            r = minimize(obj4, rng.normal(size=8), method='Powell', bounds=[(-5, 5)] * 8, options=dict(maxiter=20000, xtol=1e-13, ftol=1e-17))
            r = minimize(obj4, r.x, method='Nelder-Mead', options=dict(maxiter=8000, xatol=1e-14, fatol=1e-17))
        except Exception:
            continue
        if r.fun < 1e-9:
            c = np.array([*(r.x[:4] + 1j * r.x[4:]), 1.0, c5fix])
            pf = []; sing = 0
            for x in fixed_x:
                for y in fixed_y:
                    pv = abs(sum(cm * x[i] * y[jj] for cm, (i, jj) in zip(c, MONS))) / (np.linalg.norm(x) * np.linalg.norm(y))
                    pf.append(pv)
                    if pv < 1e-7 and jac_rank(c, x, y) < 3: sing += 1
            fac.append(dict(sv_ratio=float(r.fun), det2x2=float(abs(c[0] * c[3] - c[1] * c[2]) / np.linalg.norm(c[:4]) ** 2),
                            fixed_pairs_on_X=int(sum(1 for v in pf if v < 1e-7)), singular_fixed_pairs=sing, min_fixed_p=float(min(pf))))
    genuine = [j for j in fac if np.isfinite(j['det2x2']) and j['min_fixed_p'] < 1e3]
    res['factorised_stratum_runs'] = len(fac); res['factorised_genuine_solutions'] = len(genuine)
    res['factorised_stratum_jumps'] = genuine[:8]
    res['factorised_jumps_all_through_fixed_points'] = bool(genuine) and all(j['fixed_pairs_on_X'] >= 3 and j['singular_fixed_pairs'] >= 3 for j in genuine)
    res['all_genuine_have_factorised_2x2'] = all(j['det2x2'] < 1e-10 for j in genuine)
    res['jumps_found'] = len(jumps)
    res['jumps'] = jumps[:8]
    res['jump_with_fixed_points_off_X'] = sum(1 for j in jumps if j['min_fixed_pair_p'] > 1e-4)
    return res
if __name__ == '__main__':
    rng = np.random.default_rng(128853)
    out = {}
    for name, t in (('t3=0.8 (x1x2x3)', (0.0, 0.0, 0.8, 0.0)), ('t4=0.6 (x2^3)', (0.0, 0.0, 0.0, 0.6)), ('all four', (0.5, 0.3, 0.6, 0.4)), ('complex all four', (0.4+0.3j, 0.2-0.5j, 0.6+0.1j, -0.3+0.2j))):
        out[name] = run(t, rng)
        print(name, {k: v for k, v in out[name].items() if k != 'jumps'}, flush=True)
    json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12886d_conifold_nogo_more_deformations.json'), 'w'), indent=1, default=str)
