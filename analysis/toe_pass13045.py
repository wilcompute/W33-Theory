"""Pass 13045.
(1) Hexagonal twisted torus.  The lattice Heisenberg group Gamma_N = {(a,b,c)} with (a,b,c)(a',b',c') = (a+a', b+b', c+c'+N a b').
    (i)  Half-period translations: for even N, (1/2,0,0) and (0,1/2,0) generate, with Gamma_N, the group Gamma_{N/4} on the half lattice
         (rescale a, b by 2): the twist-N nilmanifold over Lambda is a fourfold cover of the twist-N/4 one over Lambda/2.  Check N = 4 -> 1.
    (ii) Rotation lift: R(a,b) = (-b, a-b) lifts to an automorphism (a,b,c) -> (R(a,b), c + q(a,b)) with integer q; find q and check the
         homomorphism property and the order of the lift on a sample.
(2) E6 content: positivity (j.j > 0, j.a < 0, j.b > 0) for the passing (n27, n78) of Pass 13044.
(3) Odd link on a hexagonal versus rectangular base: the parallel track's harmonic ceiling exp[-pi (p^2 Y/X + q^2 X/Y)/24] at X/Y = 203.27
    and at X/Y = 1 for the first odd harmonic, and our measured singular value 0.889 (Pass 13038).
(4) Robustness of 3 + 9: the K = 3 / -1 split is the E[2] character; check that the OM5 positions x, y in {1/4, 3/4} are permuted by the
    half-period translations, so a warp profile sourced by them commutes with E[2].
(5) K4: the factor-3 operator is the adjacency of K4 (Pass 13027); the parallel's crystal Laplacian at zero momentum is 3 - A(K4) with
    eigenvalues 0, 4, 4, 4: the acoustic branch is the K = +3 sector and the optical branches the K = -1 sector."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
from fractions import Fraction as Fr
def mul(g, h, N): return (g[0] + h[0], g[1] + h[1], g[2] + h[2] + N * g[0] * h[1])
# (1i) half translations in Gamma_4: elements with a, b in (1/2)Z; product law with N = 4 gives c-increments 4 * a * b' in (1/4)Z ... rescale
N = 4
def mul_half(g, h):   # a, b half-integers: write a = A/2, b = B/2; c increments N a b' = N A B'/4
    return (g[0] + h[0], g[1] + h[1], g[2] + h[2] + Fr(N) * g[0] * h[1])
u = (Fr(1, 2), Fr(0), Fr(0)); v = (Fr(0), Fr(1, 2), Fr(0))
def inv(g): return (-g[0], -g[1], -g[2] + Fr(N) * g[0] * g[1])
comm = mul_half(mul_half(u, v), mul_half(inv(u), inv(v)))
O["half_commutator_c"] = str(comm[2])
print(f"(1i) [u, v] for half translations in Gamma_4: c = {comm[2]} -> rescaled lattice (A, B) = 2(a, b) has twist N/4 = {Fr(N, 4)}")
# (1ii) rotation lift: find integer q with phi(g h) = phi(g) phi(h) for phi(a,b,c) = (R(a,b), c + q(a,b)), q quadratic + linear
R = np.array([[0, -1], [1, -1]])
def Rv(a, b): r = R @ np.array([a, b]); return int(r[0]), int(r[1])
sols = []
for q11, q12, q22, l1, l2 in itertools.product(range(-3, 4), repeat=5):
    def q(a, b): return Fr(q11 * a * a + q12 * a * b + q22 * b * b + l1 * a + l2 * b, 2)
    ok = True
    for a, b, a2, b2 in itertools.product(range(-2, 3), repeat=4):
        g, h = (a, b, 0), (a2, b2, 0); gh = mul(g, h, 1)
        lhs = (*Rv(gh[0], gh[1]), gh[2] + q(gh[0], gh[1]))
        p1 = (*Rv(a, b), q(a, b)); p2 = (*Rv(a2, b2), q(a2, b2)); rhs = mul(p1, p2, 1)
        if lhs != rhs or q(a, b).denominator != 1: ok = False; break
    if ok: sols.append((q11, q12, q22, l1, l2)); break
print("(1ii) integer rotation lift on Gamma_1 (twist 1): q coefficients (q11, q12, q22, l1, l2)/2 =", sols[:1])
O["rotation_lift_Gamma1"] = sols[:1]
if sols:
    q11, q12, q22, l1, l2 = sols[0]
    def phi(g):
        a, b, c = g; return (*Rv(a, b), c + Fr(q11 * a * a + q12 * a * b + q22 * b * b + l1 * a + l2 * b, 2))
    orders = set()
    for g in [(1, 0, 0), (0, 1, 0), (1, 1, 0), (2, -1, 3)]:
        x = g
        for k in range(1, 13):
            x = phi(x)
            if x == g: orders.add(k); break
    O["lift_orders"] = sorted(orders)
    print("(1ii) orders of the lifted rotation on sample elements:", sorted(orders), "(3 = exact, 3k = central twist)")
# (2) positivity for the E6 content
cases = {"(3,3)": None, "(6,2)": None, "(8,1)": None}
d44 = json.load(open(os.path.join(ROOT, "data", "toe_pass13044.json")))
pos = {}
for s in d44["gs_E6"]:
    key = f"({s['n27']},{s['n78']})"
    if key not in cases: continue
    L, b1, b2 = s["b"][0]
    a = (-2, -2) if L == "U" else (3, 1)
    dot = (lambda x, y: x[0] * y[1] + x[1] * y[0]) if L == "U" else (lambda x, y: x[0] * y[0] - x[1] * y[1])
    js = [(j1, j2) for j1 in range(-8, 9) for j2 in range(-8, 9) if dot((j1, j2), (j1, j2)) > 0 and dot((j1, j2), a) < 0 and dot((j1, j2), (b1, b2)) > 0]
    pos[key] = dict(lattice=L, b=[b1, b2], j=js[0] if js else None)
    print(f"(2) E6 {key}: lattice {L}, b = ({b1},{b2}), positivity vector {pos[key]['j']}")
O["e6_positivity"] = pos
# (3) harmonic ceilings
def ceil(p, q, r): return math.exp(-math.pi * (p * p / r + q * q * r) / 24)
O["harmonic_ceiling"] = {"rectangular X/Y=203.27, (p,q)=(0,1)": ceil(0, 1, 203.27), "rectangular best odd q over p": max(ceil(p, 1, 203.27) for p in range(0, 40)),
                         "square X/Y=1, (p,q)=(0,1)": ceil(0, 1, 1.0), "square, (p,q)=(0,3)": ceil(0, 3, 1.0), "our hexagonal odd link singular value": 0.8888}
for k, val in O["harmonic_ceiling"].items(): print(f"(3) {k}: {val:.3e}")
# (4) OM5 positions under half translations
pts = [(x, y) for x in (Fr(1, 4), Fr(3, 4)) for y in (Fr(1, 4), Fr(3, 4))]
perm = all(((p[0] + Fr(1, 2)) % 1, p[1]) in pts and (p[0], (p[1] + Fr(1, 2)) % 1) in pts for p in pts)
O["om5_E2_invariant"] = perm
print("(4) OM5 base positions {1/4,3/4}^2 permuted by both half translations:", perm)
# (5) K4
A = np.ones((4, 4)) - np.eye(4)
O["K4"] = dict(adjacency=sorted(np.round(np.linalg.eigvalsh(A), 9).tolist()), laplacian_3_minus_A=sorted(np.round(np.linalg.eigvalsh(3 * np.eye(4) - A), 9).tolist()))
print("(5) K4 adjacency", O["K4"]["adjacency"], " crystal Laplacian at k = 0:", O["K4"]["laplacian_3_minus_A"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13045.json"), "w"), indent=1, default=str)
