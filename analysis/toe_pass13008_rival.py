"""Pass 13008, part 3.  The E6 seesaw form (Stech-Tavartkiladze) m_d = G + f iA - s (iA) G^-1 (iA): random-CKM control (missing in Pass 13007), and charged leptons with the same G and A: (f_e, s_e) from the two mass ratios, compared with the down-quark values, plus m_tau/m_b at equal scale."""
from toe_pass13007_e6fit import *
import toe_pass13007_unify as UN
from toe_pass13006_texture import target
K = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_stech.json")))["4"][0]
def mat(x, sg, s): R = np.diag([Y["u"] * sg[0], Y["c"] * sg[1], Y["t"]]) / Y["t"]; A = herm(np.zeros(3), np.array(x[:3])); return R, A, R + x[3] * A - s * A @ np.linalg.solve(R, A)
def gg(y, sg, s, T):
    M = mat(sh(y), sg, s)[2]; U, sv, _ = np.linalg.svd(M); o = np.argsort(sv); l = np.log(sv[o] + 1e-30); V = U[:, o]; ab = abs(V) + 1e-30; c = math.sqrt(max(1 - ab[0, 2]**2, 1e-12)); v, W = T; gm = np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj() * np.exp(-1j * v[3]))
    return np.r_[(l[1] - l[0] - LM[2]) / SM[2], (l[2] - l[1] - LM[3]) / SM[3], W @ np.array([math.log(ab[0, 1] / c) - v[0], math.log(ab[1, 2] / c) - v[1], math.log(ab[0, 2]) - v[2], gm])]
X0 = np.abs(K[3][0])
def one(sd):
    T = target(sd); rng = np.random.default_rng(sd); B = []
    for sg in itertools.product([1, -1], [1, -1]):
        for s in (1, -1):
            for i in range(20):
                x = np.cbrt(rng.choice([-1, 1], 4) * (X0 * 10 ** rng.normal(0, .7, 4) if i % 2 else 10 ** rng.uniform([-5, -5, -5, -1], [-1, -1, -1, 3])))
                try: B.append(2 * least_squares(gg, x, args=(sg, s, T), x_scale="jac", max_nfev=60).cost)
                except Exception: pass
    return sd, min(B)
if __name__ == "__main__":
    out = {}; x, sg, s = np.array(K[3][0]), K[2], K[1]; R, A, M = mat(x, sg, s); md = np.sort(np.linalg.svd(M, compute_uv=False)); rng = np.random.default_rng(0); L = []
    f = lambda y, full=False: np.sort(np.linalg.svd(R + sh(y[0]) * A - sh(y[1]) * A @ np.linalg.solve(R, A), compute_uv=False))
    for _ in range(400):
        y0 = np.cbrt(rng.choice([-1, 1], 2) * np.array([x[3], 1]) * 10 ** rng.uniform(-2, 1.5, 2))
        try: b = least_squares(lambda y: np.diff(np.log(f(y) + 1e-30)) - UN.LEPT, y0, x_scale="jac", max_nfev=80)
        except Exception: continue
        if b.cost < 1e-14:
            z = (abs(sh(b.x[0])) / abs(x[3]), sh(b.x[1]) / s, f(b.x)[2] / md[2])
            if not any(np.allclose(z, q, rtol=1e-3) for q in L): L.append(z)
    print("best quark", K[0], "signs", sg, s, "needed m_tau/m_b", math.exp(UN.BT)); [print("  f_e/f_d %.4f  s_e/s_d %.4f  m_tau/m_b at equal G %.3f" % z) for z in sorted(L)]; out["leptons"] = sorted(L)
    with Pool(8) as P: c = sorted(v for _, v in P.imap_unordered(one, range(0, 101))); 
    out["control"] = c; print("data", one(0)[1], "all sorted", np.round(c[:8], 2), "n random 100; below 5, 10, 30:", [sum(v < k for v in c) - 1 for k in (5, 10, 30)]); json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13008_rival.json"), "w"), indent=1)
