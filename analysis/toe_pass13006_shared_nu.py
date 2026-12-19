"""Pass 13006, part 8.  Neutrino matrix (direct or inverse) = mu + g S + y a a^T [+ z S^2], real, same S and a as the quarks; U_e from part 7.  Fit: splitting ratio, three angles, delta (NuFIT profile)."""
from toe_pass13006_shared_lepton import *
RAT = 7.49e-5 / 2.513e-3
def nu(y, d, b, Ue, inv, full=False):
    M = np.diag(y[0] + y[1] * d).astype(float) + y[2] * np.outer(b, b) + (np.diag(d * d) * y[3] if len(y) > 3 else 0); w, O = np.linalg.eigh(M); w = np.where(abs(w) < 1e-20, 1e-20, w); w = 1 / w if inv else w; o = np.argsort(abs(w)); w = abs(w[o]); V = Ue.conj().T @ O[:, o]; t = ang(V); r = (w[1]**2 - w[0]**2) / (w[2]**2 - w[0]**2 + 1e-300); dd = dl(V) if 1e-9 < t.min() and t.max() < 1 - 1e-9 else 0.
    q = np.r_[(math.log(r + 1e-30) - math.log(RAT)) / .025, (t[0] - .3039) / .0055, (t[1] - .0224) / .00055, (t[2] - .48) / .03, math.sqrt(ddelta(dd))]; return (q, t, dd, w) if full else q
def job(q):
    d, b, inv_e, m, k, inv, nz, s = q; rng = np.random.default_rng(s); d, b = np.array(d), np.array(b); w, U = np.linalg.eigh(herm(d + m, b * k)); w = 1 / w if inv_e else w; Ue = U[:, np.argsort(abs(w))]; best = (1e99,)
    for _ in range(150):
        y = np.r_[rng.choice([-1, 1], 3 + nz) * 10 ** rng.uniform(-5, 0, 3 + nz)]; f = lambda z: nu(np.r_[sh(z)], d, b, Ue, inv)
        try: r = least_squares(f, np.cbrt(y), x_scale="jac", max_nfev=80)
        except Exception: continue
        if 2 * r.cost < best[0]: u = nu(sh(r.x), d, b, Ue, inv, True); best = (2 * r.cost, inv_e, inv, nz, m, k, (sh(r.x) / max(abs(sh(r.x)))).tolist(), u[1].tolist(), u[2], (u[3] / u[3][2]).tolist())
    return best
if __name__ == "__main__":
    rng = np.random.default_rng(3); x = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass13006_seesaw_zero.json")))["full"][0][1]); D = np.array([sh(x[0]), sh(x[1]), 1.]); a = sh(x[2:5]); J = []
    for ie in (1, 0):
        d, b, S = lepton(D, a, ie, rng); J += [(d.tolist(), b.tolist(), ie, m, k, i, nz, s) for m, k in S for i in (0, 1) for nz in (0, 1) for s in range(2)]
    with Pool(5) as p: R = sorted(p.map(job, J, chunksize=1), key=lambda r: r[0])
    json.dump(R, open(os.path.join(ROOT, "data", "toe_pass13006_shared_nu.json"), "w"), default=float)
    for nz in (0, 1):
        for r in [r for r in R if len(r) > 1 and r[3] == nz][:5]: print("chi2 %.1f" % r[0], "e", "seesaw" if r[1] else "direct", "nu", "inverse" if r[2] else "direct", "S^2" if nz else "", "coef", np.round(r[6], 5), "sin2", np.round(r[7], 4), "delta %.0f" % r[8], "m", np.round(r[9], 3))
