"""Pass 12904 (Claude track): Dimopoulos-Wilczek doublet-triplet splitting for the pseudo-Goldstone hybrid beyond Z10.
 Pass 12719 (explore_pass12719_round.py, section 4/4b) proved: Sigma^2, 10'10' and 10 Sigma 10' allowed => 2 q10 = 0 (GUT-scale mu) for every
 Z_N, and found ZERO Z10 assignments when the 10' mass comes from a singlet X (10' X 10'), because X's charge reintroduces X^e Hbar Sigma^k H.
 Here:
  (a) the no-go extended: for the 45 + 54 vacuum (Sigma^2, S^2, Sigma^2 S, S^3) every Z_N^R with N > 2 is excluded (2R_S = 2 and
      2 + R_S = 2 mod N contradict), and for any U(1) or Z_N the theorem of 12719 holds with q_Sigma in {0, N/2} (checked by enumeration);
  (b) the singlet escape searched over every single Z_N, N = 2..40, with 12719's conditions generalised:
      16 16 10; Sigma^2, S^2, Sigma^2 S, S^3 (s in {0, N/2}, S neutral); H-sector driver Y (Hbar H)^n for some n = 1..6 (Y neutral);
      neutrino operator 16 16 Hbar Hbar (Hbar H)^c X^e (c <= 3, e <= 2); DW 10 Sigma 10'; 10' X 10'; X driver Z (X^p - v^p) (p = ord x);
      forbidden: 10 10, 10 10', 10 S 10 (GUT-scale doublet masses); quality: Hbar Sigma^k S^j H (Hbar H)^c X^e absent below dimension 11;
      Q + U decay operator Sigma 16 Hbar Sigma^k S^j (Hbar H)^c X^e with BBN-safe mixing (12718 window); Z_N-SO(10)^2 anomaly
      sum q T(R) = 0 mod N/2 (N even) or N (odd), T(10)=1, T(16)=2, T(45)=8, T(54)=12;
      mu from 10 10 X^e (Hbar H)^c ~ a^(e+2c)/M_Pl^(e+2c-1) required <= 1e10 GeV (the hybrid's M_SS) and >= 1 TeV.
  Product groups Z_M x Z_N with gcd(M, N) > 1 are not covered (a single cyclic group of order lcm covers the coprime ones).
usage: py -3 analysis/toe_pass12904_zn.py   (~1 min)"""
import itertools, json, math, os, time
from functools import lru_cache

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T0 = time.time(); res = {}
aG, MPl = 1e16, 2.4e18

# (a) Z_N^R incompatibility of the 45 + 54 superpotential (R-charges mod N, W carries 2)
bad_R = [N for N in range(3, 41) if any((2 * rs - 2) % N == 0 and (2 * rS - 2) % N == 0 and (2 * rs + rS - 2) % N == 0 and (3 * rS - 2) % N == 0
                                        for rs in range(N) for rS in range(N))]
print(f"(a) Z_N^R (N = 3..40) admitting Sigma^2, S^2, Sigma^2 S, S^3 with charge 2: {bad_R} (none -> no R-symmetry beyond Z2)")
# 12719 theorem with s in {0, N/2}: enumerate
viol = []
for N in range(2, 41):
    for s in {0, N // 2} if N % 2 == 0 else {0}:
        for q10 in range(N):
            for q10p in range(N):
                if (2 * q10p) % N == 0 and (q10 + s + q10p) % N == 0 and (2 * q10) % N != 0: viol.append((N, s, q10, q10p))
print(f"(a) counterexamples to '10'10' + 10 Sigma 10' => 2 q10 = 0' over N <= 40: {len(viol)}")
res["no_go"] = dict(ZNR_compatible=bad_R, theorem_counterexamples=len(viol))


def min_dim(N, gens, base_charge, base_dim, kmin=0, kmax=None):
    """min dimension of base * prod g^n (g = (charge, dim, maxpower)) with total charge 0 mod N"""
    best = 99
    ranges = [range(0, (g[2] if g[2] is not None else N) + 1) for g in gens]
    for ns in itertools.product(*ranges):
        if kmin and ns[0] < kmin: continue
        q = base_charge + sum(n * g[0] for n, g in zip(ns, gens)); d = base_dim + sum(n * g[1] for n, g in zip(ns, gens))
        if d < best and q % N == 0: best = d
    return best


@lru_cache(maxsize=None)
def harm_c(N, s, pH, x):
    return min_dim(N, ((s, 1, 4), (pH, 2, 8), (x, 1, 10)), pH, 2, kmin=1)


@lru_cache(maxsize=None)
def dec_c(N, s, base, pH, x):
    return min_dim(N, ((s, 1, 8), (pH, 2, 6), (x, 1, 10)), base, 3)


sols = []
for N in range(2, 41):
    half = N // 2 if N % 2 == 0 else N
    for s in ([0, N // 2] if N % 2 == 0 else [0]):
        for q16 in range(N):
            q10 = (-2 * q16) % N
            if (2 * q10) % N == 0: continue                                  # 10 10 and 10 S 10 forbidden
            q10p = (-q10 - s) % N
            if (q10 + q10p) % N == 0: continue                               # 10 10' forbidden
            x = (-2 * q10p) % N
            if x == 0: continue                                             # X must be charged, else 10' 10' -> 12719 theorem
            for qh in range(N):
                for qhb in range(N):
                    pH = (qh + qhb) % N
                    nH = next((n for n in range(1, 7) if (n * pH) % N == 0), None)
                    if nH is None: continue
                    if not any((2 * q16 + 2 * qhb + c * pH + e * x) % N == 0 for c in range(4) for e in range(3)): continue
                    anom = (3 * q16 * 2 + q10 + q10p + s * 8 + qh * 2 + qhb * 2) % half
                    if anom: continue
                    harm = harm_c(N, s, pH, x)                                     # Hbar Sigma^k H (Hbar H)^c X^e
                    if harm < 11: continue
                    dd = dec_c(N, s, (s + q16 + qhb) % N, pH, x)                  # Sigma 16 Hbar ...
                    mm = aG * (aG / MPl) ** (dd - 3) if dd < 99 else 0.0
                    if not (1.7e-10 <= mm <= 300): continue
                    mus = [(e, c) for e in range(0, 12) for c in range(0, 6) if e + c > 0 and (2 * q10 + e * x + c * pH) % N == 0]
                    if not mus: continue
                    e_, c_ = min(mus, key=lambda t: t[0] + 2 * t[1]); mu = aG ** (e_ + 2 * c_) / MPl ** (e_ + 2 * c_ - 1)
                    if not (1e3 <= mu <= 1e10): continue
                    sols.append(dict(N=N, s=s, q16=q16, q10=q10, q10p=q10p, x=x, qh=qh, qhb=qhb, nH=nH, harm=harm, decay_dim=dd, m_mix=mm,
                                     mu_op=f"10 10 X^{e_} (Hbar H)^{c_}", mu=mu))
byN = {}
for o in sols: byN[o["N"]] = byN.get(o["N"], 0) + 1
print(f"(b) single Z_N, N <= 40: {len(sols)} assignments realise DW splitting with the singlet escape and all conditions; by N: {byN}")
print(f"(b) Z10 alone: {byN.get(10, 0)} (Pass 12719 found 0 with n = 5 fixed and no mu window)")
ex = sorted(sols, key=lambda o: (o["N"], -o["harm"]))[:6]
for o in ex:
    print(f"(b)   Z{o['N']}: s={o['s']} q16={o['q16']} q10={o['q10']} q10'={o['q10p']} X={o['x']} qH={o['qh']} qHbar={o['qhb']} (Hbar H)^{o['nH']}: "
          f"harmful from dim {o['harm']}, Q+U decay dim {o['decay_dim']}, mu from {o['mu_op']} ~ {o['mu']:.1e} GeV")
# control (a clean zero needs a non-vacuous comparison): the same pre-filters, harmful dimension WITHOUT X insertions
ctrl = {}
@lru_cache(maxsize=None)
def harm_noX(N, s, pH):
    return min_dim(N, ((s, 1, 4), (pH, 2, 12)), pH, 2, kmin=1)
for N in range(2, 41):
    half = N // 2 if N % 2 == 0 else N
    for s in ([N // 2] if N % 2 == 0 else []):
        for q16 in range(N):
            q10 = (-2 * q16) % N
            if (2 * q10) % N == 0: continue
            q10p = (-q10 - s) % N; x = (-2 * q10p) % N
            for qh in range(N):
                for qhb in range(N):
                    pH = (qh + qhb) % N
                    if next((n for n in range(1, 7) if (n * pH) % N == 0), None) is None: continue
                    if not any((2 * q16 + 2 * qhb + c * pH + e * x) % N == 0 for c in range(4) for e in range(3)): continue
                    if (3 * q16 * 2 + q10 + q10p + s * 8 + qh * 2 + qhb * 2) % half: continue
                    h0, h1 = harm_noX(N, s, pH), harm_c(N, s, pH, x)
                    ctrl[(h0, h1)] = ctrl.get((h0, h1), 0) + 1
mx_noX = max(k[0] for k in ctrl); mx_X = max(k[1] for k in ctrl)
n_ok_noX = sum(v for k, v in ctrl.items() if k[0] >= 11)
print(f"(b) control: of the assignments passing all non-quality conditions, {n_ok_noX} reach harmful dimension >= 11 WITHOUT X insertions "
      f"(max {mx_noX}); with X insertions the max is {mx_X}: the singlet X is what destroys quality")
res["control_quality_without_X"] = dict(n_ge_11_without_X=n_ok_noX, max_without_X=mx_noX, max_with_X=mx_X)
res["singlet_escape"] = dict(n=len(sols), by_N=byN, smallest=ex, solutions=sols[:200])
res["meta"] = dict(conditions="see docstring; generalises explore_pass12719_round.py sections 4/4b", a=aG, MPl=MPl)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12904_zn.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12904_zn.json ({time.time() - T0:.0f} s)")


# ---- (c) product groups Z2 x Z_N: Sigma odd under the Z2 (forbids 10 10' there), the Z_N part carries s in {0, N/2}
def md2(N, gens, base, bdim, kmin=0):
    """gens: (charge_N, parity_2, dim, maxpower); base = (charge_N, parity_2)"""
    best = 99
    for ns in itertools.product(*[range(0, g[3] + 1) for g in gens]):
        if kmin and ns[0] < kmin: continue
        q = base[0] + sum(n * g[0] for n, g in zip(ns, gens)); p_ = base[1] + sum(n * g[1] for n, g in zip(ns, gens))
        d = bdim + sum(n * g[2] for n, g in zip(ns, gens))
        if d < best and q % N == 0 and p_ % 2 == 0: best = d
    return best


@lru_cache(maxsize=None)
def harm2(N, s, pH, pH2, x):
    return md2(N, ((s, 1, 1, 4), (pH, pH2, 2, 8), (x, 0, 1, 12)), (pH, pH2), 2, kmin=1)


@lru_cache(maxsize=None)
def dec2(N, s, b, b2, pH, pH2, x):
    return md2(N, ((s, 1, 1, 8), (pH, pH2, 2, 6), (x, 0, 1, 12)), (b, b2), 3)


sols2 = []; hist2 = {}
for N in range(2, 31):
    half = N // 2 if N % 2 == 0 else N
    for s in ([0, N // 2] if N % 2 == 0 else [0]):
        for q16, p16 in itertools.product(range(N), range(2)):
            q10 = (-2 * q16) % N                                           # 16 16 10 (Z2: 10 even)
            if (2 * q10) % N == 0: continue                                # 10 10 forbidden (even under Z2, so the Z_N must do it)
            q10p = (-q10 - s) % N; x = (-2 * q10p) % N                     # 10 Sigma 10' (10' odd), 10' X 10' (X even)
            for qh, qhb, ph, phb in itertools.product(range(N), range(N), range(2), range(2)):
                pH, pH2 = (qh + qhb) % N, (ph + phb) % 2
                if next((n for n in range(1, 7) if (n * pH) % N == 0 and (n * pH2) % 2 == 0), None) is None: continue
                if not any((2 * q16 + 2 * qhb + c * pH + e * x) % N == 0 and (c * pH2) % 2 == 0 for c in range(4) for e in range(3)): continue
                if (3 * q16 * 2 + q10 + q10p + s * 8 + qh * 2 + qhb * 2) % half: continue
                h = harm2(N, s, pH, pH2, x); hist2[h] = hist2.get(h, 0) + 1
                if h < 11: continue
                dd = dec2(N, s, (s + q16 + qhb) % N, (1 + p16 + phb) % 2, pH, pH2, x)
                mm = aG * (aG / MPl) ** (dd - 3) if dd < 99 else 0.0
                if not (1.7e-10 <= mm <= 300): continue
                mus = [(e, c) for e in range(0, 12) for c in range(0, 6) if e + c > 0 and (2 * q10 + e * x + c * pH) % N == 0 and (c * pH2) % 2 == 0]
                if not mus: continue
                e_, c_ = min(mus, key=lambda t: t[0] + 2 * t[1]); mu = aG ** (e_ + 2 * c_) / MPl ** (e_ + 2 * c_ - 1)
                if not (1e3 <= mu <= 1e10): continue
                sols2.append(dict(N=N, s=s, q16=q16, p16=p16, q10=q10, q10p=q10p, x=x, qh=qh, qhb=qhb, pH2=pH2, harm=h, decay_dim=dd, m_mix=mm,
                                  mu_op=f"10 10 X^{e_} (Hbar H)^{c_}", mu=mu))
print(f"(c) Z2 x Z_N (N <= 30), Sigma odd under Z2: harmful-dimension histogram after all other conditions {dict(sorted(hist2.items()))}; "
      f"assignments passing everything: {len(sols2)}")
by2 = {}
for o in sols2: by2[o["N"]] = by2.get(o["N"], 0) + 1
for o in sorted(sols2, key=lambda o: (o["N"], -o["harm"]))[:5]:
    print(f"(c)   Z2 x Z{o['N']}: s={o['s']} q16={o['q16']} q10={o['q10']} q10'={o['q10p']} X={o['x']} qH={o['qh']} qHbar={o['qhb']} (H Hbar parity {o['pH2']}): "
          f"harmful from dim {o['harm']}, decay dim {o['decay_dim']}, mu from {o['mu_op']} ~ {o['mu']:.1e} GeV")
res["product_Z2xZN"] = dict(n=len(sols2), by_N=by2, harm_hist=hist2, solutions=sorted(sols2, key=lambda o: (o["N"], -o["harm"]))[:100])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12904_zn.json"), "w"), indent=1, default=float)
print(f"rewrote data/toe_pass12904_zn.json ({time.time() - T0:.0f} s)")
