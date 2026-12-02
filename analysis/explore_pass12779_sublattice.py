r"""Pass 12779 (2): the static 3-sublattice realisation of Z3 caging.  Each vertex v sits in X-stabilizer sector kappa_v = c(v) k with the
3-colouring c(x, y) = x + y (mod 3) of the triangular vertex lattice; conjugating by Z^{kappa_v} turns this into link-drive phase patterns
(c(w) - c(u)) k = +k on (1,0) and (0,1) bonds and 2k = -k on (1,1) bonds, so every bond is caged (|C_J(-k)| = |C_J(k)|) but the effective
coupling is J e^{+i phi} on two bond directions and J e^{-i phi} on the third: flux 3 phi per triangle instead of phi.  (Checked: the
colouring is consistent on L x L tori only for L = 0 mod 3, so tori 3x3, 3x6.)  Nine-sector spread on the 3x3 torus vs phi and g/J for the
sublattice pattern, compared with the uniform pattern.
usage: py -3 analysis/explore_pass12779_sublattice.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12775_potts.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12775_potts.py"), "__name__": "p"}; exec(src, G)
edges, e0, SECT = G["edges"], G["e0"], G["SECT"]


def diags(Lx, Ly, phis):
    V = Lx * Ly; E = edges(Lx, Ly); dim = 3 ** V; idx = np.arange(dim)
    dig = lambda a: ((idx // 3 ** (V - 1 - a)) % 3)
    out = {q: np.zeros(dim) for q in SECT}
    for j, (u, w_, s1, s2) in enumerate(E):
        base = (dig(w_) - dig(u)) % 3; ph = phis[j % 3]
        for q in SECT:
            out[q] += np.cos(2 * np.pi * ((base + q[0] * s1 + q[1] * s2) % 3) / 3 + ph)
    return V, out


def colouring_ok(Lx, Ly):
    c = lambda x, y: (x + y) % 3
    return all(c((x + 1) % Lx, y) == (c(x, y) + 1) % 3 and c(x, (y + 1) % Ly) == (c(x, y) + 1) % 3 for x in range(Lx) for y in range(Ly))


res = []
print("3-colouring consistent: 3x3", colouring_ok(3, 3), " 3x4", colouring_ok(3, 4), " 6x6", colouring_ok(6, 6), flush=True)
for pf in (0.0, -0.4, -0.64, -1.0, -1.24):
    phi = pf * 2 * np.pi / 3
    for lab, phis in (("uniform", (phi, phi, phi)), ("sublattice", (phi, phi, -phi))):
        V, D = diags(3, 3, phis)
        for x in (2.65, 5.0, 20.0, 50.0):
            Es = sorted(e0(V, D[q], 1.0, x) for q in SECT)
            res.append(dict(pattern=lab, phi_over_2pi3=pf, g_over_J=x, sector_spread=Es[-1] - Es[0]))
            print(f"3x3 {lab:10s} phi={pf:+.2f} g/J={x}: spread {Es[-1]-Es[0]:.4f} J", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12779_sublattice.json"), "w"), indent=1)
