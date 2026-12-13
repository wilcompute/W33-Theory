"""Pass 12965 (Claude track): line-bundle sums on the flag SU(3)/T^2 that evade the two parallel no-gos.
Parallel fd8bcede5: canonical cyclic-root bundle -> families with distinct T^2 charges -> zero-diagonal symmetric Yukawa, s1 = s2 + s3
(no hierarchy); its c2 = 0 so the E8 bundle is trivial and unwinds (fd8bcede5 s4, 85c9e5b7f s1).
Here: SU(3) line-bundle sums V = L(mu1)+L(mu2)+L(mu3), sum mu = 0 (Dynkin labels (p,q)), E8 -> E6, net 27s = -ind(V) with
ind(p,q) = p q (p+q)/2 (Weyl/BWB with K^(1/2) = O(-rho)).  c2(V) = -(1/2) sum c1(L_i)^2 in H^4(flag) (sum c1 = 0); H^*(flag) =
Z[x1,x2,x3]/(e1,e2,e3), omega1 = x1, omega2 = x1+x2, H^4 basis {x1^2, x1 x2} via x2^2 = -x1^2 - x1 x2.
Search |p|,|q| <= 4 for total index -3 (three net families), classify family distributions, and nonzero c2 (topologically protected
from E8 unwinding: E8 bundles on 6-complexes are classified by the degree-4 class)."""
import json, os, itertools
import numpy as np
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ind = lambda m: sp.Rational(m[0] * m[1] * (m[0] + m[1]), 2)
x1, x2 = sp.symbols("x1 x2")
def c1(m):  # p omega1 + q omega2
    return m[0] * x1 + m[1] * (x1 + x2)
def reduce4(e):
    e = sp.expand(e).subs(x2 ** 2, -x1 ** 2 - x1 * x2)
    e = sp.expand(e)
    return (e.coeff(x1, 2).subs(x2, 0), e.coeff(x1, 1).coeff(x2, 1))
def c2(ms):
    return reduce4(-sp.Rational(1, 2) * sum(c1(m) ** 2 for m in ms))
# canonical cyclic roots in Dynkin labels: alpha1 = (2,-1), alpha2 = (-1,2), -theta = (-1,-1)
canon = [(2, -1), (-1, 2), (-1, -1)]
res = dict(canonical=dict(indices=[int(ind(m)) for m in canon], c2=[str(v) for v in c2(canon)]))
target = [(-1, -2), (0, 2), (1, 0)]
res["one_bundle_three_families"] = dict(weights=target, indices=[int(ind(m)) for m in target], c2=[str(v) for v in c2(target)])
# search
R = range(-4, 5); sols = []
for a in itertools.product(R, repeat=2):
    for b in itertools.product(R, repeat=2):
        c = (-a[0] - b[0], -a[1] - b[1])
        ms = tuple(sorted([a, b, c]))
        idx = [ind(m) for m in ms]
        if sum(idx) != -3: continue
        cc = c2(ms)
        dist = tuple(sorted([int(-i) for i in idx], reverse=True))
        sols.append(dict(weights=ms, families=dist, c2=[str(v) for v in cc], protected=any(v != 0 for v in cc)))
uniq = {s["weights"]: s for s in sols}.values()
summ = {}
for s in uniq:
    k = (s["families"], s["protected"]); summ[str(k)] = summ.get(str(k), 0) + 1
res["search_|p|,|q|<=4"] = dict(n_solutions=len(list(uniq)), by_family_distribution_and_protection=summ)
res["examples_one_bundle_protected"] = [s for s in {s["weights"]: s for s in sols}.values() if s["families"][0] == 3 and s["protected"]][:6]
# parallel sum rule check: symmetric zero-diagonal complex matrices -> s1 = s2 + s3
rng = np.random.default_rng(1); worst = 0
for _ in range(300):
    h = rng.normal(size=3) + 1j * rng.normal(size=3)
    M = np.array([[0, h[2], h[1]], [h[2], 0, h[0]], [h[1], h[0], 0]])
    s = np.linalg.svd(M, compute_uv=False); worst = max(worst, abs(s[0] - s[1] - s[2]))
res["parallel_sum_rule_max_residual"] = worst
# Yukawa channels when all families sit in L(mu1): psi_i psi_j H needs 2 mu1 + mu_H = 0; available 27-weights are mu_i, singlets mu_i - mu_j
m1, m2, m3 = [np.array(m) for m in target]
res["tree_yukawa_allowed"] = bool(any(np.all(2 * m1 + m == 0) for m in (m1, m2, m3)))
res["dim5_yukawa_with_End_singlet"] = [dict(H=f"27(mu{k + 1})", S=f"mu{j + 1}-mu{i + 1}") for k, mh in enumerate((m1, m2, m3))
                                       for i, mi in enumerate((m1, m2, m3)) for j, mj in enumerate((m1, m2, m3))
                                       if i != j and np.all(2 * m1 + mh + (mj - mi) == 0)]
print(json.dumps({k: v for k, v in res.items() if k != "examples_one_bundle_protected"}, indent=1, default=str))
print("examples:", [e["weights"] for e in res["examples_one_bundle_protected"]])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12965_flag_bundles.json"), "w"), indent=1, default=str)
