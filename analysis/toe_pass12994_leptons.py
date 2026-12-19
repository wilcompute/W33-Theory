"""Pass 12994, part 3: leptons on the SAME three CP2 points. Charged leptons: A = sum c v v* (sizes fixed by three masses, signs free). Neutrinos: N = sum n v v^T (or conjugate), N = light mass matrix or its inverse.
 Four real settings against s12, s13, s23, mass-splitting ratio; output delta, sum of masses, m_bb. NuFIT-type inputs of Pass 12992. Controls: random rays."""
import itertools, json, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_rays import rays, I
rg = np.random.default_rng(4); re = np.array([16.8 * 207, 16.8, 1.]); tgt = np.array([.309, .0222, .48, .0298]); err = np.array([.009, .0007, .04, .001])
def sizes(w, s):
    t = np.log(re); x = t.copy(); f = lambda y: np.log(np.sort(np.abs(np.linalg.eigvalsh((w * (s * np.exp(y))) @ w.conj().T)))[::-1]) - t
    for _ in range(60):
        F = f(x)
        if abs(F).max() < 1e-9: return s * np.exp(x)
        J = np.array([(f(x + 1e-5 * e) - F) / 1e-5 for e in np.eye(3)]).T
        try: x = x - np.clip(np.linalg.solve(J, F), -1, 1)
        except np.linalg.LinAlgError: return None
    return None
def obs(Ue, N, inv):
    R, m, Rh = np.linalg.svd(N)
    if inv: m = 1 / m; R = R.conj()          # m_nu = N^-1 for symmetric N
    else: R, m = R[:, ::-1], m[::-1]
    u = Ue.conj().T @ R if not inv else Ue.conj().T @ R; a = abs(u) ** 2; e3 = a[0, 2]; c = 1 - e3
    J = (u[0, 0] * u[1, 1] * u[0, 1].conj() * u[1, 0].conj()).imag; s12, s23 = a[0, 1] / c, a[1, 2] / c; sd = J / max(np.sqrt(s12 * (1 - s12) * s23 * (1 - s23) * e3) * c, 1e-12)
    k = np.sqrt(2.534e-3 / (m[2] ** 2 - m[0] ** 2)); return np.array([s12, e3, s23, (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)]), dict(sin_delta=float(sd), sum=float(k * m.sum()), m1=float(k * m[0]))
def test(w, starts=10):
    res = []
    for s in itertools.product((1, -1), repeat=3):
        if s[2] < 0: continue
        for perm in itertools.permutations(range(3)):
            c = None; W = w[:, perm]; c = sizes(W, np.array(s))
            if c is None: continue
            e, U = np.linalg.eigh((W * c) @ W.conj().T); Ue = U[:, np.argsort(-abs(e))]
            for conj, inv in itertools.product((0, 1), repeat=2):
                z = W.conj() if conj else W; N = lambda p: (z * np.array([1, np.exp(p[0] + 1j * p[1]), np.exp(p[2] + 1j * p[3])])) @ z.T
                best = min((least_squares(lambda p: (obs(Ue, N(p), inv)[0] - tgt) / err, np.r_[rg.normal() * 2, rg.uniform(0, 6.3), rg.normal() * 2, rg.uniform(0, 6.3)], max_nfev=50) for _ in range(starts)), key=lambda r: r.cost)
                res.append((2 * best.cost, dict(signs=s, perm=perm, conj=conj, inv=inv, n=best.x.tolist(), **obs(Ue, N(best.x), inv)[1], fit=obs(Ue, N(best.x), inv)[0].tolist())))
            break  # sizes solved from one ordering: permuting columns relabels the same problem
    res.sort(key=lambda r: r[0]); return res
if __name__ == "__main__":
    V = I.mixing(); out = {}
    for i in (0, 3, 4, 7, 8, 11, 12, 15):
        r = test(rays(V, I.PAIRS[i])[0]); out[str(i)] = [dict(chi2=c, **d) for c, d in r[:6]]; print(i, [(round(c, 1), d["signs"], "conj" if d["conj"] else "-", "inv" if d["inv"] else "dir", round(d["sin_delta"], 2), round(d["sum"], 4)) for c, d in r[:4]], flush=True)
    ctl = []
    for _ in range(8):
        w = rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)); r = test(w / np.linalg.norm(w, axis=0), 4); ctl.append(r[0][0] if r else None)
    out["control_random_rays"] = ctl; print("control: best chi2 for random rays", ctl)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12994_leptons.json"), "w"), indent=1)
