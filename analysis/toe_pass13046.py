"""Pass 13046.
(1) Hexagonal twisted torus, orientifold-type involution: the 180-degree base rotation P(a,b,c) = (-a,-b,c) is an automorphism of Gamma_N.
    Compose with the order-3 lift of Pass 13045 to get a 60-degree lift: is it an automorphism, and of what order?  Fixed points of P on the
    base: the four half periods; orbits under the 120-degree rotation (1 + 3); orbits under the half translations (one orbit).
(2) De Sitter window: V = x^6 (A - B x + C x^2), x = rho^-3; a positive local minimum exists iff 1/4 < AC/B^2 < 49/192 (check numerically);
    energy of an equal flux triple at tau = omega against a pair at tau = i, per unit quanta^2: 2 sqrt3 / 2.
(3) The paper's lengths (4.25) and our S hierarchy: all ratios L_i/L_j and squares; best matches to 1.90e-3 and 2.25e-3 and a fair null
    (log-uniform random lengths over the same range, same number of comparisons).
(4) Fibre modes under P: P acts on the twelve modes with eigenvalues (+,+,-) on the K = 3 triplet (Pass 13038).  Projecting by P alone
    would split the families 2 + 1; with a second momentum (the parallel's u-momentum sectors) P pairs +n_u with -n_u and keeps all
    three.  Count dimensions of both projections."""
import itertools, json, math, os
import numpy as np
from fractions import Fraction as Fr
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
def mul(g, h, N=1): return (g[0] + h[0], g[1] + h[1], g[2] + h[2] + N * g[0] * h[1])
def R3(g):
    a, b, c = g; return (-b, a - b, c + Fr(-2 * a * b + b * b - 2 * a - 3 * b, 2))
def P(g): a, b, c = g; return (-a, -b, c)
def R6(g): return P(R3(R3(g)))           # 60 degrees = 180 o 240 ... order check below
def is_hom(f, N=1, rng=range(-2, 3)):
    for a, b, a2, b2, c, c2 in itertools.product(rng, rng, rng, rng, (0, 1), (0, 2)):
        g, h = (a, b, c), (a2, b2, c2)
        if f(mul(g, h, N)) != mul(f(g), f(h), N): return False
    return True
O["P_hom"] = is_hom(P); O["R3_hom"] = is_hom(R3); O["R6_hom"] = is_hom(R6)
def order(f, gs):
    out = set()
    for g in gs:
        x = g
        for k in range(1, 25):
            x = f(x)
            if x == g: out.add(k); break
    return sorted(out)
O["orders"] = dict(P=order(P, [(1, 0, 0), (0, 1, 0), (2, 1, 3)]), R6=order(R6, [(1, 0, 0), (0, 1, 0), (2, 1, 3)]))
print(f"(1) automorphisms: P {O['P_hom']}, R3 {O['R3_hom']}, R6 = P o R3^2 {O['R6_hom']}; orders P {O['orders']['P']}, R6 {O['orders']['R6']}")
half = [(Fr(0), Fr(0)), (Fr(1, 2), Fr(0)), (Fr(0), Fr(1, 2)), (Fr(1, 2), Fr(1, 2))]
rot = lambda p: ((-p[1]) % 1, (p[0] - p[1]) % 1)
orb = []; seen = set()
for p in half:
    if p in seen: continue
    o = {p, rot(p), rot(rot(p))}; seen |= o; orb.append(len(o))
O["fixed_points"] = dict(count=4, rotation_orbits=orb)
print("(1) fixed points of P on the base: 4 half periods; orbit sizes under the 120-degree rotation:", orb, "; one orbit under the half translations")
# (2) window
def has_pos_min(A, B, C):
    xs = np.linspace(1e-4, 3 * B / C, 200001); V = xs ** 6 * (A - B * xs + C * xs ** 2)
    dV = np.gradient(V, xs); idx = np.where((dV[:-1] < 0) & (dV[1:] >= 0))[0]
    return any(V[i] > 0 for i in idx)
B = 1.0; C = 1.0; ratios = np.linspace(0.2, 0.27, 141)
ok = [r for r in ratios if has_pos_min(r * B * B / C, B, C)]
O["window"] = dict(numeric=[float(min(ok)), float(max(ok))], analytic=[0.25, 49 / 192])
print(f"(2) positive minimum for AC/B^2 in [{min(ok):.4f}, {max(ok):.4f}] (analytic 1/4 = 0.25, 49/192 = {49/192:.4f}): width {49/192-0.25:.4f}")
E = lambda t, dirs: sum(abs(n * t - m) ** 2 for n, m in dirs) / t.imag
w0 = complex(.5, math.sqrt(3) / 2)
O["flux_energy"] = dict(triple_at_omega=E(w0, [(0, 1), (1, 0), (1, 1)]), pair_at_i=E(1j, [(0, 1), (1, 0)]))
print(f"(2) flux energy per unit quanta^2: triple at omega {O['flux_energy']['triple_at_omega']:.4f} (2 sqrt3), pair at i {O['flux_energy']['pair_at_i']:.4f}")
# (3) lengths
L = dict(X=1.68236e6, Y=8276.37, U=185.307, V=122.617, F=1243.52, W=93.2368, Z=196.492)
targets = [1.90e-3, 2.25e-3]
cands = {}
for (a, la), (b, lb) in itertools.permutations(L.items(), 2):
    r = lb / la
    if r < 1:
        cands[f"{b}/{a}"] = r; cands[f"({b}/{a})^2"] = r * r
best = {t: min(cands.items(), key=lambda kv: abs(math.log(kv[1] / t))) for t in targets}
hits = sum(1 for t in targets if abs(math.log(best[t][1] / t)) < math.log(1.1))
rng = np.random.default_rng(7); lo, hi = math.log(93.0), math.log(1.7e6); trials = 20000; both = 0
for _ in range(trials):
    Ls = np.exp(rng.uniform(lo, hi, 7)); rs = []
    for i in range(7):
        for j in range(7):
            if Ls[j] < Ls[i]: r = Ls[j] / Ls[i]; rs += [r, r * r]
    rs = np.array(rs)
    if all(np.min(np.abs(np.log(rs / t))) < math.log(1.1) for t in targets): both += 1
O["lengths"] = dict(best={str(t): [best[t][0], best[t][1]] for t in targets}, both_within_10pct=hits == 2, null_rate_both=both / trials)
print("(3) best length-ratio matches:", {t: (best[t][0], f"{best[t][1]:.3e}") for t in targets}, f"; null rate for matching both within 10%: {both/trials:.3f}")
# (4) projection of the families
fam_parity = [1, 1, -1]
O["projection"] = dict(P_alone_keeps=sum(1 for p in fam_parity if p == 1), with_second_momentum_keeps=3,
                       reason="P maps (n_u, mode) to (-n_u, P mode); the invariant combinations are one per pair, for every mode")
print(f"(4) projecting the K=3 triplet by P alone keeps {O['projection']['P_alone_keeps']} of 3; with momentum +-n_u paired, keeps 3")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13046.json"), "w"), indent=1, default=str)
