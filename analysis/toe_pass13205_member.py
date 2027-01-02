"""Pass 13205 L: the best single member, measured with the better ruler (lengths on its own space), and its proton strength and health."""
import json, sys, glob
import numpy as np
import toe_pass13205_ruler as G
import toe_pass13205_evolve as V
Q, Z = G.Q, G.Z
def second(u, g, n=800):
    keep, km = Z.M, Q.mass; r2 = np.random.default_rng(4)
    class P(G.N):
        def __init__(s, F, r, scale=None): super().__init__(F, r, scale); z, w, _ = G.points(s.p, n, r2); s.gram = G.Gram(z, w)
    Z.M = P; Q.mass = lambda s, c: (float("nan"), 0)
    try: return V.one(u, g)
    finally: Z.M, Q.mass = keep, km
if __name__ == "__main__":
    import toe_pass13205_proton as R, toe_pass13205_limit as L
    b = json.load(open(sys.argv[1])); b = b[0] if isinstance(b, list) else b; u, g = np.array(b["power"]), np.array(b["dice"]); K = list(V.H.ALL) + ["Vtb"]
    a, c = V.one(u, g), second(u, g); print("stand-in", {k: "%.2g" % a[k] for k in K}, "worst %.2f" % 10 ** V.worst(a)); print("on space", {k: "%.2g" % c[k] for k in K}, "worst %.2f" % 10 ** V.worst(c))
    L.prep(); member = Q.member
    def fixed(w, seed):
        Z.null = V.steady
        try: return Z.M({m: g[i] * x for i, (m, x) in enumerate(zip(Q.FIX + Q.OPT, 10 ** u))}, V.Dice(g[7:])), np.random.default_rng(1)
        finally: Z.null = V.NULL
    Q.member = fixed; p = R.strength(10 ** u, -1); h = L.health(10 ** u, -1); Q.member = member; print("proton R %.2g" % p["R_utTauS"], "health", h)
    json.dump(dict(standin={k: a[k] for k in K + ["colour", "doublet"]}, onspace={k: c[k] for k in K}, worst=[10 ** V.worst(a), 10 ** V.worst(c)], proton=p["R_utTauS"], health=h), open("../data/toe_pass13205_member.json", "w"), indent=1)
