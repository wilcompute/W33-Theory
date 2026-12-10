r"""Pass 12814c -- hidden-sector gaugino condensation in the explicit three-generation Z3 model.
Hidden gauge factors are the root components with no observable support.  Count hidden-charged chiral matter (untwisted x3,
twisted N0 x1, twisted oscillator x3 per fixed point), compute b = 3 C2(G) - sum T(R) (T(fund/vector) from weight sums),
the condensation scale Lambda = M_s exp(-8 pi^2 / (b g_s^2)) with alpha_str^{-1} from the paper, and m_3/2 ~ Lambda^3/M_P^2.
"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12813_z3orbifold as m
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12813_three_gen.json")))
V = np.array(d["V"]); a1 = np.array(d["a1"]); a3 = np.array(d["a3"]); z = np.zeros(16)
g, u, tw = m.spectrum(V, (a1, a3, z))
comps = m.components(g)
hidden = [c for c in comps if np.linalg.norm(c[:, :8]) < 1e-6]
obs = [c for c in comps if np.linalg.norm(c[:, 8:]) < 1e-6]
res = dict(observable=[len(c) for c in obs], hidden=[len(c) for c in hidden])
weights = [(w, 3) for w in u]
for n, (s0, s1) in tw.items():
    weights += [(w, 1) for w in s0] + [(w, 3) for w in s1]
Mred = 2.435e18; inv_a_str = 47.25; g2 = 4 * np.pi / inv_a_str; Ms = 10 ** 17.43
out = []
for c in hidden:
    nroots = len(c); rank = np.linalg.matrix_rank(c)
    # Dynkin index via T(R) = sum_w (w.alpha)^2 / 2 for a fixed root alpha (normalised so T(adj) = h^vee)
    alpha = c[0]
    Tadj = sum((r @ alpha) ** 2 for r in c) / 4          # = 2 h^vee/2 ... normalise below
    Tmat = sum(mult * (w @ alpha) ** 2 for w, mult in weights) / 4
    # for SU(N): sum over adjoint roots (r.alpha)^2 = 4N -> Tadj = N = h^vee; same normalisation for matter
    b = 3 * Tadj - Tmat
    Lam = Ms * np.exp(-8 * np.pi ** 2 / (b * g2)) if b > 0 else 0.0
    out.append(dict(roots=nroots, rank=int(rank), h_dual=float(Tadj), T_matter=float(Tmat), b=float(b),
                    log10_Lambda=float(np.log10(Lam)) if Lam > 0 else None,
                    log10_m32=float(np.log10(Lam ** 3 / Mred ** 2)) if Lam > 0 else None))
res["hidden_factors"] = out
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12814_hidden.json"), "w"), indent=1)
