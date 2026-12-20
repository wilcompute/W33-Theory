"""Pass 13014, part 8.  How surprising is m_mu/m_e?  The quark fit fixes A and S; a lepton form (c, kind) gives one number ln(m_mu/m_e) at v'.  Windows of +-tol around every form, in a uniform prior of +-1.5 and +-1 around the data."""
import json, math, os
import numpy as np
from toe_pass13014_zero import lam, EM, Y
from toe_pass13014_pmns import quarkfit, sh
if __name__ == "__main__":
    c2, S, x, _ = quarkfit(1.13, (1, 1)); A = sh(x[1:4]); f = lambda c, k, s=1.: (lambda l: math.log(l[0] / l[1]))(lam(S, A * np.array([-1, 1, 1]), c, s, k)); O = {}
    cs = (1/3, .5, 2/3, 1, 1.5, 2, 2.5, 3, 3.5, 4); v = {(c, s): f(c, "sym", s) for c in cs for s in (1.,)}; ext = {(c, s): f(c, "sym", s) for c in cs for s in (1/3, .5, 1., 1.5, 2., 3.)}; print("needed %.3f" % EM, {k: round(q, 2) for k, q in v.items()})
    g = math.exp(Y["s"] * 0) and math.log(9 * Y["s"] / Y["d"]); print("plain factor-3 rule 9 m_s/m_d: ln = %.3f, off by %.0f%%" % (g, 100 * (math.exp(g - EM) - 1)), "; this form: %.3f, off by %.1f%%" % (v[3, 1.], 100 * (math.exp(v[3, 1.] - EM) - 1)))
    tol = max(abs(v[3, 1.] - EM), .015); t = np.linspace(EM - 1.5, EM + 1.5, 30001); cov = lambda d: float(np.mean(np.min([abs(t - q) for q in d], 0) < tol)); O = dict(tol=tol, only3=cov([v[3, 1.]]), any_c=cov(list(v.values())), any_c_s=cov(list(ext.values())), rule=g, pred=v[3, 1.], needed=EM); print("tolerance", round(tol, 3), "chance: c = 3 only %.3f, any of 10 c %.3f, any c and strength %.3f" % (O["only3"], O["any_c"], O["any_c_s"])); json.dump(O, open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass13014_chance.json"), "w"), indent=1)
