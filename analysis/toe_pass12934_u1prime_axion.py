"""Pass 12934 (Claude track): building the open lead of Pass 12933 - a gauged U(1)' broken by soft terms at M_SS = mu0 with an accidental PQ axion.
 Content (chiral superfields): phi1 (U' = +A, PQ +1), phi2 (U' = -B, PQ +1), Z (U' = B-A, PQ -2), W = lam Z phi1 phi2;
 N1 = b pairs of (5 + 5bar) with U' charges (x_i, -A-x_i), W = phi1 5 5bar; N2 = a pairs (y_j, B-y_j), W = phi2 5 5bar; each pair PQ -1.
 Charges in units where (A, B) = k (a, b), a, b coprime (k = 1, 2 allows half-integer splits). Complete SU(5) multiplets keep MSSM unification.
 Analytic reduction (verified below with the exact anomaly sums): U'^2 Y = 0 (Tr Y over a 5 vanishes); SU3^2, SU2^2, Y^2 x U' need N1 A = N2 B;
 gravitational: A - B + (B - A) = 0 from phi1, phi2, Z, and the 5-5bar pairs cancel by N1 A = N2 B; only U'^3 is left:
   A B [3(A - B) + 5(B^2 - A^2)]/k^... (see code) + 15 [ -A Sum x(x+A) + B Sum y(y-B) ] = 0,  solved by dynamic programming over the sums.
 Quality: lowest PQ-violating invariant phi1^b phi2^a (degree a + b); vacuum interior minimum iff 0 < lam^2 < 2 g^2 a b k^2 with v ~ m_soft/(g k a);
 f_PQ^2 = v1^2 v2^2 (a+b)^2/(a^2 v1^2 + b^2 v2^2), N_DW = a + b, f_a = f_PQ/N_DW; E/N = 8/3.
usage: py -3 analysis/toe_pass12934_u1prime_axion.py   (~1 min)"""
import json, math, os
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10; chi = 0.0755 ** 4

def n_min(v, m=mu0):
    n = 4
    while m * v ** n / MP ** (n - 3) > 1e-10 * chi:
        n += 1
    return n
q = {f"{k:g}": n_min(k * mu0) for k in (0.1, 0.3, 1.0, 3.0, 10.0)}
res["quality_n_min_vs_v_over_mu0"] = q
print("(1) quality: PQ-violating operator dimension needed for v/mu0 = 0.1, 0.3, 1, 3, 10:", q)

def exact_anomalies(A, B, xs, ys):
    T = dict(SU3=Fr(0), SU2=Fr(0), Y2=Fr(0), U2Y=Fr(0), U3=Fr(0), grav=Fr(0))
    def add5(qf, conj):
        sg = -1 if conj else 1
        for dc, dw, Y, t3, t2 in ((3, 1, Fr(-1, 3), Fr(1, 2), Fr(0)), (1, 2, Fr(1, 2), Fr(0), Fr(1, 2))):
            n = dc * dw; Yc = sg * Y; qf_ = Fr(qf)
            T["SU3"] += t3 * dw * qf_; T["SU2"] += t2 * dc * qf_; T["Y2"] += n * Yc * Yc * qf_
            T["U2Y"] += n * Yc * qf_ * qf_; T["U3"] += n * qf_ ** 3; T["grav"] += n * qf_
    for x in xs:
        add5(x, False); add5(-A - x, True)
    for y in ys:
        add5(y, False); add5(B - y, True)
    for qs in (A, -B, B - A):
        T["U3"] += Fr(qs) ** 3; T["grav"] += Fr(qs)
    return T

def sums(vals, copies):  # achievable sums of `copies` values from vals -> one witness multiset
    reach = {0: []}
    for _ in range(copies):
        nxt = {}
        for s, w in reach.items():
            for v, xv in vals:
                if s + v not in nxt:
                    nxt[s + v] = w + [xv]
        reach = nxt
    return reach

sols = []
for n in range(5, 16):
    for a in range(1, n):
        b = n - a
        if math.gcd(a, b) != 1:
            continue
        for k in (1, 2):
            A, B = k * a, k * b
            # U'^3 total = A^3 - B^3 + (B-A)^3 + 5 Sum[x^3 + (-A-x)^3] + 5 Sum[y^3 + (B-y)^3]
            base = A ** 3 - B ** 3 + (B - A) ** 3
            xv = [(5 * (x ** 3 + (-A - x) ** 3), x) for x in range(-A - 6, 7)]
            yv = [(5 * (y ** 3 + (B - y) ** 3), y) for y in range(-6, B + 7)]
            sx = sums(xv, b); sy = sums(yv, a)
            hit = None
            for s1, w1 in sx.items():
                if -(base + s1) in sy:
                    hit = (w1, sy[-(base + s1)]); break
            if hit:
                T = exact_anomalies(A, B, hit[0], hit[1])
                assert all(v == 0 for v in T.values()), T
                sols.append(dict(a=a, b=b, k=k, n=n, x=hit[0], y=hit[1]))
                break
print(f"(1) anomaly-free (all six, exact check) solutions with complete 5+5bar pairs and no extra singlets: {len(sols)}")
for s in sols:
    if s["n"] >= 9:
        print(f"    (a,b)=({s['a']},{s['b']}) k={s['k']}: phi1-pairs x={s['x']}, phi2-pairs y={s['y']}")
res["solutions"] = sols

pred = []
for s in sols:
    a, b = s["a"], s["b"]
    for kappa in (0.3, 1.0, 3.0):
        v = kappa * mu0
        fa = v * v * (a + b) / math.sqrt(a * a * v * v + b * b * v * v) / (a + b)
        ma = 5.69e12 / fa
        frac = min(1.0, 5.0 * (fa / 9e11) ** 1.165)
        pred.append(dict(a=a, b=b, n=a + b, kappa=kappa, v=v, quality_ok=(a + b) >= n_min(v), N_DW=a + b, f_a=fa, m_a_ueV=ma, DM_share=frac))
ok = [p for p in pred if p["quality_ok"]]
res["predictions"] = pred
if ok:
    print(f"(1) quality-safe models: {len(ok)}; m_a range {min(p['m_a_ueV'] for p in ok):.0f}-{max(p['m_a_ueV'] for p in ok):.0f} ueV, "
          f"N_DW {min(p['N_DW'] for p in ok)}-{max(p['N_DW'] for p in ok)}, axion DM share {min(p['DM_share'] for p in ok):.3f}-{max(p['DM_share'] for p in ok):.3f}")
    for p in sorted(ok, key=lambda p: p["m_a_ueV"])[:5]:
        print(f"    (a,b)=({p['a']},{p['b']}), v = {p['v']:.1e}: f_a = {p['f_a']:.1e}, m_a = {p['m_a_ueV']:.0f} ueV, N_DW = {p['N_DW']}, DM share {p['DM_share']:.3f}")
res["E_over_N"] = 8 / 3
res["g_agamma_rel_KSVZ"] = abs(8 / 3 - 1.92) / 1.92
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12934_u1prime_axion.json"), "w"), indent=1, default=str)
print("wrote data/toe_pass12934_u1prime_axion.json")

# ---- (1b) perturbativity: U(1)' Landau pole caps g' => v >= m_soft/(g'_max a); SM gauge couplings with N_DW extra 5+5bar pairs
def bprime(s):
    a, b, k = s["a"], s["b"], s["k"]; A, B = k * a, k * b
    qs = [A, -B, B - A]
    for x in s["x"]: qs += [x] * 5 + [-A - x] * 5
    for y in s["y"]: qs += [y] * 5 + [B - y] * 5
    return sum(qq * qq for qq in qs)
L = math.log(MP / mu0)
cons = []
for s in sols:
    a, b = s["a"], s["b"]; bp = bprime(s)
    g_max = math.sqrt(4 * math.pi / (bp * L / (2 * math.pi)))  # alpha'^-1(M_SS) > b'/(2 pi) ln(M_P/M_SS)
    v_min = mu0 / (g_max * s["k"] * max(a, b))
    nd = a + b
    a3_MP = 30.3 - (-3 + nd) / (2 * math.pi) * L  # alpha_3^-1 at M_P with MSSM + nd (5+5bar) above mu0
    for mult in (1, 3, 10):
        v = v_min * mult
        fa = v / math.sqrt(a * a + b * b)
        cons.append(dict(a=a, b=b, k=s["k"], b_prime=bp, g_max=g_max, v=v, quality_ok=(nd >= n_min(v)), N_DW=nd, f_a=fa,
                         m_a_ueV=5.69e12 / fa, DM_share=min(1.0, 5.0 * (fa / 9e11) ** 1.165), alpha3inv_MP=a3_MP))
good = [c for c in cons if c["quality_ok"] and c["alpha3inv_MP"] > 1]
res["perturbative"] = cons
res["perturbative_quality_ok"] = good
print(f"(1b) b' = {min(bprime(s) for s in sols)}-{max(bprime(s) for s in sols)}; g'_max = {min(c['g_max'] for c in cons):.4f}-{max(c['g_max'] for c in cons):.4f}")
print(f"(1b) models that are perturbative (U' and SU(3) to M_P) AND quality-safe: {len(good)} of {len(cons)}")
for c in sorted(good, key=lambda c: c["m_a_ueV"])[:6]:
    print(f"    (a,b)=({c['a']},{c['b']}) v={c['v']:.1e}: f_a={c['f_a']:.1e}, m_a={c['m_a_ueV']:.1f} ueV, N_DW={c['N_DW']}, DM share {c['DM_share']:.2f}, alpha3^-1(M_P)={c['alpha3inv_MP']:.1f}")
fails = [c for c in cons if not c["quality_ok"]]
print(f"    quality failures once g' is perturbative: {len(fails)}; SU(3) Landau-pole failures: {sum(1 for c in cons if c['alpha3inv_MP'] <= 1)}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12934_u1prime_axion.json"), "w"), indent=1, default=str)
