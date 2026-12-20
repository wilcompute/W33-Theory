"""Pass 13009, part 2.  How typical is nature if quark mixing comes from three vectors with up-quark masses given?
 M_d = S + mu + i alpha sqrt(det S) [S^(-1/2) o]x.  Draw o isotropic, alpha log-uniform 1..100, mu fixed by m_b/m_s-free choice: log-uniform 1e-4..1e-2.  Percentiles of the 6 observables.
 Rivals: A isotropic with log-uniform size; A components independently log-uniform 1e-4..1.  Likelihood comparison = fraction of draws within a factor 1.3 of all four of |Vus|,|Vcb|,|Vub|,m_d/m_s and m_s/m_b.
 Also: chance that A sqrt(S) has spread <= observed when A components are independent log-uniform, scanning 5 exponents."""
from toe_pass13007_joint import *
from toe_pass13005_common import Y
def many(S, mu, A):
    n = len(mu); M = np.zeros((n, 3, 3), complex); M[:, range(3), range(3)] = S + mu[:, None]
    for i, j, k, s in ((0, 1, 2, 1), (1, 2, 0, 1), (0, 2, 1, -1)): M[:, i, j] = 1j * s * A[:, k]; M[:, j, i] = -1j * s * A[:, k]
    w, U = np.linalg.eigh(M); m = 1 / np.abs(w); o = np.argsort(m, 1); m = np.take_along_axis(m, o, 1); U = np.take_along_axis(np.abs(U), o[:, None, :], 2); return np.stack([U[:, 0, 1], U[:, 1, 2], U[:, 0, 2], m[:, 0] / m[:, 1], m[:, 1] / m[:, 2]], 1)
if __name__ == "__main__":
    rng = np.random.default_rng(1); N = 2000000; S = np.abs(S0((1, 1))); v = T0[0]; data = np.array([math.exp(v[0]), math.exp(v[1]), math.exp(v[2]), math.exp(-LM[2]), math.exp(-LM[3])]); out = dict(data=data.tolist()); lab = ["Vus", "Vcb", "Vub", "md/ms", "ms/mb"]
    iso = rng.normal(size=(N, 3)); iso /= np.linalg.norm(iso, axis=1)[:, None]; mu = 10 ** rng.uniform(-4, -2, N) * rng.choice([-1, 1], N); al = 10 ** rng.uniform(0, 2, N)
    P = {"three vectors": al[:, None] * math.sqrt(S.prod()) * iso / np.sqrt(S), "isotropic A": iso * 10 ** rng.uniform(-3, 0, N)[:, None], "independent log-uniform A": rng.choice([-1, 1], (N, 3)) * 10 ** rng.uniform(-4, 0, (N, 3))}
    for k, A in P.items():
        o = many(S, mu, A); hit = (np.abs(np.log(o / data)) < math.log(1.3)).all(1).mean(); hit2 = (np.abs(np.log(o / data)) < math.log(2)).all(1).mean(); q = [float((o[:, i] < data[i]).mean()) for i in range(5)]; out[k] = dict(hit13=float(hit), hit2=float(hit2), percentile=q, median=np.median(o, 0).tolist()); print(k, "within x1.3: %.2e  x2: %.2e" % (hit, hit2), dict(zip(lab, np.round(q, 2))), "medians", np.round(np.median(o, 0), 4))
    q = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_joint_fit.json")))["best3"][0]; a = np.abs(np.array(q[2][1:4])); sp = lambda b: b.max(-1) / b.min(-1); obs = sp(a * np.sqrt(S)); R = 10 ** rng.uniform(-4, 0, (N, 3)); p1 = float((sp(R * np.sqrt(S)) <= obs).mean()); p5 = float((np.min([sp(R * S**e) for e in (0, .25, .5, 1, -.5)], 0) <= obs).mean()); out["spread"] = dict(observed=float(obs), p_exponent_half=p1, p_best_of_five=p5); print("spread", obs, "p", p1, "after five exponents", p5)
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13009_typical.json"), "w"), indent=1)
