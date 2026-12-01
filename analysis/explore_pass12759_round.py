"""Pass 12759.
 (1) Golay codes head to head: qutrit [[11,1,5]]_3 (CSS of the perfect ternary Golay code) vs qubit [[23,1,7]]_2 (CSS of the perfect binary Golay
     code), depolarizing noise, lookup decoders to weight 3; pseudo-thresholds (P_L = p, the concatenation fixed point in code capacity) and
     logical error per encoded bit and per physical level.
 (2) Symmetry: monomial automorphism group of the tetracode [4,2,3]_3 (the AME(4,3) tile's code) by brute force over 4! x 2^4 monomials; compare
     with GL(2,3) (order 48) and the Hesse group 216 = 9 x |SL(2,3)| (single-qutrit Clifford group mod phases, the symmetry of the qutrit SIC).
 (3) Bus energy: transition energy E ~ (Delta V)^2 on a fixed-swing link; NRZ (2 levels) vs i.i.d. PAM3 vs PAM3 constrained to forbid full-swing
     (-1 <-> +1) transitions (max-entropic Markov chain): bits/symbol, energy/symbol, energy/bit.  Also BitNet-like weight statistics
     (P(0) = 0.4).
 (4) Hardware radix test: published two-qudit gate errors (qubit CZ ~0.3%, qutrit CZ-dagger 2.7% [Goss et al. 2022]; ququart assumed ~6%):
     error per bit eps/log2 d, implied scaling eps ~ d^k, and the qutrit break-even error.
 (5) Figures for the paper draft (analysis/figures/pass12759_*.png).
usage: py -3 analysis/explore_pass12759_round.py"""
import json, math, os, sys, itertools, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
res = {}
rng = np.random.default_rng(12759)

def nullspace_mod(A, d):
    A = np.array(A) % d; m, n = A.shape; M = A.copy(); piv = []; r = 0
    for c in range(n):
        nz = [i for i in range(r, m) if M[i, c]]
        if not nz:
            continue
        M[[r, nz[0]]] = M[[nz[0], r]]; M[r] = (M[r] * pow(int(M[r, c]), d - 2, d)) % d
        for i in range(m):
            if i != r and M[i, c]:
                M[i] = (M[i] - M[i, c] * M[r]) % d
        piv.append(c); r += 1
    basis = []
    for f in [c for c in range(n) if c not in piv]:
        v = np.zeros(n, dtype=np.int64); v[f] = 1
        for i, pc in enumerate(piv):
            v[pc] = (-M[i, f]) % d
        basis.append(v)
    return np.array(basis)
def cyclic_gen(g, n):
    k = n - (len(g) - 1)
    return np.array([[0] * i + g + [0] * (n - len(g) - i) for i in range(k)], dtype=np.int64)
def css_from(Gm, d):
    Hd = nullspace_mod(Gm, d); n = Gm.shape[1]
    return np.vstack([np.hstack([Hd, 0 * Hd]), np.hstack([0 * Hd, Hd])]) % d
def mc(Sg, n, d, tmax, ps, N):
    paulis = [(a, b) for a in range(d) for b in range(d) if (a, b) != (0, 0)]
    def syn(e):
        return ((Sg[:, :n] @ e[n:] - Sg[:, n:] @ e[:n]) % d).tobytes()
    table = {}
    for w in range(tmax + 1):
        for supp in itertools.combinations(range(n), w):
            for ops in itertools.product(paulis, repeat=w):
                e = np.zeros(2 * n, dtype=np.int64)
                for s_, (a, b) in zip(supp, ops):
                    e[s_] = a; e[n + s_] = b
                table.setdefault(syn(e), e)
    rk = rank_mod(Sg, d); out = []
    for p in ps:
        fail = 0
        for _ in range(N):
            e = np.zeros(2 * n, dtype=np.int64)
            hit = np.nonzero(rng.random(n) < p)[0]
            for j in hit:
                a, b = paulis[rng.integers(0, len(paulis))]; e[j] = a; e[n + j] = b
            c = table.get(syn(e))
            if c is None:
                fail += 1; continue
            r = (e - c) % d
            if np.any(r) and rank_mod(np.vstack([Sg, r]), d) > rk:
                fail += 1
        out.append(dict(p=p, P_L=fail / N))
    return out, len(table)
def crossing(rows):
    for a, b in zip(rows, rows[1:]):
        fa, fb = a["P_L"] - a["p"], b["P_L"] - b["p"]
        if fa <= 0 <= fb:
            return a["p"] + (b["p"] - a["p"]) * (-fa) / (fb - fa + 1e-15)
    return None

# (1)
G3 = cyclic_gen([2, 0, 1, 2, 1, 1], 11) % 3
G2 = cyclic_gen([1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 1], 23) % 2   # x^11 + x^10 + x^6 + x^5 + x^4 + x^2 + 1
for G, d in ((G3, 3), (G2, 2)):
    k = G.shape[0]; assert rank_mod(G, d) == k
S3 = css_from(G3, 3); S2 = css_from(G2, 2)
ps = [0.02, 0.05, 0.08, 0.11, 0.14, 0.17, 0.20, 0.25]
mc3, t3 = mc(S3, 11, 3, 3, ps, 2500)
mc2, t2 = mc(S2, 23, 2, 3, ps, 2500)
x3, x2 = crossing(mc3), crossing(mc2)
res["golay_duel"] = dict(qutrit=dict(code="[[11,1,5]]_3", stabilizers=int(S3.shape[0]), table=t3, mc=mc3, pseudo_threshold=x3,
                                     physical_levels=11 * 3, encoded_bits=math.log2(3)),
                         qubit=dict(code="[[23,1,7]]_2", stabilizers=int(S2.shape[0]), table=t2, mc=mc2, pseudo_threshold=x2,
                                    physical_levels=23 * 2, encoded_bits=1.0))
print("(1) P_L(p): " + "; ".join(f"p={a['p']}: qutrit Golay {a['P_L']:.4f}, qubit Golay {b['P_L']:.4f}" for a, b in zip(mc3, mc2)), flush=True)
print(f"(1) pseudo-thresholds: qutrit [[11,1,5]] {x3}, qubit [[23,1,7]] {x2}; physical levels 33 vs 46, encoded bits 1.585 vs 1", flush=True)

# (2) tetracode automorphisms
T = np.array([[1, 0, 1, 1], [0, 1, 1, 2]]) % 3
code = set(tuple(((np.array(c) @ T) % 3).tolist()) for c in itertools.product(range(3), repeat=2))
auts = 0
for perm in itertools.permutations(range(4)):
    for sc in itertools.product((1, 2), repeat=4):
        img = set(tuple((sc[j] * w[perm[j]]) % 3 for j in range(4)) for w in code)
        if img == code:
            auts += 1
res["tetracode_symmetry"] = dict(code_size=len(code), monomial_automorphisms=auts, GL23=48, SL23=24, hesse=216,
                                 verdict="the tetracode (= the AME(4,3) tile's code) has a monomial automorphism group of order 48 = |GL(2,3)|; its index-2 "
                                         "subgroup SL(2,3) (order 24) is the symplectic part of the Hesse group 216 = 9 x 24 (the single-qutrit Clifford group "
                                         "mod phases, which is the symmetry of the qutrit SIC): the holographic tile and the SIC share the SL(2,3) core")
print(f"(2) tetracode: {len(code)} codewords; monomial automorphisms = {auts} (|GL(2,3)| = 48; Hesse group 216 = 9 x |SL(2,3)| = 9 x 24)", flush=True)

# (3) bus energy (swing normalised to 1)
def chain_stats(levels, A, P=None):
    A = np.array(A, float)
    if P is None:  # max-entropic chain on adjacency A
        w, V = np.linalg.eig(A); i = np.argmax(w.real); lam = w[i].real; r = np.abs(V[:, i].real)
        P = A * r[None, :] / (lam * r[:, None]); H = math.log2(lam)
    else:
        H = None
    w, V = np.linalg.eig(P.T); pi = np.abs(V[:, np.argmax(w.real)].real); pi /= pi.sum()
    E = float(sum(pi[i] * P[i, j] * (levels[i] - levels[j]) ** 2 for i in range(len(levels)) for j in range(len(levels))))
    if H is None:
        H = float(-sum(pi[i] * P[i, j] * math.log2(P[i, j]) for i in range(len(levels)) for j in range(len(levels)) if P[i, j] > 0))
    return H, E
bus = {}
bus["NRZ (0, 1)"] = chain_stats([0, 1], [[1, 1], [1, 1]])
bus["PAM3 iid (0, 1/2, 1)"] = chain_stats([0, 0.5, 1], [[1, 1, 1], [1, 1, 1], [1, 1, 1]])
bus["PAM3 no full swing"] = chain_stats([0, 0.5, 1], [[1, 1, 0], [1, 1, 1], [0, 1, 1]])
pw = np.array([0.3, 0.4, 0.3]); Pb = np.tile(pw, (3, 1))
bus["PAM3 BitNet weights iid (P0 = 0.4)"] = chain_stats([0, 0.5, 1], None, Pb)
rows = {k: dict(bits_per_symbol=h, energy_per_symbol=e, energy_per_bit=e / h) for k, (h, e) in bus.items()}
res["bus_energy"] = dict(rows=rows, verdict="at fixed swing, PAM3 halves-and-more the transition energy per bit vs NRZ (0.21 vs 0.50); forbidding full-swing "
                                            "transitions keeps 80% of the PAM3 capacity (log2(1+sqrt2) = 1.27 b/sym) and cuts energy per bit further -- the "
                                            "opposite of the DNA no-repeat rule (which forbids staying), a 'no-jump' constrained code is the energy-optimal one")
for k, v in rows.items():
    print(f"(3) {k:36s}: {v['bits_per_symbol']:.3f} b/sym, E/sym {v['energy_per_symbol']:.3f}, E/bit {v['energy_per_bit']:.3f}", flush=True)

# (4) hardware radix test
hw = {2: 0.003, 3: 0.027, 4: 0.06}
kexp = math.log(hw[3] / hw[2]) / math.log(1.5)
rows4 = {d: dict(eps=e, eps_per_bit=e / math.log2(d)) for d, e in hw.items()}
res["hardware_radix"] = dict(rows=rows4, implied_exponent=kexp, qutrit_breakeven_eps=hw[2] * math.log2(3),
                             sources="qubit CZ ~99.7% (state of the art 2024-26); qutrit CZ-dagger 97.3(1)% (Goss et al., Nat. Commun. 2022); ququart ~94% assumed",
                             verdict="per encoded bit, today's qutrit two-qudit gates are ~6x worse than qubit gates (eps grows ~d^5.4, far faster than the ~d "
                                     "cost assumed by radix economy); the qutrit wins per bit only below ~0.48% two-qutrit error -- the radix-economy optimum is "
                                     "a statement about ideal resources, which current hardware does not yet realise")
print("(4) error per bit: " + ", ".join(f"d={d}: {v['eps_per_bit']:.4f}" for d, v in rows4.items()) +
      f"; implied eps ~ d^{kexp:.1f}; qutrit break-even two-qutrit error {hw[2]*math.log2(3)*100:.2f}%", flush=True)

# (5) figures
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
figdir = os.path.join(HERE, "figures"); os.makedirs(figdir, exist_ok=True)
D58 = json.load(open(os.path.join(ROOT, "data", "explore_pass12758_round.json")))
D56 = json.load(open(os.path.join(ROOT, "data", "explore_pass12756_round.json")))
Ls = [4, 6, 8, 11, 16, 22, 32, 45, 64, 90, 128, 177]
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for d, mk in (("2", "o"), ("3", "s"), ("5", "^")):
    c = D58["radix_economy"]["codes"][d]
    ax[0].errorbar(np.log(Ls), c["S_mean"], yerr=c["S_sem"], fmt=mk, label=f"d = {d}: c = {c['c_logd']:.2f} ± {c['c_logd_err']:.2f}", capsize=2)
ax[0].set_xlabel("ln L"); ax[0].set_ylabel("S(L) [log d units]"); ax[0].set_title("{5,4} three-ring perfect-tensor codes"); ax[0].legend(fontsize=8)
ds = np.linspace(1.5, 8, 200); ax[1].plot(ds, np.log(ds) / ds, "-")
for d in (2, 3, 5):
    c = D58["radix_economy"]["codes"][str(d)]; ax[1].plot(d, c["c_nats_over_d"] / (3 * 2.27), "o")
ax[1].axvline(math.e, ls=":"); ax[1].set_xlabel("local dimension d"); ax[1].set_ylabel("ln d / d  (dots: c ln d / d, rescaled)")
ax[1].set_title("holographic radix economy")
fig.tight_layout(); fig.savefig(os.path.join(figdir, "pass12759_radix_economy.png"), dpi=130); plt.close(fig)
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for key, lab in (("HaPPY_54_one_ring", "{5,4} one ring (N = 25)"), ("random_graph", "random GF(3) graph (N = 25)")):
    pc = D56["page_curves"][key]; ax[0].plot(pc["k"], pc["S"], "-o", ms=3, label=lab)
ax[0].set_xlabel("qutrits radiated k"); ax[0].set_ylabel("S(R) [trits]"); ax[0].set_title("Page curves"); ax[0].legend(fontsize=8)
for a_, lab in ((mc3, "qutrit [[11,1,5]]"), (mc2, "qubit [[23,1,7]]")):
    ax[1].plot([r["p"] for r in a_], [r["P_L"] for r in a_], "-o", label=lab)
ax[1].plot(ps, ps, "k:", label="P_L = p"); ax[1].set_xlabel("physical error p"); ax[1].set_ylabel("logical error P_L"); ax[1].set_yscale("log")
ax[1].set_title("perfect Golay codes, depolarizing, lookup decoding"); ax[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig(os.path.join(figdir, "pass12759_page_golay.png"), dpi=130); plt.close(fig)
res["figures"] = ["analysis/figures/pass12759_radix_economy.png", "analysis/figures/pass12759_page_golay.png"]
print("(5) figures written: " + ", ".join(res["figures"]), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12759_round.json"), "w"), indent=1, default=float)
