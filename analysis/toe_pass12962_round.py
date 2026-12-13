"""Pass 12962 (Claude track).
(1) Flag-manifold three families (parallel 5ee4dc8e4) vs SM breaking: SU(3)/T^2 is simply connected, so standard-embedding
    E6 cannot be broken by Wilson lines; a free quotient by Gamma gives chi/(2|Gamma|) generations: list |Gamma| dividing 6.
    Complete 27s (= complete SU(5) multiplets) shift b1,b2,b3 equally, so light 27 matter at mu0 cannot repair the closure's
    alpha_1 mismatch (Pass 12949): checked from the 27 -> SU(5) content.
(2) Belle II coverage of B' vs luminosity (Pass 12911 function) around the 2030 assumption.
(3) Haloscope reach q from coupling: A's g = 0.4-1.7 g_KSVZ log-uniform; DFSZ |E/N - 1.92| = 0.75 vs KSVZ 1.92 -> g_DFSZ = 0.39 g_KSVZ.
    q = P(DFSZ reach) * 1 + P(KSVZ-only reach) * share(g >= 1)."""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
chi = 6
res["flag"] = dict(chi=chi, pi1=0, quotient_generations={g: chi / (2 * g) for g in (1, 2, 3, 6)},
                   verdict="three families only for trivial Gamma; any free quotient enabling Wilson lines gives 1.5, 1 or 0.5 generations")
# beta-function shifts of a 27 decomposed into SU(5): 10 + 5bar + 1 + 5 + 5bar + 1 ; Dynkin indices T(10)=3/2, T(5)=1/2 per SU(5) factor
T = {"10": 1.5, "5": 0.5, "5bar": 0.5, "1": 0.0}
content = ["10", "5bar", "1", "5", "5bar", "1"]
db_SU5 = sum(T[c] for c in content)  # same for SU(3), SU(2), U(1)_GUT since complete SU(5) multiplets
res["27_beta_shift"] = dict(delta_b_each_group_chiral_superfield=db_SU5, equal_for_b1_b2_b3=True,
                            note="complete SU(5) multiplets: differences b_i - b_j unchanged, so unification mismatch at one loop unchanged")
# (2)
rng = np.random.default_rng(12911); n = 2_000_000
acp = 10 ** rng.uniform(-3, 0, n); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), n); r = 10 ** rng.uniform(-1, 0, n)
BRneed = 1.3e-8 / (acp * TR / 60 * r); allowed = BRneed <= 1e-5
cov = lambda reach: float(np.mean(BRneed[allowed] >= reach))
def belle(Lab):
    cs = [cov(3.0e-5 * (0.711 / Lab) ** 0.5 / 2 / g) for g in (1, 3, 10)] + [cov(3.0e-5 * (0.711 / Lab) / 2 / 3)]
    return [min(cs), float(np.mean(cs)), max(cs)]
res["belle_vs_L"] = {f"{L} ab-1": belle(L) for L in (1.0, 1.5, 2.5, 3.5, 5.0)}
# (3)
share_g_ge_1 = math.log(1.7) / math.log(1.7 / 0.4)
qs = {}
for pD in (0.2, 0.35, 0.5):
    for pK in (0.3, 0.5):
        qs[f"P(DFSZ)={pD}, P(KSVZ only)={pK}"] = pD + pK * share_g_ge_1
res["haloscope_q"] = dict(g_DFSZ_over_KSVZ=abs(8 / 3 - 1.92) / 1.92, share_g_ge_KSVZ=share_g_ge_1, q=qs, q_range=[min(qs.values()), max(qs.values())])
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12962_round.json"), "w"), indent=1)
