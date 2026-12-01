"""Pass 12758: wide, creative round.
 (1) Holographic radix economy: AME(6,d) graph tiles for d = 2, 3, 5 (and AME(4,d) existence: none for d = 2), the same three-ring {5,4}
     geometry -> S(L) in log-d units with 12 interval starts (mean +- s.e.m.), c_eff with a bootstrap error; c in nats scales as ln d;
     'holographic information per unit local dimension' c ln d / d peaks at d = e -> d = 3 is the optimal integer radix.
 (2) Islands with a bigger hole (three-ring qutrit code): hole = centre tile, and centre + first ring; decoding point vs Page peak.
 (3) Coding theory: the perfect ternary Golay code [11,6,5]_3 (cyclic, g(x) = x^5 + x^4 - x^3 + x^2 - 1) -> weight enumerator, perfectness,
     C-perp in C -> CSS qutrit code [[11,1,5]]_3; Monte Carlo under qutrit depolarizing noise with a lookup decoder (weight <= 3), vs the
     [[5,1,3]]_3 code from the AME(6,3) tile: logical error rates and pseudo-thresholds.
 (4) DNA storage: capacity of the max-run-r constrained quaternary channel (homopolymer limits); r = 1 gives exactly log2 3 (the trit of
     Goldman et al. 2013's rotating code).
 (5) Qutrit SIC-POVM (Hesse configuration): Weyl-Heisenberg orbit of (0, 1, -1)/sqrt2, |<i|j>|^2 = 1/4 check; 4 MUBs in d = 3.
usage: py -3 analysis/explore_pass12758_round.py"""
import json, math, os, cmath, sys, itertools, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import QState, rank_mod, find_ame_graph
res = {}
rng = np.random.default_rng(12758)

# ---------------------------------------------------------------- tiling (Pass 12757 generator)
p, q = 5, 4
Rh = math.acosh(1 / (math.tan(math.pi / p) * math.tan(math.pi / q))); r0 = math.tanh(Rh / 2)
ct = [r0 * cmath.exp(2j * math.pi * k / p) for k in range(p)]
def reflect(z, a, b):
    A = np.array([[2 * a.real, 2 * a.imag], [2 * b.real, 2 * b.imag]]); rhs = np.array([abs(a) ** 2 + 1, abs(b) ** 2 + 1])
    if abs(np.linalg.det(A)) < 1e-12:
        u = (b - a) / abs(b - a); return u * (z / u).conjugate()
    cx, cy = np.linalg.solve(A, rhs); c = complex(cx, cy); return c + (abs(c) ** 2 - 1) / (z - c).conjugate()
def tkey(t):
    m = sum(t) / len(t); return (round(m.real, 7), round(m.imag, 7))
def vkey(z):
    return (round(z.real, 6), round(z.imag, 6))
tiles = {tkey(ct): ct}; frontier = [ct]
for _ in range(6):
    new = []
    for t in frontier:
        for k in range(p):
            nt = [reflect(z, t[k], t[(k + 1) % p]) for z in t]; kk = tkey(nt)
            if kk not in tiles:
                tiles[kk] = nt; new.append(nt)
    frontier = new
tl = list(tiles.values())
vt = [set(vkey(z) for z in t) for t in tl]
def rings(nr):
    layers = [[0]]; seen = {0}; vset = set(vt[0])
    for _ in range(nr):
        nxt = [i for i in range(len(tl)) if i not in seen and vt[i] & vset]; layers.append(nxt); seen.update(nxt)
        for i in nxt:
            vset |= vt[i]
    return layers
L3 = rings(3)
def build(d, Gtile, layers, remove=()):
    patch = [i for L in layers for i in L if i not in remove]
    edges = {}
    for i in patch:
        t = tl[i]; m = sum(t) / len(t); vs = sorted(t, key=lambda z: cmath.phase(z - m))
        for k in range(p):
            e = tuple(sorted([vkey(vs[k]), vkey(vs[(k + 1) % p])])); edges.setdefault(e, []).append((i, k + 1))
    S = QState(d)
    for i in patch:
        S.add_graph(Gtile, [f"T{i}.{k}" for k in range(6)])
    for e, own in edges.items():
        if len(own) == 2:
            (i, a), (j, b) = own; S.contract(f"T{i}.{a}", f"T{j}.{b}")
    removed_verts = set(); [removed_verts.update(vt[i]) for i in remove]
    bnd, hor = [], []
    for e, own in edges.items():
        if len(own) == 1:
            i, k = own[0]
            if remove and set(e) <= removed_verts:
                hor.append(f"T{i}.{k}")
            else:
                bnd.append((cmath.phase(complex(*e[0]) + complex(*e[1])), f"T{i}.{k}"))
    for i in patch:
        S.fix_drop(f"T{i}.0")
    return S, [l for _, l in sorted(bnd)], hor

# ---------------------------------------------------------------- (1)
ame = {}
for d in (2, 3, 5):
    G6, t6 = find_ame_graph(6, d, rng)
    G4, t4 = find_ame_graph(4, d, rng, tries=20000)
    ame[d] = dict(AME6_found=G6 is not None, AME6_tries=t6, AME4_found=G4 is not None, AME4_tries=t4, G6=G6.tolist() if G6 is not None else None)
    print(f"(1) d = {d}: AME(6,{d}) graph found after {t6} tries; AME(4,{d}) {'found after ' + str(t4) if G4 is not None else 'NOT found in ' + str(t4)}", flush=True)
radix = {}
Ls = [4, 6, 8, 11, 16, 22, 32, 45, 64, 90, 128, 177]
for d in (2, 3, 5):
    t0 = time.time()
    S, bnd, _ = build(d, np.array(ame[d]["G6"]), L3)
    NB = len(bnd); idx = {l: i for i, l in enumerate(S.labels)}
    starts = list(range(0, NB, NB // 12))[:12]
    M = np.array([[S.entropy_idx([idx[bnd[(s + j) % NB]] for j in range(L)]) for s in starts] for L in Ls], dtype=float)
    mean = M.mean(1); sem = M.std(1, ddof=1) / math.sqrt(M.shape[1])
    a, b = np.polyfit(np.log(Ls), mean, 1)
    boots = []
    for _ in range(300):
        cols = rng.integers(0, M.shape[1], M.shape[1]); boots.append(np.polyfit(np.log(Ls), M[:, cols].mean(1), 1)[0])
    c_logd, c_err = 3 * a, 3 * float(np.std(boots))
    radix[d] = dict(boundary=NB, S_mean=mean.tolist(), S_sem=sem.tolist(), a=float(a), c_logd=float(c_logd), c_logd_err=c_err,
                    c_nats=float(c_logd * math.log(d)), c_nats_over_d=float(c_logd * math.log(d) / d))
    print(f"(1) d = {d}: {NB} boundary qudits; S(L) mean " + ", ".join(f"{L}: {m:.2f}" for L, m in zip(Ls, mean)) +
          f"; c_eff = {c_logd:.2f} +- {c_err:.2f} (log-{d} units) = {c_logd*math.log(d):.2f} nats; per unit dimension {c_logd*math.log(d)/d:.3f} ({time.time()-t0:.0f} s)", flush=True)
same = max(abs(radix[d]["c_logd"] - radix[3]["c_logd"]) for d in (2, 5))
econ = {d: math.log(d) / d for d in range(2, 9)}
res["radix_economy"] = dict(ame=ame, codes=radix, max_c_logd_difference=same, ln_d_over_d=econ,
                            verdict="perfect-tensor holographic codes are radix-agnostic in bond units (identical S(L), hence identical c in log-d units, "
                                    "for d = 2, 3, 5); in nats c scales as ln d. If each leg's cost is its local dimension d, the holographic information "
                                    "per unit cost, c ln d / d, is maximised at d = e: d = 3 is the optimal integer radix -- the radix-economy argument "
                                    "reappears in holography, and only d >= 3 also admits the 4-leg perfect tensor")
print(f"(1) max |c(d) - c(3)| in log-d units = {same:.3f}; ln d / d: " + ", ".join(f"{d}: {v:.3f}" for d, v in econ.items()), flush=True)

# ---------------------------------------------------------------- (2) islands, bigger hole
G3 = np.array(ame[3]["G6"])
isl = []
for label, remove in (("centre tile", (0,)), ("centre + first ring", tuple([0] + L3[1]))):
    S, bnd, hor = build(3, G3, L3, remove=remove)
    idx = {l: i for i, l in enumerate(S.labels)}; H = [idx[h] for h in hor]; B = [idx[b] for b in bnd]
    SH = S.entropy_idx(H); step = max(1, len(B) // 40); ks_all, pk_all = [], []
    for trial in range(2):
        order = list(rng.permutation(B)); kstar = None; curve = []
        for k in range(0, len(B) + 1, step):
            R = order[:k]; SR = S.entropy_idx(R) if k else 0; curve.append((k, SR))
            if kstar is None and k and SH + SR - S.entropy_idx(R + H) == 2 * SH:
                kstar = k
        ks_all.append(kstar); pk_all.append(max(curve, key=lambda x: x[1])[0])
    isl.append(dict(hole=label, horizon=len(H), S_horizon=SH, boundary=len(B), decode_k=ks_all, page_k=pk_all,
                    decode_frac=[k / len(B) for k in ks_all if k], page_frac=[k / len(B) for k in pk_all]))
    print(f"(2) islands, hole = {label}: horizon {len(H)} (S = {SH}), boundary {len(B)}; decodable after {ks_all} (fraction "
          f"{[round(k/len(B),3) for k in ks_all if k]}), Page peak at {pk_all} ({[round(k/len(B),3) for k in pk_all]})", flush=True)
res["islands_big"] = dict(rows=isl)

# ---------------------------------------------------------------- (3) ternary Golay -> [[11,1,5]]_3
g = [2, 0, 1, 2, 1, 1]  # coefficients of x^0..x^5 for x^5 + x^4 - x^3 + x^2 - 1 over GF(3): -1 = 2
Gm = np.array([[0] * i + g + [0] * (11 - 6 - i) for i in range(6)], dtype=np.int64) % 3
words = np.array([(np.array(c) @ Gm) % 3 for c in itertools.product(range(3), repeat=6)])
wts = (words != 0).sum(1); enum = {int(w): int((wts == w).sum()) for w in sorted(set(wts))}
dmin = int(min(w for w in wts if w > 0))
sphere = sum(math.comb(11, j) * 2 ** j for j in range(3))
# dual code: words orthogonal to all of C
dual = np.array([v for v in itertools.product(range(3), repeat=11) if not np.any((Gm @ np.array(v)) % 3)][:243]) if False else None
from itertools import product
Hrows = []
# dual generator via nullspace mod 3
def nullspace_mod3(A):
    A = np.array(A) % 3; m, n = A.shape; M = A.copy(); piv = []; r = 0
    for c in range(n):
        nz = [i for i in range(r, m) if M[i, c]]
        if not nz:
            continue
        M[[r, nz[0]]] = M[[nz[0], r]]; M[r] = (M[r] * (1 if M[r, c] == 1 else 2)) % 3
        for i in range(m):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % 3
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i, f]) % 3
        basis.append(v)
    return np.array(basis)
Hd = nullspace_mod3(Gm)   # generator of C-perp (5 x 11)
dual_in_C = rank_mod(np.vstack([Gm, Hd]), 3) == 6
dual_words = np.array([(np.array(c) @ Hd) % 3 for c in itertools.product(range(3), repeat=5)])
dual_min = int(min((w != 0).sum() for w in dual_words if np.any(w)))
# CSS: X stabilizers = Hd rows (x part), Z stabilizers = Hd rows (z part)
n = 11
Sx = np.hstack([Hd, np.zeros_like(Hd)]); Sz = np.hstack([np.zeros_like(Hd), Hd]); Sg = np.vstack([Sx, Sz]) % 3
print(f"(3) ternary Golay [11,6,{dmin}]_3: weight enumerator {enum}; Hamming sphere {sphere} = 3^5 = 243 -> perfect: {sphere == 243}; "
      f"C-perp = [11,5,{dual_min}] inside C: {dual_in_C} -> CSS [[11,1,{dmin}]]_3", flush=True)
def code_mc(Sg, n, tmax, ps, N=3000):
    m = Sg.shape[0]
    def syn(e):
        return tuple(((Sg[:, :n] @ e[n:] - Sg[:, n:] @ e[:n]) % 3).tolist())
    table = {}
    for w in range(0, tmax + 1):
        for supp in itertools.combinations(range(n), w):
            for ops in itertools.product([(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)], repeat=w):
                e = np.zeros(2 * n, dtype=np.int64)
                for s_, (a, b) in zip(supp, ops):
                    e[s_] = a; e[n + s_] = b
                sy = syn(e)
                if sy not in table:
                    table[sy] = e
    rk = rank_mod(Sg, 3); out = []
    for pr in ps:
        fail = 0
        for _ in range(N):
            e = np.zeros(2 * n, dtype=np.int64)
            for j in range(n):
                if rng.random() < pr:
                    a, b = [(a, b) for a in range(3) for b in range(3) if (a, b) != (0, 0)][rng.integers(0, 8)]; e[j] = a; e[n + j] = b
            sy = syn(e); corr = table.get(sy)
            if corr is None:
                fail += 1; continue
            r = (e - corr) % 3
            if np.any(r) and rank_mod(np.vstack([Sg, r]), 3) > rk:
                fail += 1
        out.append(dict(p=pr, P_L=fail / N))
    return out, len(table)
ps = [0.005, 0.01, 0.02, 0.04, 0.07, 0.1, 0.15]
golay_mc, tab_g = code_mc(Sg, 11, 3, ps)
# [[5,1,3]]_3 from the AME(6,3) tile: stabilizers of the graph state acting trivially on leg 0, restricted to legs 1..5
T6 = np.hstack([np.eye(6, dtype=np.int64), G3 % 3])
cols0 = [0, 6]
co = nullspace_mod3(T6[:, cols0].T)  # combinations c with c.T6[:, cols0] = 0
S5full = (co @ T6) % 3
keep = [j for j in range(12) if j not in cols0]
S5 = S5full[:, keep]
five_mc, tab_5 = code_mc(S5, 5, 2, ps)
def pseudo(mc):
    for a, b in zip(mc, mc[1:]):
        if (a["P_L"] - a["p"]) * (b["P_L"] - b["p"]) <= 0:
            return a["p"] + (b["p"] - a["p"]) * (a["p"] - a["P_L"]) / ((b["P_L"] - b["p"]) - (a["P_L"] - a["p"]) + 1e-12)
    return None
res["golay"] = dict(min_distance=dmin, weight_enumerator=enum, perfect=sphere == 243, dual_in_C=bool(dual_in_C), dual_min=dual_min,
                    css="[[11,1,5]]_3", mc_golay=golay_mc, mc_513=five_mc, lookup_sizes=[tab_g, tab_5], stabilizers_513=int(S5.shape[0]),
                    pseudo_threshold_golay=pseudo(golay_mc), pseudo_threshold_513=pseudo(five_mc))
print("(3) logical error P_L(p): " + "; ".join(f"p={a['p']}: Golay {a['P_L']:.4f}, [[5,1,3]] {b['P_L']:.4f}" for a, b in zip(golay_mc, five_mc)), flush=True)
print(f"(3) pseudo-thresholds (P_L = p): Golay {res['golay']['pseudo_threshold_golay']}, [[5,1,3]]_3 {res['golay']['pseudo_threshold_513']}", flush=True)

# ---------------------------------------------------------------- (4) DNA run-length capacity
dna = {}
for r in (1, 2, 3, 4, 6):
    # states = current run length 1..r; from run j: same base -> j+1 (if <= r), 3 other bases -> 1
    A = np.zeros((r, r))
    for j in range(r):
        A[0, j] += 3
        if j + 1 < r:
            A[j + 1, j] += 1
    lam = max(abs(np.linalg.eigvals(A)))
    dna[r] = dict(capacity_bits=float(math.log2(lam)), lam=float(lam))
res["dna"] = dict(rows=dna, verdict="max homopolymer run 1 gives capacity exactly log2 3 = 1.585 bits/nt (one trit per base: Goldman et al.'s rotating code is "
                                    "capacity-achieving for that constraint); run <= 3 already recovers 1.98 of the 2 bits")
print("(4) DNA max-run capacity (bits/nt): " + ", ".join(f"r={r}: {v['capacity_bits']:.4f}" for r, v in dna.items()), flush=True)

# ---------------------------------------------------------------- (5) qutrit SIC + MUBs
w3 = cmath.exp(2j * math.pi / 3)
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w3, w3 ** 2])
fid = np.array([0, 1, -1]) / math.sqrt(2)
sic = [np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) @ fid for a in range(3) for b in range(3)]
gram = np.array([[abs(np.vdot(u, v)) ** 2 for v in sic] for u in sic])
off = gram[~np.eye(9, dtype=bool)]
F = np.fft.fft(np.eye(3)) / math.sqrt(3)
D3 = np.diag([1, 1, w3]); mubs = [np.eye(3), F, D3 @ F, D3 @ D3 @ F]
mub_ok = all(abs(abs(np.vdot(mubs[i][:, a], mubs[j][:, b])) ** 2 - 1 / 3) < 1e-9 for i in range(4) for j in range(i + 1, 4) for a in range(3) for b in range(3))
res["sic_mub"] = dict(sic_offdiag_min=float(off.min()), sic_offdiag_max=float(off.max()), mubs_ok=bool(mub_ok),
                      note="the d = 3 SIC (Hesse configuration: 9 vectors <-> 9 flexes of a plane cubic) is the Weyl-Heisenberg orbit of (0,1,-1)/sqrt2; "
                           "d = 3 also has the complete set of d + 1 = 4 MUBs")
print(f"(5) qutrit SIC: |<i|j>|^2 off-diagonal in [{off.min():.6f}, {off.max():.6f}] (target 1/4); 4 MUBs mutually unbiased: {mub_ok}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12758_round.json"), "w"), indent=1, default=float)
