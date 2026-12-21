"""Pass 13047.
(1) Orientifold charge balance on the hexagonal base: fixed points of the 180-degree rotation on the hexagonal base (4) and on a second
    hexagonal torus (u,v) (4), times the interval point: 16 covering sheets of charge -q/2 each, as in arXiv:2612.30255 eq. (2.26).
    Gauss law -16 q - q N c0 / 2 = 0 gives N c0 = -32; integer c0 for N = 4k with k | 8.
(2) Landau-overlap hierarchies: values |psi_j(0)| of the lowest Landau level of flux M on the hexagonal torus (couplings to a field at
    a point).  Their log steps grow like (2j+1): ratios 1 : 3 : 5.  The fitted S hierarchy has equal log steps (6.27, 6.09).  Test M = 3,
    9, 12, 27 (phases chosen rotation covariant).
(3) Wall characters as the second momentum: on a bifundamental (3,3b) the wall Wilson lines (D x Db, S x Sb) give all nine Z3^2
    characters; the 180-degree rotation acts on the wall's u, v as J in each factor, sending (a,b) -> (-a,-b).  Count fixed characters
    and pairs.
(4) Mass of the shape modulus: m_tau^2 = 4 (Im tau)^2 V''/M_Pl^2 with V'' ~ kappa N_eff M_c^4, an order-of-magnitude estimate."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
O["charge_balance"] = {f"N={N}": dict(c0=-32 / N, integer=(-32 / N).is_integer()) for N in (4, 8, 12, 16, 32)}
print("(1) N c0 = -32:", {k: v["c0"] for k, v in O["charge_balance"].items()})
w = np.exp(2j * np.pi / 3)
def vec(x, y, N, a1, at, K_=10):
    out = []
    for a in range(N):
        s = 0
        for k in range(-K_, K_ + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * w * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
G = 96; xs = (np.arange(G) + .5) / G; Xg, Yg = np.meshgrid(xs, xs, indexing="ij")
res = {}
for M, ph in [(3, (.5, .5)), (9, (.5, .5)), (12, (0, 0)), (27, (.5, .5))]:
    P = vec(Xg, Yg, M, *ph); nrm = np.sqrt(np.real(np.einsum("aij,aij->a", P, P.conj())) / G ** 2)
    val = np.abs(vec(0.0, 0.0, M, *ph)) / nrm
    lv = sorted(set(np.round(np.log(val[val > 1e-300]), 6)), reverse=True)
    steps = [lv[i] - lv[i + 1] for i in range(min(3, len(lv) - 1))]
    res[M] = dict(distinct_levels=len(lv), log_steps=steps, step_ratio=steps[1] / steps[0] if len(steps) > 1 else None)
    print(f"(2) flux {M:2d}: {len(lv)} distinct |psi_j(0)|; first log steps {np.round(steps, 3)}; ratio {res[M]['step_ratio']}")
S = [1.75e17, 3.3e14, 7.5e11]; sst = [math.log(S[0] / S[1]), math.log(S[1] / S[2])]
O["overlap_hierarchy"] = dict(results=res, S_log_steps=sst, S_step_ratio=sst[1] / sst[0])
print(f"(2) fitted S: log steps {np.round(sst, 3)}, ratio {sst[1]/sst[0]:.3f}")
# (3) characters and the 180-degree pairing
chars = [(a, b) for a in range(3) for b in range(3)]
fixed = [c for c in chars if ((-c[0]) % 3, (-c[1]) % 3) == c]
O["wall_characters"] = dict(total=9, fixed=fixed, pairs=(9 - len(fixed)) // 2)
print(f"(3) Z3^2 characters on a bifundamental: fixed by (a,b)->(-a,-b): {fixed}; pairs: {(9 - len(fixed)) // 2}")
# (4) modulus mass estimate
Mpl = 2.4e18; out = {}
for Mc in (1e16, 1e17, 1e18):
    for kappa_N in (0.01, 1.0):
        m = math.sqrt(4 * (math.sqrt(3) / 2) ** 2 * kappa_N) * Mc ** 2 / Mpl; out[f"Mc={Mc:.0e},kN={kappa_N}"] = m
O["modulus_mass_GeV"] = out
print("(4) shape-modulus mass estimates (GeV):", {k: f"{v:.1e}" for k, v in out.items()})
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13047.json"), "w"), indent=1, default=str)
