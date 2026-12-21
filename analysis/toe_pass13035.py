"""Pass 13035.
(a) Which flat Z_N Wilson lines on the hexagonal torus are invariant under the 120-degree rotation?  A character chi(m,n) = exp(2 pi i
    (a m + b n)/N) on lattice vectors m + n omega; the rotation maps (m,n) -> (-n, m-n).  List invariant (a,b) for N = 2, 3, 4, 6.
    Consequence: the Z2 line exp(2 pi i T3L) that splits D from Delta (Passes 13026-28) cannot be rotation invariant, while the Z3 B-L line
    can (along (1,1)).
(b) Shape dependence of the Casimir sum for the rotation-invariant Z3 character: E_chi(tau) with chi = omega^(m+n) on twisted fields.
    Is omega a minimum or maximum?  (Charged fields under the flux have tau-independent Landau levels and do not enter.)"""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
def invariant(N):
    out = []
    for a in range(N):
        for b in range(N):
            if all((a * m + b * n - (a * (-n) + b * (m - n))) % N == 0 for m in range(N) for n in range(N)): out.append((a, b))
    return out
O["rotation_invariant_characters"] = {N: invariant(N) for N in (2, 3, 4, 6)}
print("(a)", O["rotation_invariant_characters"])
def E(tau, a, b, N, s=3, R=40):
    m, n = np.meshgrid(np.arange(-R, R + 1), np.arange(-R, R + 1), indexing="ij"); z = m + n * tau; mask = (m != 0) | (n != 0)
    w = np.exp(2j * np.pi * (a * m + b * n) / N).real
    return float(np.sum(w[mask] * tau.imag ** s / np.abs(z[mask]) ** (2 * s)))
w = np.exp(2j * np.pi / 3); hexa = -np.conj(w)       # 0.5 + 0.866i, equivalent to omega
grid = [complex(x, y) for x in np.linspace(0.3, .7, 21) for y in np.linspace(.75, 1.05, 31)]
res = {}
for name, (a, b, N) in {"periodic": (0, 0, 1), "Z3 (1,1)": (1, 1, 3), "Z2 (1,0)": (1, 0, 2)}.items():
    vals = [E(t, a, b, N) for t in grid]; e0 = E(hexa, a, b, N)
    res[name] = dict(E_hex=e0, local_min=bool(e0 <= min(vals) + 1e-9), local_max=bool(e0 >= max(vals) - 1e-9), grid_range=[min(vals), max(vals)])
    print(f"(b) {name:9s} E(hex) = {e0:.6f}  neighbourhood range [{min(vals):.6f}, {max(vals):.6f}]  min? {res[name]['local_min']}  max? {res[name]['local_max']}")
O["casimir_local"] = res
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13035.json"), "w"), indent=1, default=str)
# local test on a small circle around tau = omega itself (the character condition was derived in the basis (1, omega))
loc = {}
for name, (a, b, N) in {"periodic": (0, 0, 1), "Z3 (1,1)": (1, 1, 3), "Z3 (2,2)": (2, 2, 3), "Z2 (1,0)": (1, 0, 2)}.items():
    e0 = E(w, a, b, N); ring = [E(w + 0.005 * np.exp(1j * t), a, b, N) - e0 for t in np.linspace(0, 2 * np.pi, 24, endpoint=False)]
    loc[name] = dict(min_delta=min(ring), max_delta=max(ring), kind="minimum" if min(ring) > 0 else "maximum" if max(ring) < 0 else "not an extremum")
    print(f"(b') {name:9s} ring deltas [{min(ring):+.2e}, {max(ring):+.2e}] -> {loc[name]['kind']}")
O["casimir_ring"] = loc
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13035.json"), "w"), indent=1, default=str)
