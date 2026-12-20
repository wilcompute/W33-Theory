"""Pass 13011, part 9.  delta_CP allowed by a real neutrino matrix with the charged-lepton mixing of the high-scale fit (both signs of mu_e, theta_23 = 0.45, 0.48, 0.56), and the limit on an asymmetry from nu_R decay."""
from toe_pass13011_hyper import *
from toe_pass13005_common import ddelta
def Ue(o): y, sg = np.array(o["y"]), o["sg"]; m = np.exp(y[:3]); w, U = np.linalg.eigh(herm(3 * m * np.array([1, *sg]) + sh(y[8]) * m[0], sh(y[4:7]) * m[0])); return U[:, np.argsort(1 / abs(w))]
def deltas(U, s23, n=150):
    rng = np.random.default_rng(3); t = np.array([.3039, .0224, s23]); S = set()
    for _ in range(n):
        P = np.diag(rng.choice([1, -1], 3)); b = least_squares(lambda a: (ang(U.conj().T @ P @ rot(a)) - t) / [.0055, .00055, .015], rng.uniform(-math.pi, math.pi, 3), method="lm")
        if b.cost < 1e-6: S.add(round(dl(U.conj().T @ P @ rot(b.x))) % 360)
    return sorted(S)
def eps_max(M1=1.4e7, m3=.0505e-9, v=174.): return 3 * M1 * m3 / (16 * math.pi * v**2)
if __name__ == "__main__":
    O = [o for o in json.load(open(os.path.join(ROOT, "data", "toe_pass13011_hyper.json"))) if o["r0"] == .5 and o["xu"] == .55 and o["prior"] == .1]; R = {}
    for o in O:
        for s in (.45, .48, .56): d = deltas(Ue(o), s); R[f"{o['L']:.0e},{s}"] = {k: ddelta(k) for k in d}; print(f"L {o['L']:.0e} sin2th23 {s}", {k: round(ddelta(k), 1) for k in d})
    print("nu_R decay: largest CP asymmetry", eps_max()); R["eps_max_nuR"] = eps_max(); json.dump(R, open(os.path.join(ROOT, "data", "toe_pass13011_delta.json"), "w"), indent=1)
