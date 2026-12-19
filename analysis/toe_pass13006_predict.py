"""Pass 13006, part 9.  What the shared-vector seesaw predicts: leave one CKM number out, solve for the rest, list every distinct prediction with propagated error.  Part 10: delta - neutrino mass sum link against cosmology.  Part 11: top mass with the FLAG 2024 + PDG 2024 alpha_s."""
from toe_pass13006_shared2 import *
import toe_pass13000_audit as Au
LAB = ["Vus", "Vcb", "Vub", "gamma"]; G.INV[:] = [1, 1]
def vals(x): _, V = obsq(*build(x)[:2], T0); a = abs(V); c = math.sqrt(1 - a[0, 2]**2); return np.array([a[0, 1] / c, a[1, 2] / c / Au.r0, a[0, 2] / Au.r0, math.degrees(np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj()))])
T0 = target(0); COV = np.linalg.inv(T0[1].T @ T0[1])
def loo(q):
    i, s = q; G.INV[:] = [1, 1]; keep = [j for j in range(4) if j != i]; W3 = np.linalg.inv(np.linalg.cholesky(COV[np.ix_(keep, keep)])); Wi = np.linalg.inv(T0[1]); rng = np.random.default_rng(s)
    def f(x): r = fq(x, T0); d = (Wi @ r[4:])[keep]; return np.r_[r[:4], W3 @ d, 1e-3 * r[4 + i] * 0]
    B = []
    for _ in range(40):
        x = np.cbrt(np.r_[rng.choice([-1, 1], 5) * 10 ** rng.uniform(-6, 0, 5), rng.choice([-1, 1], 2) * 10 ** rng.uniform([-6, -2], [.3, 3])])
        try: b = least_squares(f, x, x_scale="jac", max_nfev=200)
        except Exception: continue
        if 2 * b.cost < .02:
            g = np.array([(vals(b.x * (1 + 1e-5 * (np.arange(7) == k)))[i] - vals(b.x)[i]) / (1e-5 * b.x[k]) for k in range(7)]); Jc = b.jac[:, :]; C = np.linalg.pinv(Jc.T @ Jc); B.append((i, float(vals(b.x)[i]), float(math.sqrt(max(g @ C @ g, 0)))))
    return B
if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True); out = {}; x0 = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass13006_seesaw_zero.json")))["full"][0][1]); print("best point", vals(x0))
    with Pool(5) as p: R = sum(p.map(loo, [(i, s) for i in range(4) for s in range(12)], chunksize=1), [])
    for i in range(4):
        S = []
        for _, v, e in sorted(r for r in R if r[0] == i):
            if not S or abs(v - S[-1][0]) > max(.02 * abs(v), 1e-6): S.append([v, e, 1])
            else: S[-1][2] += 1
        out[LAB[i]] = S; print("leave out", LAB[i], "measured", vals(x0)[i], "predictions (value, error, hits):", [(round(a, 5), round(b, 5), n) for a, b, n in S], flush=True)
    # part 10
    A = json.load(open(os.path.join(ROOT, "data", "toe_pass13005_pull_3.json"))); print("pull data keys", str(A)[:300])
    # part 11
    da = .0007; out["top"] = dict(shift=387 * (.1181 - .1180), err=math.sqrt((387 * da)**2 + .11**2 + .15**2)); print("top", out["top"], [round(m + out["top"]["shift"], 2) for m in (172.45, 172.86)])
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13006_predict.json"), "w"), indent=1, default=float)
