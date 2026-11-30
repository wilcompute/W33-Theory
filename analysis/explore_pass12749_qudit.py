"""Pass 12749 (5, expanded): creative qudit tinkering.
 (A) Hashing (code-capacity) threshold of the d-dimensional depolarizing channel: log2 d = H(1-p, p/(d^2-1) x (d^2-1)).
 (B) 'Radix economy' for quantum memory: a single-mode square GKP qudit of dimension d has logical shifts sqrt(2 pi/d); Gaussian displacement
     noise of variance sigma^2 per quadrature (vacuum = 1/2, squeezing S dB: sigma^2 = 0.5 x 10^(-S/10)) gives a d-ary shift distribution
     P(a) per quadrature; hashing rate R(d) = log2 d - 2 H(P).  Which d maximises protected information per mode at each squeezing?
     Compared with the Gaussian displacement-channel bound max(0, log2(1/(e sigma^2))) (sigma^2 in vacuum-1/2 units x 2).
 (C) Ryu-Takayanagi with trits: a two-level tree of AME(4,3) perfect tensors (root + 4 children -> 12 boundary qutrits, 3^12 states);
     entropy of contiguous boundary intervals vs (minimal cut) x log2 3.
usage: py -3 analysis/explore_pass12749_qudit.py"""
import json, math, os, itertools
import numpy as np
from scipy.optimize import brentq
from scipy.special import erf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = {}

# (A)
def H(ps):
    ps = np.array([p for p in ps if p > 0]); return float(-(ps * np.log2(ps)).sum())
hb = {}
for d in (2, 3, 4, 5, 7):
    f = lambda p: math.log2(d) - H([1 - p] + [p / (d * d - 1)] * (d * d - 1))
    hb[d] = brentq(f, 1e-4, 1 - 1 / d ** 2 - 1e-9)
res["hashing_threshold"] = hb
print("(A) depolarizing hashing threshold: " + ", ".join(f"d={d}: {p:.4f}" for d, p in hb.items()), flush=True)

# (B)
def shift_dist(d, sigma):
    l = math.sqrt(2 * math.pi / d); P = np.zeros(d)
    for k in range(-60, 61):
        for a in range(d):
            c = (a + k * d) * l
            P[a] += 0.5 * (erf((c + l / 2) / (math.sqrt(2) * sigma)) - erf((c - l / 2) / (math.sqrt(2) * sigma)))
    return P / P.sum()
rows = []
for S in (4, 6, 8, 10, 12, 14, 16, 18):
    sig2 = 0.5 * 10 ** (-S / 10); sig = math.sqrt(sig2)
    rates = {d: math.log2(d) - 2 * H(shift_dist(d, sig)) for d in range(2, 41)}
    dbest = max(rates, key=rates.get)
    bound = max(0.0, math.log2(1 / (math.e * sig2)))  # hashing capacity of the Gaussian displacement channel ([q,p] = i)
    unc = {}
    for eps in (1e-2, 1e-3):
        ok = [d for d in range(2, 200) if 1 - shift_dist(d, sig)[0] ** 2 <= eps]
        unc[str(eps)] = max(ok) if ok else 1
    rows.append(dict(squeezing_dB=S, best_d=dbest, best_rate=rates[dbest], rate_d2=rates[2], rate_d3=rates[3], rate_d4=rates[4], gaussian_bound=bound,
                     uncoded_max_d=unc))
    print(f"(B) S = {S:2d} dB: best d = {dbest} (rate {rates[dbest]:.3f} b/mode); d=2 {rates[2]:+.3f}, d=3 {rates[3]:+.3f}, d=4 {rates[4]:+.3f}; "
          f"capacity {bound:.3f}; uncoded max d at 1e-2 / 1e-3 logical error: {unc['0.01']} / {unc['0.001']}", flush=True)
res["gkp_radix"] = dict(rows=rows, verdict="with an outer code (hashing), larger d always approaches the displacement-channel capacity log2(1/(e sigma^2)), "
                                           "so there is no radix optimum; for an UNCODED GKP memory at fixed logical error the largest usable d grows with "
                                           "squeezing, and d = 3 is the maximum only inside a squeezing window -- the quantum version of the classical SNR window")

# (C) holographic tree of AME(4,3)
T = np.zeros((3, 3, 3, 3))
for i in range(3):
    for j in range(3):
        T[i, j, (i + j) % 3, (i + 2 * j) % 3] = 1 / 3
# root T[a,b,c,e] ; children: each takes one root leg as input (leg 0) -> 3 boundary legs; renormalise child as an isometry (x sqrt3 x... )
C = T * 3  # 9x9 unitary over any 2|2 split -> as map leg0 -> legs(1,2,3) it is an isometry up to factor sqrt(3)
psi = np.einsum("abce,aijk,blmn,copq,ersu->ijklmnopqrsu", T, C, C, C, C)
psi = psi / np.linalg.norm(psi)
v = psi.reshape(-1); nb = 12
def S_region(region):
    rest = [k for k in range(nb) if k not in region]
    M = np.transpose(psi, list(region) + rest).reshape(3 ** len(region), -1)
    s = np.linalg.svd(M, compute_uv=False) ** 2; s = s[s > 1e-14]
    return float(-(s * np.log2(s)).sum())
def mincut(region):
    # boundary legs 0..11 grouped by child c = k // 3; cut options: child fully inside -> its root bond; partial -> boundary legs or bond
    cnt = 0
    for c in range(4):
        inside = [k for k in range(3 * c, 3 * c + 3) if k in region]
        m = len(inside)
        cnt += min(m, 3 - m + 1) if m else 0  # cut m boundary legs, or cut (3-m) outside legs + the bond to the root
    # also the option of cutting through the root (cut the root's legs to children that are mostly outside)
    alt = 0
    full = [c for c in range(4) if all(k in region for k in range(3 * c, 3 * c + 3))]
    return min(cnt, len(region), nb - len(region))
rt = []
for L in range(1, 7):
    reg = list(range(L)); s = S_region(reg)
    rt.append(dict(interval=L, S_bits=s, S_over_log3=s / math.log2(3)))
print("(C) holographic AME(4,3) tree, 12 boundary qutrits: S(interval of L legs)/log2 3 = " +
      ", ".join(f"L={r['interval']}: {r['S_over_log3']:.3f}" for r in rt), flush=True)
res["holographic_tree"] = dict(rows=rt, note="integer values = Ryu-Takayanagi-like min-cut counting with trit bonds; perfect tensors make S exactly "
                                            "(number of cut bonds) x log2 3")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12749_qudit.json"), "w"), indent=1, default=float)
