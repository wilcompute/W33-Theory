"""Pass 12953 (Claude track): flavour from the parallel magnetic construction (35192561d, analysis/TOE_20261213_EXTERIOR_GRAVITY_MAGNETIC_CLIFFORD.md sec. 4-5).
 Their result: charge-2 Higgs; multiplication Sym^2 H0(L) -> H0(L^2) is an exact isometry (m^dag m = c I, c = 1.5527), so Y_ij = <h, psi_i psi_j> is ANY symmetric
 matrix chosen by the Higgs vev direction; with the actual geometric C3 lift diag(w^2,1,1) the invariant Higgs directions give a symmetric Yukawa supported on
 the generation block {1,2} (rank <= 2, first family massless).
 (1) Test: Y_u, Y_d = symmetric, block {1,2} O(1) (independent Higgs directions for up and down) + C3-breaking first-family row/column eps*O(1);
     P(7 quark observables within 0.5 dex) vs eps; control textbook FN (Pass 12945, P ~ 0.20). Also the block-internal hierarchy m_c/m_t needed.
 (1b) Harder fit of the general H27 texture of Pass 12952 (600 least-squares starts, two start strategies).
 (2) delta_CP: with O(1) random phases delta is ~uniform for every texture, so a delta_CP window multiplies all lepton P equally (no change to ratios).
usage: py -3 analysis/toe_pass12953_round.py   (~6 min)"""
import itertools, json, math, os
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
rng = np.random.default_rng(31)
T = np.array([1 / 290, 1 / 600, 1 / 50, 1 / 20, 0.225, 0.042, 0.0037])
def obs(Yu, Yd):
    Uu, su, _ = np.linalg.svd(Yu); Ud, sd, _ = np.linalg.svd(Yd)
    V = np.abs(np.einsum("...ji,...jk->...ik", Uu.conj(), Ud))
    return np.stack([su[..., 1] / su[..., 0], su[..., 2] / su[..., 1], sd[..., 1] / sd[..., 0], sd[..., 2] / sd[..., 1], V[..., 2, 1], V[..., 1, 0], V[..., 2, 0]], -1)
def ok(o, tol=0.5): return np.all(np.abs(np.log10(np.maximum(o, 1e-30) / T)) < tol, axis=-1)
cplx = lambda s: np.exp(rng.normal(0, 0.5, s)) * np.exp(1j * rng.uniform(0, 2 * np.pi, s))
def sym(C): return (C + np.swapaxes(C, -1, -2)) / 2

# ---- (1) rank-2 block + eps
N = 100000
mag = {}
for eps in (0.003, 0.01, 0.03, 0.1, 0.3):
    def Y():
        C = sym(cplx((N, 3, 3)))
        C[:, 0, :] *= eps; C[:, :, 0] *= eps  # first family (index 0 in their ordering is the C3-charged one) suppressed
        return C
    o = obs(Y(), Y())
    mag[str(eps)] = dict(P_all7=float(ok(o).mean()), median_r_ct=float(np.median(o[:, 0])), median_Vcb=float(np.median(o[:, 5])))
    print(f"(1) magnetic rank-2 block + eps {eps}: P(7 quark obs) = {ok(o).mean():.4f}; median m_c/m_t {np.median(o[:, 0]):.2f} (needs 0.0034), median |V_cb| {np.median(o[:, 5]):.2f}")
res["magnetic_rank2"] = mag
# best case: allow a block-internal hierarchy too (Higgs direction tuned): block = [[eps2, 1],[1, 1]]-like via FN eps^(q_i + q_j) inside the block
best = (0, None)
for eps in (0.01, 0.03, 0.1, 0.3):
    for q in range(0, 4):
        for e2 in (0.03, 0.1, 0.2, 0.3):
            def Y():
                C = sym(cplx((N // 5, 3, 3)))
                C[:, 0, :] *= eps; C[:, :, 0] *= eps
                C[:, 1, :] *= e2 ** q; C[:, :, 1] *= e2 ** q
                return C
            p = float(ok(obs(Y(), Y())).mean())
            if p > best[0]: best = (p, dict(eps=eps, q=q, e2=e2))
res["magnetic_rank2_plus_block_hierarchy"] = dict(P=best[0], **(best[1] or {}))
print(f"(1) with an extra block-internal hierarchy (eps2^q on family 1): best P = {best[0]:.4f} at {best[1]}")

# ---- (1b) harder general-H27 fit
def h27(a, b, h):
    Y = np.zeros((3, 3), complex)
    for i in range(3): Y[i, i] = a * h[i]
    for i, j in itertools.permutations(range(3), 2): Y[i, j] = b * h[3 - i - j]
    return Y
def resid(p):
    au, bu, ad, bd = p[0] + 1j * p[1], p[2] + 1j * p[3], p[4] + 1j * p[5], p[6] + 1j * p[7]
    hu = np.array([1.0, 10 ** p[8] * np.exp(1j * p[9]), 10 ** p[10] * np.exp(1j * p[11])])
    hd = np.array([1.0, 10 ** p[12] * np.exp(1j * p[13]), 10 ** p[14] * np.exp(1j * p[15])])
    o = obs(h27(au, bu, hu)[None], h27(ad, bd, hd)[None])[0]
    return np.log10(np.maximum(o, 1e-30) / T)
best_cost, best_x = 1e9, None
for it in range(600):
    if it % 2 == 0:
        x0 = np.concatenate([rng.normal(0, 1, 8), rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1), rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1),
                             rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1), rng.uniform(-6, 0, 1), rng.uniform(0, 6.28, 1)])
    else:  # hierarchical starts: vevs ~ (1, eps^2, eps^4)-like, b/a small
        x0 = np.array([1, 0, rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), 1, 0, rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3),
                       rng.uniform(-3, -1.5), rng.uniform(0, 6.28), rng.uniform(-6, -3), rng.uniform(0, 6.28),
                       rng.uniform(-2, -1), rng.uniform(0, 6.28), rng.uniform(-3.5, -2), rng.uniform(0, 6.28)])
    try:
        r = least_squares(resid, x0, method="trf", max_nfev=2500)
    except Exception:
        continue
    if r.cost < best_cost: best_cost, best_x = r.cost, r.x
mx = float(np.max(np.abs(resid(best_x))))
res["H27_fit_hard"] = dict(starts=600, max_abs_log10_residual=mx, residuals=list(resid(best_x)))
print(f"(1b) general H27, 600 starts: best max |log10 residual| = {mx:.3f}; residuals {np.round(resid(best_x), 2).tolist()}")
res["delta_cp_note"] = "random O(1) phases give delta_CP ~ uniform for every texture: a delta_CP window rescales all lepton P equally (ratios of Pass 12946/12948 unchanged)"
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12953_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12953_round.json")
