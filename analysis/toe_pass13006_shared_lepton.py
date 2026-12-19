"""Pass 13006, part 7.  Leptons from the same S and a.  H_e = (mu_e + g_e S + i k_e [a]x)^-1 (or direct), three numbers for three masses.  Neutrino Majorana masses cannot see the antisymmetric a, so they are diagonal in S: PMNS = U_e^dagger up to ordering.  Nothing is left to adjust."""
from toe_pass13006_shared2 import *
from toe_pass13006_lepton import ang, dl
import itertools
LE = np.log(H.LEP)
def lepton(D, a, inv, rng, n=200):
    """all real solutions (mu, k) with g = 1 of the two mass ratios"""
    sc = max(abs(D)); D = D / sc; a = a / np.linalg.norm(a); S = []
    def f(y):
        w = np.sort(abs(np.linalg.eigvalsh(herm(D + sh(y[0]), a * sh(y[1]))))) + 1e-30; w = np.sort(1 / w) if inv else w; return np.log(w[1:] / w[:-1]) - LE
    for _ in range(n):
        y0 = np.cbrt([rng.choice([-1, 1]) * 10 ** rng.uniform(-6, .5), 10 ** rng.uniform(-5, 2)])
        if rng.random() < .5: y0[0] = np.cbrt(-D[rng.integers(3)] + rng.normal() * 10 ** rng.uniform(-5, -1))
        try: b = least_squares(f, y0, x_scale="jac", max_nfev=80)
        except Exception: continue
        if b.cost < 1e-12:
            m, k = sh(b.x[0]), abs(sh(b.x[1]))
            if not any(abs(m - s[0]) < 1e-4 * abs(m) + 1e-9 and abs(k - s[1]) < 1e-4 * k + 1e-9 for s in S): S.append((m, k))
    return D, a, S
def pmns(D, a, m, k, inv, oct23=None):
    w, U = np.linalg.eigh(herm(D + m, a * k)); w = 1 / w if inv else w; U = U[:, np.argsort(abs(w))]; best = None
    for p in itertools.permutations(range(3)):
        V = U.conj().T[:, p]; t = ang(V); c = ((t[0] - .3039) / .0055)**2 + ((t[1] - .0224) / .00055)**2 + ((t[2] - .48) / .03)**2; best = min(best or (1e99,), (c, p, t.tolist(), dl(V), V))
    return best
if __name__ == "__main__":
    rng = np.random.default_rng(3); Z = json.load(open(os.path.join(ROOT, "data", "toe_pass13006_seesaw_zero.json")))["full"]; seen = []; out = []
    for c, x in Z:
        if c > 4: continue
        x = np.array(x); D = np.array([sh(x[0]), sh(x[1]), 1.]); a = sh(x[2:5]); i = np.argsort(abs(D)); key = np.round(np.r_[np.log(abs(D[i] / D[i][-1]))[:2], np.log(abs(a[i]) / np.linalg.norm(a))], 1)
        if any(abs(key - k).max() < .15 for k in seen): continue
        seen.append(key); print("quark solution chi2", round(c, 2), "S", D[i] / D[i][-1], "|a| ratios", abs(a[i]) / np.linalg.norm(a), "mu_d/S3", sh(x[5]) / D[i][-1], "k_d", sh(x[6]), flush=True)
        for inv in (1, 0):
            d, b, S = lepton(D, a, inv, rng)
            for m, k in S: q = pmns(d, b, m, k, inv); out.append((q[0], inv, m, k, c, q[2], q[3])); print("   ", "seesaw" if inv else "direct", f"mu {m:.5g} k {k:.5g}  sin2(12,13,23) = {np.round(q[2],4)} delta {q[3]:.0f}  chi2 {q[0]:.1f}", flush=True)
    json.dump(sorted(out), open(os.path.join(ROOT, "data", "toe_pass13006_shared_lepton.json"), "w"), default=float)
