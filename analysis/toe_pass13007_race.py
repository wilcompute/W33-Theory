"""Pass 13007, part 12.  Profile of gamma in the two 4-number models: chi2 of the five other observables with gamma fixed, and free-gamma prediction."""
from toe_pass13007_stech import *
import toe_pass13007_clean as CL
def vals(r): z = np.linalg.solve(W, r[2:6]); return dict(Vus=math.exp(v[0] + z[0]), Vcb=math.exp(v[1] + z[1]), Vub=math.exp(v[2] + z[2]), gamma=math.degrees(v[3] + z[3]), md_ms=math.exp(-LM[2] - r[0] * SM[2]))
K = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_stech.json")))["4"][0]; X = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_clean_variants.json")))["('u', (1, 1))"][0]; S = np.array(X[2])
MD = {"inverse (this pass)": (lambda y: CL.res(y, S, "u", [1, 1], T0), np.cbrt(X[3])), "E6 seesaw (Stech-Tavartkiladze form)": (lambda y: g(y, K[2], K[1]), np.cbrt(K[3][0]))}; out = {}
cov = np.linalg.inv(W.T @ W); Wn = np.linalg.cholesky(np.linalg.inv(cov[:3, :3])).T
for nm, (f, x) in MD.items():
    def five(y): r = f(y); z = np.linalg.solve(W, r[2:6]); return np.r_[r[:2], Wn @ z[:3]]
    b = least_squares(five, x, x_scale="jac", xtol=1e-14); G0 = vals(f(b.x)); P = []
    for d in np.arange(-6, 6.1, .5): c = least_squares(lambda y: np.r_[five(y), (vals(f(y))["gamma"] - G0["gamma"] - d) / .01], b.x, x_scale="jac"); P.append((G0["gamma"] + d, 2 * least_squares(lambda y: np.r_[five(y), (vals(f(y))["gamma"] - G0["gamma"] - d) / .01], c.x, x_scale="jac").cost))
    P = np.array(P); ok = P[P[:, 1] < 2 * b.cost + 1][:, 0]; q = least_squares(f, x, x_scale="jac"); out[nm] = dict(chi2_all=2 * q.cost, at_best=vals(q.fun), chi2_no_gamma=2 * b.cost, predicted_gamma=G0["gamma"], one_sigma=[ok.min(), ok.max()], rest=G0); print(nm, json.dumps(out[nm], indent=1))
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13007_race.json"), "w"), indent=1)
