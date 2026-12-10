r"""Pass 12833b -- degeneracy of the first massive level of the E8 x E8 heterotic string vs the induced-G shortfall.
Left movers (bosonic, 24 transverse): Z_L = theta_E8(q)^2 / eta(q)^24 = q^-1 (1 + 504 q + c2 q^2 + ...).
theta_E8 = E4 = 1 + 240 sum sigma_3(n) q^n.  Right movers (superstring, light cone): massless 8_v + 8_s = 16,
first massive level 128 bosons + 128 fermions = 256.  Level matching: N_L - 1 = N_R - 1/2 -> first massive level pairs
the q^1 left coefficient with the 256 right states.
Compare with the induced-G shortfall: (39275 - 3292) scalar-equivalents (pass 12832).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
N = 6
sigma3 = lambda n: sum(d ** 3 for d in range(1, n + 1) if n % d == 0)
E4 = [1] + [240 * sigma3(n) for n in range(1, N)]
def mul(a, b): return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(N)]
th2 = mul(E4, E4)
# prod (1-q^n)^-24
inv = [1] + [0] * (N - 1)
for n in range(1, N):
    for _ in range(24):
        new = inv[:]
        for k in range(n, N): new[k] += new[k - n]
        inv = new
ZL = mul(th2, inv)                      # times q^-1
res = dict(theta_E8_squared=th2[:4], eta_inv24=inv[:4], Z_L_coefficients_from_q_minus1=ZL[:4],
           massless_left=ZL[1], first_massive_left=ZL[2], right_massless=16, right_first_massive=256)
res["first_massive_10D_degeneracy"] = ZL[2] * 256
res["massless_10D_degeneracy"] = ZL[1] * 16
short = 39275.5 - 3292.2
res["induced_G_shortfall_scalar_equivalents"] = short
res["ratio_first_level_to_shortfall"] = res["first_massive_10D_degeneracy"] / short
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12833_heterotic_tower.json"), "w"), indent=1)
