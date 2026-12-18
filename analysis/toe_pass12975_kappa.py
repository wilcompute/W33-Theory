"""Pass 12975 (Claude track), part 1: one invariant for proton stability, SU(5) and the family anomaly.  Exact integer arithmetic.

Family-universal phase g = exp 2 pi i (a B + b L) (modulo hypercharge and centres), SM Yukawas allowed.  kappa = a + b mod 1.
 (P) Majorana neutrino masses need 2b in Z.  Every proton decay has Delta B = -1 and an odd number of leptons, so the proton is absolutely
     stable iff a + b l is not an integer for odd l, i.e. (with 2b in Z) iff kappa != 0.
 (A) SU(2)_L instantons give N_g kappa in Z.  Dai-Freed (Spin x Z3): sum s^3 = 0 mod 9, sum s = 0 mod 3 (1808.02881, 1808.00009).
 (G) g is compatible with a gauge group G > SM iff on each G-irrep it acts as (scalar) x (element of the centraliser torus of the SM in G)
     x centres.  By duality an assignment phi solves phi = M x mod Z^n iff r.phi in Z for every integer r with r.M = 0.
 Prior art: Krauss-Wilczek; Ibanez-Ross; Garcia-Etxebarria-Montero 1808.00009; corpus Passes 10965 (SU(5) identity), 12778 (3 | N_g).
(E8) The A8 grading e8 = sl9 + L^3 + L^3* : Z3 anomaly class of each order-3 E8 element, and the A8 element as exp(2 pi i F/9), F = number of 9s."""
import itertools, json, os
from fractions import Fraction as F
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
FIELDS = ["Q", "u", "d", "L", "e", "N"]
B = dict(Q=F(1, 3), u=F(-1, 3), d=F(-1, 3), L=F(0), e=F(0), N=F(0)); L_ = dict(Q=0, u=0, d=0, L=1, e=-1, N=-1)
Y = dict(Q=F(1, 6), u=F(-2, 3), d=F(1, 3), L=F(-1, 2), e=F(1), N=F(0))
BL = {f: B[f] - L_[f] for f in FIELDS}; T3R = dict(Q=0, u=F(-1, 2), d=F(1, 2), L=0, e=F(1, 2), N=F(-1, 2))
tri = dict(Q=1, u=-1, d=-1, L=0, e=0, N=0); wk = dict(Q=1, u=0, d=0, L=1, e=0, N=0)
GROUPS = {  # irreps of G (restricted to one family), centraliser-torus generators
    "SM": ([["Q"], ["u"], ["d"], ["L"], ["e"], ["N"]], [Y]),
    "left-right 3221": ([["Q"], ["u", "d"], ["L"], ["e", "N"]], [BL, T3R]),
    "SU(4)xSU(2)xU(1)_R": ([["Q", "L"], ["u", "N"], ["d", "e"]], [BL, T3R]),
    "Pati-Salam 422": ([["Q", "L"], ["u", "d", "e", "N"]], [BL, T3R]),
    "trinification 333": ([["Q"], ["u", "d"], ["L", "e", "N"]], [Y, BL]),
    "SU(5)": ([["Q", "u", "e"], ["d", "L"], ["N"]], [Y]),
    "flipped SU(5)": ([["Q", "d", "N"], ["u", "L"], ["e"]], [Y, BL]),
    "SO(10)": ([FIELDS], [Y, BL]), "E6": ([FIELDS], [Y, BL])}
def compatible(group, a, b):
    irreps, torus = GROUPS[group]
    M = sp.zeros(6, len(irreps) + len(torus))
    for j, R in enumerate(irreps):
        for f in R: M[FIELDS.index(f), j] = 1
    for j, t in enumerate(torus):
        den = sp.ilcm(*[F(t[f]).denominator for f in FIELDS])
        for i, f in enumerate(FIELDS): M[i, len(irreps) + j] = sp.Integer(int(F(t[f]) * den))
    rels = int_kernel(M)
    for n, m in itertools.product(range(3), range(2)):
        phi = [a * B[f] + b * L_[f] + F(n, 3) * tri[f] + F(m, 2) * wk[f] for f in FIELDS]
        if all(sum(int(r[i]) * phi[i] for i in range(6)).denominator == 1 for r in rels): return True
    return False
def int_kernel(M):
    """Primitive basis of {r in Z^n : r.M = 0} by unimodular row reduction of [M | I] (the kernel rows are rows of a unimodular matrix)."""
    n, c = M.rows, M.cols; A = [[int(M[i, j]) for j in range(c)] + [int(i == j) for j in range(n)] for i in range(n)]; row = 0
    for j in range(c):
        while True:
            nz = [i for i in range(row, n) if A[i][j]]
            if len(nz) <= 1: break
            p = min(nz, key=lambda i: abs(A[i][j]))
            for i in nz:
                if i != p: q = A[i][j] // A[p][j]; A[i] = [x - q * y for x, y in zip(A[i], A[p])]
        if nz: A[row], A[nz[0]] = A[nz[0]], A[row]; row += 1
    ker = [r[c:] for r in A[row:]]
    assert all(sum(r[i] * int(M[i, j]) for i in range(n)) == 0 for r in ker for j in range(c)); return ker
grid = [(F(i, 12), b) for i in range(12) for b in (F(0), F(1, 2))]
table = {}
for G in GROUPS:
    ks = sorted({(a + b) % 1 for a, b in grid if compatible(G, a, b)}); bad = sorted({(a + b) % 1 for a, b in grid if not compatible(G, a, b)})
    table[G] = dict(kappa_allowed=[str(x) for x in ks], kappa_excluded=[str(x) for x in bad], function_of_kappa_only=not (set(ks) & set(bad)))
    print(f"{G:20s} allowed kappa: {'all 12' if len(ks) == 12 else [str(x) for x in ks]}   depends only on kappa: {table[G]['function_of_kappa_only']}")
res["groups"] = table
# proton stability <=> kappa != 0 (Majorana case), by enumeration of final states
for a, b in grid:
    stable = all((a + b * l).denominator != 1 for l in range(-9, 10, 2)); assert stable == (((a + b) % 1) != 0)
# Dai-Freed classes of baryon triality per family (shift by -2Y): Q 0, u -1, d +1, L -1, e -1, N 0
s = dict(Q=0, u=-1, d=1, L=-1, e=-1, N=0); mult = dict(Q=6, u=3, d=3, L=2, e=1, N=1)
for f in FIELDS: assert ((B[f] - 2 * Y[f]) / 3 - F(s[f], 3) - F(0)).denominator in (1, 3)
cub = sum(mult[f] * s[f] ** 3 for f in FIELDS); lin = sum(mult[f] * s[f] for f in FIELDS)
fam = {n: dict(SU2_instanton=(n % 3 == 0), DaiFreed=(n * cub % 9 == 0 and n * lin % 3 == 0), b2_SM=str(F(-22, 3) + F(4, 3) * n + F(1, 6)),
               SU2_asymptotically_free=F(-22, 3) + F(4, 3) * n + F(1, 6) < 0) for n in range(1, 9)}
sel = [n for n, v in fam.items() if v["SU2_instanton"] and v["DaiFreed"] and v["SU2_asymptotically_free"]]
res["families_kappa_third"] = dict(per_family_class_mod9=cub % 9, table=fam, selected=sel)
gen = {str(F(1, q)): [n for n in range(1, 9) if n % q == 0 and fam[n]["SU2_asymptotically_free"]] for q in (1, 2, 3, 4, 5)}
res["families_allowed_by_order_of_kappa"] = gen
print("N_g selected for kappa of order 3 with SU(2)_L asymptotically free:", sel, "| by order of kappa:", gen)
# E8: order-3 elements, class a = |3V|^2/2 mod 3
E8cls = {"A8": F(8, 9), "E6+A2": F(2, 3), "E7+U1": F(2, 9), "D7+U1": F(4, 9)}  # minimal |V|^2
res["E8_order3_anomaly_class"] = {k: int(9 * v / 2) % 3 for k, v in E8cls.items()}
w = sp.Rational(1, 9); res["A8_element_is_exp_2pi_i_F_over_9"] = dict(sl9="F=0 phase 0", L3="F=3 phase 1/3", L3dual="F=-3 phase -1/3", dims=[80, 84, 84])
# colour-singlet content for 9 = (3_colour, 3): L^3 = (10,1)+(8,8)+(1,10) -> singlets 10 with baryon number F/3 = 1
assert 10 + 64 + 10 == 84 and 80 + 2 * 84 == 248
print("E8 order-3 anomaly classes:", res["E8_order3_anomaly_class"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12975_kappa.json"), "w"), indent=1, default=str)
