"""Pass 13106. (a) discrete R symmetries that keep the driving field linear; (b) operator size needed for the tau/bottom shift; (c) theta_12 predictions against separate determinations of V_us."""
import json, math, os
def allowed(M):
    """Z_M^R with matter 1, flavons and Higgs 0, X 2, W 2"""
    n = lambda x: (x - 2) % M == 0
    return dict(XSS=n(2), mass_term_partner=n(2), flavon_only_forbidden=not n(0), X2_forbidden=not n(4), B_and_L_cubic_forbidden=not n(3), QQQL_forbidden=not n(4))
def symmetries(higgs, Mmax=24, universal=True):
    """higgs = number of doublets of each SU(2) (even in supersymmetry).  Twice the anomaly: colour 6 (gluinos; matter fermions neutral), weak 4 - higgs.  universal: equal mod M (Green-Schwarz), else both 0"""
    c, w = 6, 4 - higgs; return [M for M in range(2, Mmax + 1) if all(allowed(M).values()) and ((c - w) % M == 0 if universal else c % M == 0 == w % M)]
def tau(k=.824, stage=.883, ratio=1.53e16 / 4.15e16):
    """M_D multiplied by 1 + z (B-L)^2 = 1 + 4z/9 from two insertions of the adjoint; natural size z ~ (M_X/M_*)^2"""
    return {n: dict(z=(1 / v - 1) * 9 / 4, coefficient=(1 / v - 1) * 9 / 4 / ratio**2) for n, v in (("without stage", k), ("with SU(4) stage", stage))}
def theta():
    err = .00082; pred = dict(two_partner=(.22707 - 1.80 * err, 1.35 * err), singlet=(.22707 - 2.77 * err, 1.36 * err)); vus = dict(fit_input=(math.sin(.22707), .0008), K_l3=(.22308, .00055), K_mu2=(.23131 * .9737, .0005)); o = {}
    for a, (t, e) in pred.items():
        for b, (v, d) in vus.items(): o[a + " / " + b] = (math.sin(t) - v) / math.hypot(e, d)
    return o
if __name__ == "__main__":
    o = dict(green_schwarz={h: symmetries(h) for h in (2, 4, 6)}, without={h: symmetries(h, universal=False) for h in (2, 4, 6)}, Z4=allowed(4), tau=tau(), theta12_pulls=theta())
    for k, v in o.items(): print(k, v)
    json.dump(o, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13106_ideas.json"), "w"), indent=1)
