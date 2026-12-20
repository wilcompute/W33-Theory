"""Pass 13012, part 1.  Where can the partners U, D, E, N live?  In Higgs Parity they are singlets of SU(2)_L and SU(2)_R with X = (B-L)/2 = electric charge: 2/3, -1/3, -1, 0.
 (a) reading of 13010/13011: partners = doublets of a further SU(2)_C with SU(4), X = (B-L)/2 + T3C (+ T3C' on the mirror side).  Then at the breaking scale V:  1/alpha_X = (2/3)/alpha_3 + n/alpha_C, n = 1 or 2.  Largest V with alpha_C < 1 (or < 4 pi) against the heaviest partner masses x^2 v'/y.
 (b) SO(10) reading: weights of 10, 45, 54, 120, 126, 210 with SU(2)_L x SU(2)_R singlets; B-L charge and class (n mod 2 for an n-index tensor); index and load on the unified coupling."""
import itertools, json, math, os, sys
import numpy as np
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass13005_common import Y
VP = 9e10; GV = dict(g3=.627, g2=.561, gY=.407)
def remainder(x, n=6000, full=False):
    """R = 1/alpha_X - (2/3)/alpha_3 upward from v', only U, D, E, N in the spectrum"""
    M = [(x**2 * VP / Y[k], q) for k, q in zip("uctdsbeml", [2/3] * 3 + [-1/3] * 3 + [-1.] * 3)]; aX = 4 * math.pi * (1 / GV["gY"]**2 - 1 / GV["g2"]**2); a3 = 4 * math.pi / GV["g3"]**2; t = np.linspace(math.log(VP), math.log(1e19), n); h = t[1] - t[0]; out = []
    for s in t:
        out.append((math.exp(s), aX - 2/3 * a3, a3)); on = [q for m, q in M if math.log(m) < s]; b3 = -7 + sum(2/3 for q in on if q > -1); bX = 3 + sum(4/3 * (3 if q > -1 else 1) * q * q for q in on); aX -= bX * h / 2 / math.pi; a3 -= b3 * h / 2 / math.pi
    return np.array(out), max(m for m, _ in M)
W = [np.eye(5, dtype=int)[i] * s for i in range(5) for s in (1, -1)]   # weights of the 10; first three = colour (B-L), last two = SU(2)_L x SU(2)_R
def reps():
    L2 = [a + b for a, b in itertools.combinations(W, 2)]; L3 = [sum(c) for c in itertools.combinations(W, 3)]; L4 = [sum(c) for c in itertools.combinations(W, 4)]; L5 = [sum(c) for c in itertools.combinations(W, 5)]; S2 = [a + b for a, b in itertools.combinations_with_replacement(W, 2)]
    S2.remove  # trace removed by one zero weight
    i = next(k for k, w in enumerate(S2) if not w.any()); S2 = S2[:i] + S2[i + 1:]; return {"10": (W, 1), "45": (L2, 8), "54": (S2, 12), "120": (L3, 28), "126+126bar": (L5, 70), "210": (L4, 56)}
def content(ws):
    """SU(3) x SU(2)_L x SU(2)_R x U(1) singlet-singlet content: highest weights with zero weak weight, by subtraction of characters."""
    C = Counter(tuple(w) for w in ws); out = Counter()
    rts = [(1, -1, 0, 0, 0), (0, 1, -1, 0, 0), (0, 0, 0, 1, -1), (0, 0, 0, 1, 1)]; pos = rts + [(1, 0, -1, 0, 0)]
    def irr(hw):   # product of SU(3) and SU(2)^2 characters
        p, q = hw[0] - hw[1], hw[1] - hw[2]; tot = sum(hw[:3]); col = Counter()
        for a in range(p + q + 1):   # Gelfand-Tsetlin patterns
            pass
        l1, l2, l3 = hw[:3]
        for m1 in range(l2, l1 + 1):
            for m2 in range(l3, l2 + 1):
                for k in range(m2, m1 + 1): col[(k, m1 + m2 - k, tot - m1 - m2)] += 1
        jl, jr = hw[3] - hw[4], hw[3] + hw[4]; weak = [((a + b) // 2, (b - a) // 2) for a in range(-jl, jl + 1, 2) for b in range(-jr, jr + 1, 2)]
        return Counter({(*c, *w): n for c, n in col.items() for w in weak})
    order = np.array([100, 10, 1, 50, 3])
    while C:
        hw = max(C, key=lambda w: (w[0] * 2.01 + w[1] * .01 - w[2] * 2 + (w[3] - w[4]) * 1.7 + (w[3] + w[4]) * 1.3, w)); n = C[hw]; I = irr(hw)
        for k, v in I.items():
            C[k] -= n * v; assert C[k] >= 0, (hw, k)
            if C[k] == 0: del C[k]
        if hw[3] == hw[4] == 0: out[(hw[0] - hw[1], hw[1] - hw[2], round(sum(hw[:3]) / 3, 3))] += n   # (p, q, X with sign convention X = -sum/3 for triplets)
    return out
if __name__ == "__main__":
    O = {"running": [], "reps": {}}
    for x in (.45, .55, .7, 1.):
        r, mx = remainder(x); f = lambda R: float(np.exp(np.interp(-R, -r[:, 1], np.log(r[:, 0])))); O["running"].append(dict(x=x, M_heaviest=mx, V_n2_alpha1=f(2.), V_n2_4pi=f(2 / (4 * math.pi)), V_n1_alpha1=f(1.), V_zero=f(0.)))
        print(f"x {x}: heaviest partner {mx:.1e}; R = 0 at {f(0.):.1e}; alpha_C < 1 needs V < {f(2.):.1e} (two SU(2)), {f(1.):.1e} (one); ratio M/V {mx / f(2.):.1f}, {mx / f(1.):.1f}")
    for k, (w, ind) in reps().items():
        c = content(w); O["reps"][k] = dict(dim=len(w), index=ind, singlets={str(a): b for a, b in c.items()}); print(k, "dim", len(w), "index", ind, "class", {"10": 1, "45": 0, "54": 0, "120": 1, "126+126bar": 1, "210": 0}[k], dict(c))
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13012_embed.json"), "w"), indent=1)
