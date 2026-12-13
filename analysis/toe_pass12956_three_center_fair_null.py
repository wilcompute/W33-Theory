"""Pass 12956 (Claude track): fair-null test of the parallel three-centre magnetic hierarchy (b70f7d2fe s4).

Their exact structure: Y = P_a(y+s_a)^dag diag(c) conj(P_b(y+s_b)), c = (1, eps/2, eps^2/4) from a supplied
chain potential, three coherent centres y_k.  Physical consistency imposed here: the doublet Q is ONE field,
so it carries the same shift s_Q in the up and down Yukawas; u^c, d^c carry s_u, s_d.  H_u, H_d share the
three wells but have independent eps_u, eps_d (log-uniform), O(1) random prefactors/phases, and either the
same or independent centre ordering.  Statistic: P(all 7 quark observables within 0.5 dex), same as the
textbook FN null P ~ 0.20 (Pass 12944).  Evaluation sections are the parallel track's (code reused)."""
from pathlib import Path
src = Path(__file__).with_name("toe_20261213_magnetic_higgs_vacuum.py").read_text()
exec(src.split("# Check analytic gradient")[0].replace("N=10", "N=8"))
import json
OBS = np.log10([1 / 290, 1 / 600, 1 / 50, 1 / 20, .225, .042, .0037])
names = ["mc/mt", "mu/mc", "ms/mb", "md/ms", "Vus", "Vcb", "Vub"]
rng = np.random.default_rng(12956)
def ev(pts):
    return sections(np.atleast_2d(pts), 1, seeds) @ W  # (k,3)
def obs(Yu, Yd):
    U, s, _ = np.linalg.svd(Yu); D, t, _ = np.linalg.svd(Yd)
    K = (U.conj().T @ D)[::-1, ::-1]; A = np.abs(K)
    J = float(np.imag(K[0, 0] * K[1, 1] * np.conj(K[0, 1]) * np.conj(K[1, 0])))
    p = np.log10(np.maximum([s[1] / s[0], s[2] / s[1], t[1] / t[0], t[2] / t[1], A[0, 1], A[1, 2], A[0, 2]], 1e-30))
    return p, J
def coeffs(eps):
    f = np.exp(rng.uniform(np.log(0.3), np.log(3), 2)); ph = np.exp(2j * np.pi * rng.random(2))
    return np.array([1, f[0] * eps * ph[0], f[1] * eps ** 2 * ph[1]])
def draw(variant):
    y = rng.random((3, 4))
    def shift():
        v = rng.normal(size=4); return rng.uniform(0, 0.1) * v / np.linalg.norm(v)
    sQ, su, sd = shift(), shift(), shift()
    eu, ed = 10 ** rng.uniform(-3, np.log10(0.3), 2)
    cu, cd = coeffs(eu), coeffs(ed)
    pu = np.arange(3); pd = np.arange(3) if variant == "same_order" else rng.permutation(3)
    L = ev(y + sQ)                     # rows centres, cols families
    Yu = L.conj().T @ np.diag(cu[np.argsort(pu)]) @ ev(y + su).conj()
    Yd = L.conj().T @ np.diag(cd[np.argsort(pd)]) @ ev(y + sd).conj()
    return obs(Yu, Yd), (eu, ed)
res = {}
for variant in ["same_order", "independent_order"]:
    P = []; Js = []; best = None; miss_hist = np.zeros(7)
    for _ in range(4000):
        (p, J), e = draw(variant)
        m = np.abs(p - OBS); P.append(np.all(m < 0.5)); Js.append(abs(J)); miss_hist += (m >= 0.5)
        if best is None or m.max() < best[0]: best = (float(m.max()), dict(zip(names, (p - OBS).round(3).tolist())), e)
    P = np.array(P)
    res[variant] = dict(P_all7=float(P.mean()), n=4000, best_max_miss=best[0], best_residuals=best[1],
                        best_eps=[float(best[2][0]), float(best[2][1])], fail_fraction_per_observable=dict(zip(names, (miss_hist / 4000).round(3).tolist())),
                        J_median=float(np.median(Js)))
    print(variant, res[variant], flush=True)
# Their own configuration class: Q shared with up/down Wilson as in their test (shared eps, same order) for reference.
P = []
for _ in range(2000):
    y = rng.random((3, 4)); e = 10 ** rng.uniform(-3, np.log10(0.3)); c = np.array([1, e / 2, e * e / 4])
    v1, v2 = [np.array([1., 2., -1., 1.]) / np.sqrt(7), np.array([2., -1., 1., -1.]) / np.sqrt(7)]
    d = 0.006
    Yu = ev(y + d * v1).conj().T @ np.diag(c) @ ev(y - d * v1).conj(); Yd = ev(y + d * v2).conj().T @ np.diag(c) @ ev(y - d * v2).conj()
    p, J = obs(Yu, Yd); P.append(np.all(np.abs(p - OBS) < 0.5))
res["parallel_as_published_shared_eps"] = dict(P_all7=float(np.mean(P)), n=2000)
print(res["parallel_as_published_shared_eps"])
res["FN_textbook_reference_P"] = 0.20
res["scope"] = ("Evaluation-formula texture of b70f7d2fe s4 with physical Q-sharing; supplied random eps, prefactors, phases, "
                "centres and shifts (fair-null priors, not fits). 0.5 dex windows as Passes 12944-12955.")
Path(__file__).resolve().parents[1].joinpath("data", "toe_pass12956_three_center_fair_null.json").write_text(json.dumps(res, indent=1))
