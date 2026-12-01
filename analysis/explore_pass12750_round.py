"""Pass 12750 (1), (4), (5).
 (1) A 6-leg qutrit perfect tensor (AME(6,3)) as a qutrit graph state: search symmetric GF(3) adjacency matrices (zero diagonal) for which
     every 3|3 cut has full GF(3) rank 3 (entropy = rank x log2 3).  Verify on the state vector (3^6 amplitudes).  It is a HaPPY-type tile with one
     bulk leg ([[5,1,3]]_3 encoding).  Holographic erasure threshold of a perfect-tensor tree (greedy reconstruction: a tile is recovered when
     >= 3 of its 6 legs are known): fixed-point recursion, which does not depend on d.
 (4) Charged black holes: asymptotic QNM condition e^{beta w} + 2 + 3 e^{-beta_I w} = 0 (Motl-Neitzke, as cited by Berti-Kokkotas); Re(w)/T_H
     over overtones n ~ 1000-1200 for Q/M = 0.01-0.9, both sign conventions for beta_I; the Q -> 0 limit (ln 5, not ln 3).
 (5) Qudit memory roadmap: minimum squeezing for an uncoded single-mode GKP qudit of dimension d at logical error 1e-2 and 1e-3; mapped onto
     the experimental effective-squeezing record (~10.4 dB, trapped ions 2023) with an assumed +0.5 dB/yr trend (speculative).
usage: py -3 analysis/explore_pass12750_round.py"""
import json, math, os, itertools
import numpy as np
from scipy.special import erf
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = {}

# ---------------------------------------------------------------- (1)
def rank_gf3(M):
    M = [list(map(lambda x: x % 3, r)) for r in M]; r = 0; rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % 3), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]; inv = 1 if M[r][c] == 1 else 2
        M[r] = [(x * inv) % 3 for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f * b) % 3 for a, b in zip(M[i], M[r])]
        r += 1
    return r
cuts = [A for A in itertools.combinations(range(6), 3) if 0 in A]
def is_ame(G):
    return all(rank_gf3([[G[i][j] for j in range(6) if j not in A] for i in A]) == 3 for A in cuts)
rng = np.random.default_rng(12750)
found = None; tries = 0
pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
while found is None and tries < 200000:
    tries += 1
    G = [[0] * 6 for _ in range(6)]
    for (i, j) in pairs:
        G[i][j] = G[j][i] = int(rng.integers(0, 3))
    if is_ame(G):
        found = G
print(f"(1) AME(6,3) graph state found after {tries} random GF(3) graphs: {found}", flush=True)
# verify on the state vector |G> = 3^-3 sum_x omega^{sum_{i<j} G_ij x_i x_j} |x>
w = np.exp(2j * np.pi / 3)
psi = np.zeros(3 ** 6, complex)
for idx, x in enumerate(itertools.product(range(3), repeat=6)):
    ph = sum(found[i][j] * x[i] * x[j] for (i, j) in pairs) % 3
    psi[idx] = w ** ph / 27
T = psi.reshape((3,) * 6)
ents = []
for A in cuts:
    B = [k for k in range(6) if k not in A]
    s = np.linalg.svd(np.transpose(T, list(A) + B).reshape(27, 27), compute_uv=False) ** 2; s = s[s > 1e-14]
    ents.append(float(-(s * np.log2(s)).sum()))
print(f"(1) all ten 3|3 cuts: entropy min {min(ents):.6f}, max {max(ents):.6f} bits (perfect: 3 log2 3 = {3*math.log2(3):.6f})", flush=True)
# 1|5 encoding: bulk leg 0 -> 5 boundary legs: [[5,1,3]]_3 -- any 2 boundary legs erased are recoverable iff legs {0} + any 3 others... perfectness implies distance 3
# erasure threshold of a perfect-tensor tree: tile known if >= 3 of its 6 legs known; each non-root tile: 4 child-side boundary/bond legs + bulk + parent
def tree_threshold(branch=4, need=3):
    # q_{k+1} = P(Bin(branch, q_k) >= need): parent bond recovered from children legs (bulk unknown counts as unknown)
    f = lambda q: sum(math.comb(branch, j) * q ** j * (1 - q) ** (branch - j) for j in range(need, branch + 1)) - q
    qs = brentq(f, 0.3, 0.999)
    return 1 - qs
thr = tree_threshold()
res["ame63"] = dict(graph=found, tries=tries, cut_entropies=ents, erasure_threshold_tree=thr,
                    verdict="a 6-leg qutrit perfect tensor exists (graph state over GF(3)), i.e. a qutrit HaPPY tile with one bulk leg ([[5,1,3]]_3). "
                            "Greedy holographic reconstruction depends only on perfectness, so the erasure threshold of the tree (~23%) is the same for qubit "
                            "and qutrit tiles while each qutrit leg carries log2 3 = 1.585 bits: qutrit holographic codes store 58% more per leg at the "
                            "same erasure tolerance")
print(f"(1) perfect-tensor tree erasure threshold (d-independent): {thr:.4f}", flush=True)

# ---------------------------------------------------------------- (4) RN asymptotic QNMs
def rn_modes(Q, sign, ns=range(1000, 1201)):
    rp, rm = 1 + math.sqrt(1 - Q * Q), 1 - math.sqrt(1 - Q * Q)
    Tp = (rp - rm) / (4 * math.pi * rp ** 2); Tm = (rp - rm) / (4 * math.pi * rm ** 2)
    beta, betaI = 1 / Tp, sign / Tm
    F = lambda wv: np.exp(beta * wv) + 2 + 3 * np.exp(-betaI * wv)
    dF = lambda wv: beta * np.exp(beta * wv) - 3 * betaI * np.exp(-betaI * wv)
    out = []
    for n in ns:
        wv = Tp * math.log(5) - 1j * 2 * math.pi * Tp * (n + 0.5)
        for _ in range(100):
            step = F(wv) / dF(wv); wv -= step
            if abs(step) < 1e-13:
                break
        if abs(F(wv)) < 1e-8:
            out.append(wv.real / Tp)
    return np.array(out)
rn = []
for Q in (0.01, 0.1, 0.3, 0.5, 0.7, 0.9):
    for sign in (+1, -1):
        r = rn_modes(Q, sign)
        rn.append(dict(Q=Q, sign=sign, n_found=len(r), mean=float(np.mean(r)) if len(r) else None, min=float(np.min(r)) if len(r) else None,
                       max=float(np.max(r)) if len(r) else None))
        if len(r):
            print(f"(4) RN Q/M = {Q}, sign {sign:+d}: Re(w)/T_H over n = 1000-1200: mean {np.mean(r):.3f}, range {np.min(r):.3f} - {np.max(r):.3f} "
                  f"(ln 3 = {math.log(3):.3f}, ln 5 = {math.log(5):.3f})", flush=True)
res["rn_qnm"] = dict(rows=rn, ln3=math.log(3), ln5=math.log(5),
                     verdict="for any non-zero charge the asymptotic Re(w)/T_H is not ln 3; it wanders with n (non-periodic) and tends to ln 5 as Q -> 0, a "
                             "discontinuity with Schwarzschild's ln 3; Kerr tends to multiples of the horizon angular velocity (Berti-Kokkotas). The "
                             "'trit' is special to Schwarzschild, so it cannot be a universal quantum of horizon area")

# ---------------------------------------------------------------- (5) roadmap
def shift_dist(d, sigma):
    l = math.sqrt(2 * math.pi / d); P = np.zeros(d)
    for k in range(-40, 41):
        for a in range(d):
            c = (a + k * d) * l
            P[a] += 0.5 * (erf((c + l / 2) / (math.sqrt(2) * sigma)) - erf((c - l / 2) / (math.sqrt(2) * sigma)))
    return P / P.sum()
def S_needed(d, eps):
    f = lambda S: (1 - shift_dist(d, math.sqrt(0.5 * 10 ** (-S / 10)))[0] ** 2) - eps
    return brentq(f, 0.0, 40.0)
road = []
for d in (2, 3, 4, 6, 8, 16):
    s2, s3 = S_needed(d, 1e-2), S_needed(d, 1e-3)
    year = 2023 + max(0.0, (s2 - 10.4) / 0.5)
    road.append(dict(d=d, S_dB_1e2=s2, S_dB_1e3=s3, year_at_1e2_if_0p5dB_per_yr=year))
    print(f"(5) d = {d:2d}: needs {s2:.2f} dB (1e-2) / {s3:.2f} dB (1e-3); at +0.5 dB/yr from 10.4 dB (2023) -> ~{year:.0f}", flush=True)
res["qudit_roadmap"] = dict(rows=road, record="effective GKP squeezing 10.4(1) dB (trapped ion, Matsos et al. 2023); cQED ~8-9.5 dB",
                            trend_assumption="+0.5 dB/yr (speculative)")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12750_round.json"), "w"), indent=1, default=float)
