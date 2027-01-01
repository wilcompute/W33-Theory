"""Pass 13202 E: charm from loops AND the proton limit, from the same random partners.  class N: only the top has a tree mass in the up table, and the proton coupling needs two heavy doublets Q3 Q3.
 charm: gluino loop, needs mixing of partners both on the Q side (strength etaQ) and on the u side (etau).   proton: each Q3 that sits on a partner line can turn into a light doublet with the same Q mixing;  one or both lines;  otherwise the quark mixing .042 or .0086.
 effective coupling = kappa * ( both lines + .042 * one line + 3.6e-4 ),  lines weighted with the wino loop.   the limit 1e-7 / M_P at 1 TeV is the one of pass 13199."""
import json
import numpy as np
import toe_pass13199_loops as O
import toe_pass13199_rate as R
def draw(r, n, eQ, eu, spread, at=1.5, wino=None):
    (U, a), (V, b) = O.partners(r, n, eQ, spread), O.partners(r, n, eu, spread); mg = np.exp(.5 * r.normal(size=n)); A = at * r.uniform(-1, 1, n); K = 2 * O.AS / 3 / np.pi; f = (mg * A)[:, None, None] * O.I(a[:, :, None], b[:, None, :], (mg ** 2)[:, None, None]); D = K * np.einsum("nik,nk,nkl,nl,njl->nij", U, U[:, 2].conj(), f, V[:, 2], V.conj()); D[:, 2, 2] += 1; s = np.linalg.svd(D, compute_uv=False); charm = s[:, 1] / s[:, 0] * O.M3["up"]; up = s[:, 2] / s[:, 0] * O.M3["up"]
    mw = mg if wino is None else np.full(n, wino); J = O.I(a[:, :, None], a[:, None, :], (mw ** 2)[:, None, None]); x = U * U[:, 2:3].conj(); two = np.abs(np.einsum("nk,nl,nkl->n", x[:, 1], x[:, 0], J)); two = np.maximum(two, np.abs(np.einsum("nk,nl,nkl->n", x[:, 1], x[:, 1], J))); one = np.abs(np.einsum("nk,nl,nkl->n", x[:, 1], x[:, 2], J)); none = np.einsum("nk,nl,nkl->n", x[:, 2], x[:, 2], J).real
    return charm, up, (two + .042 * one + .042 * .0086 * none) * mw      # loop size in 1 / partner mass; .5 for equal masses
def mass(loop, kappa): return 1e3 * kappa * loop / .5 / (1e-7 * R.M / R.MP)   # GeV, all masses scale together
if __name__ == "__main__":
    o = []
    for sp in (.5, 1.5, 2.5):
        for eQ in (0., .05, .1, .2, .4, .8):
            c, u, L = draw(np.random.default_rng(7), 40000, eQ, 1.2, sp); ok = abs(np.log10(c / .5)) < np.log10(3); _, _, Lw = draw(np.random.default_rng(7), 40000, eQ, 1.2, sp, wino=.01); q = lambda v: np.percentile(mass(v, .1), [10, 50]).tolist() if len(v) > 20 else None
            o.append(dict(spread=sp, mixing_Q=eQ, charm_median=float(np.median(c)), charm_ok=float(ok.mean()), up_median_when_ok=float(np.median(u[ok])) if ok.any() else None, mass_all=q(L), mass_when_charm_ok=q(L[ok]), mass_when_charm_ok_light_wino=q(Lw[ok]))); x = o[-1]; print(sp, eQ, "charm %.1e ok %.3f" % (x["charm_median"], x["charm_ok"]), "M(k=.1) all", x["mass_all"] and "%.0e" % x["mass_all"][1], "charm ok", x["mass_when_charm_ok"] and "%.0e %.0e" % tuple(x["mass_when_charm_ok"]), "wino/100", x["mass_when_charm_ok_light_wino"] and "%.0e %.0e" % tuple(x["mass_when_charm_ok_light_wino"]), flush=True)
    json.dump(o, open("../data/toe_pass13202_joint.json", "w"), indent=1)
