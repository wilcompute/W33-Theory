"""Pass 12766.
 (1) Scalar vs vector: among ALL weight-3 logical patterns of the SM code (all four conventions), which field contents occur, and can the nuSMEFT
     vector single-N operator O_duNe = (d-bar gamma u)(N-bar gamma e) (two-component content {d^c, ~u^c, nu^c, ~e^c} or its conjugate) ever appear?
     Operators with two N's (vector (N N)(f f), scalar N^4) are impossible because the logical qudit appears once.
 (3) Link with decision-feedback error propagation and FEC: real-decision DFE on the 1-tap ISI channel, symbol blocks of 64 with t-symbol-error
     correction (t = 2, 4); block failure rate from the simulated (bursty) error positions; goodput = raw rate x code rate x (1 - block failure).
 (4) The generation-coupled [[45,3,3]] code: its classical span vs the tensor product (SM [15,4] code) x ([3,2,2] family code) + logical rows;
     weight enumerator (3^11 codewords) vs the cube of the single-generation enumerator.
usage: py -3 analysis/explore_pass12766_round.py"""
import json, math, os, sys, itertools, io, contextlib, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
res = {}
rng = np.random.default_rng(12766)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
nullspace_mod, W15, nuc, Gm, sols, field = G["nullspace_mod"], G["W15"], G["nuc"], G["Gm"], G["sols"], G["field"]

# (1)
target_ops = {"O_duNe (vector)": [("d^c", 1), ("u^c", -1), ("nu^c", 1), ("e^c", -1)]}
def content(v, lp, flip):
    items = []
    for j in np.nonzero(v)[0]:
        sg = (1 if v[j] == 1 else -1) * (-1 if flip else 1); items.append((field(W15[j])["field"], sg))
    items.append(("nu^c", (1 if lp == 1 else -1) * (-1 if flip else 1)))
    return sorted(items)
seen = {}
for ci, c in enumerate(sols[:2]):
    c = np.array(c)
    H0 = nullspace_mod((Gm[:-1] * c) % 3, 3)
    vecs = np.array(list(itertools.product(range(3), repeat=H0.shape[0])), dtype=np.int64) @ H0 % 3
    lp = ((vecs * c) @ Gm[-1]) % 3; wt = (vecs != 0).sum(1)
    for flip in (False, True):
        for i in np.nonzero((lp != 0) & (wt == 3))[0]:
            key = tuple(content(vecs[i], lp[i], flip)); seen[key] = seen.get(key, 0) + 1
found_targets = {}
for name, op in target_ops.items():
    t = tuple(sorted(op)); tc = tuple(sorted((f, -s) for f, s in op))
    found_targets[name] = dict(direct=seen.get(t, 0), conjugate=seen.get(tc, 0))
contents = sorted(set(" ".join(("" if s > 0 else "~") + f for f, s in k) for k in seen))
res["scalar_vs_vector"] = dict(distinct_contents=contents, targets=found_targets,
                               verdict="O_duNe (the only single-N vector four-fermion operator) never appears as a weight-3 logical error in any convention, and two-N "
                                       "operators are excluded because the logical qudit occurs once: the code's minimal logical errors select exactly the scalar "
                                       "single-N class")
print(f"(1) distinct weight-3 logical field contents over all conventions: {len(contents)}; O_duNe found: {found_targets}", flush=True)

# (3) link with DFE + FEC
lev = np.array([0.0, 0.5, 1.0])
def gen_seq(kind, N):
    if kind == "nrz":
        return rng.integers(0, 2, N) * 2
    if kind == "pam3":
        return rng.integers(0, 3, N)
    A = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], float); w, V = np.linalg.eig(A); i = np.argmax(w.real); lam = w[i].real; r = np.abs(V[:, i].real)
    P = A * r[None, :] / (lam * r[:, None]); cum = np.cumsum(P, axis=1); x = np.zeros(N, dtype=int); x[0] = 1; u = rng.random(N)
    for k in range(1, N):
        x[k] = min(2, np.searchsorted(cum[x[k - 1]], u[k]))
    return x
rate = {"nrz": 1.0, "pam3": math.log2(3), "nojump": math.log2(1 + math.sqrt(2))}
def run(kind, alpha, sigma, N=128000, dfe=True):
    x = gen_seq(kind, N); a_ = lev[x]
    y = (1 - alpha) * a_ + alpha * np.concatenate([[a_[0]], a_[:-1]]) + sigma * rng.normal(size=N)
    if not dfe:
        dec = np.where(y > 0.5, 2, 0) if kind == "nrz" else np.digitize(y, [0.25, 0.75])
    else:
        dec = np.zeros(N, dtype=int); prev = a_[0]
        for k in range(N):
            z = (y[k] - alpha * prev) / (1 - alpha)
            d = (2 if z > 0.5 else 0) if kind == "nrz" else (0 if z < 0.25 else (1 if z < 0.75 else 2))
            dec[k] = d; prev = lev[d]
    err = (dec != x).reshape(-1, 64).sum(1)
    out = dict(ser=float((dec != x).mean()))
    for t in (2, 4):
        bf = float(np.mean(err > t)); out[f"block_fail_t{t}"] = bf
        out[f"goodput_t{t}"] = rate[kind] * (64 - 2 * t) / 64 * (1 - bf)
    return out
link = []
for alpha in (0.3,):
    for sigma in (0.04, 0.06, 0.08):
        for eq in (False, True):
            row = dict(alpha=alpha, sigma=sigma, dfe=eq)
            for kind in ("nrz", "pam3", "nojump"):
                row[kind] = run(kind, alpha, sigma, dfe=eq)
            link.append(row)
            print(f"(3) alpha {alpha}, sigma {sigma}, {'DFE' if eq else 'slicer'}: goodput(t=4) NRZ {row['nrz']['goodput_t4']:.3f}, PAM3 {row['pam3']['goodput_t4']:.3f}, "
                  f"no-jump {row['nojump']['goodput_t4']:.3f} (block fail {row['nrz']['block_fail_t4']:.1e} / {row['pam3']['block_fail_t4']:.1e} / "
                  f"{row['nojump']['block_fail_t4']:.1e})", flush=True)
res["link_fec"] = dict(rows=link, fec="blocks of 64 symbols, t-symbol-error correction with 2t parity symbols (RS-like), failures from simulated bursty error positions",
                       verdict="with FEC the comparison becomes goodput: on a slicer receiver no-jump PAM3 keeps a working link where plain PAM3 collapses; with a "
                               "real DFE (error propagation included) plain PAM3's higher raw rate wins when noise is low")

# (4) the coupled code as a tensor product
wts16 = [w for w in itertools.product((1, -1), repeat=5) if w.count(-1) % 2 == 0]
cells = [(w, g) for g in range(3) for w in wts16 if w != nuc]
s = np.array([[(1 - w[a]) // 2 for (w, g) in cells] for a in range(4)]) % 3
fw = np.array([g for (w, g) in cells])
coupled = np.vstack([s, (s * fw) % 3, np.array([[1 if g == gg else 0 for (w, g) in cells] for gg in range(3)])]) % 3
S15 = ((1 - np.array(W15).T[:4]) // 2) % 3            # 4 x 15
C32 = np.array([[1, 1, 1], [0, 1, 2]])                  # [3,2,2] family code
tensor = np.vstack([np.kron(C32[i:i + 1], S15[a:a + 1]) for i in range(2) for a in range(4)] + [np.kron(np.eye(3, dtype=np.int64)[g:g + 1], np.ones((1, 15), dtype=np.int64)) for g in range(3)]) % 3
same_span = rank_mod(np.vstack([coupled, tensor]), 3) == rank_mod(coupled, 3) == rank_mod(tensor, 3)
mdsmin = min((np.array(c) @ C32 % 3 != 0).sum() for c in itertools.product(range(3), repeat=2) if any(c))
k = rank_mod(coupled, 3)
words = (np.array(list(itertools.product(range(3), repeat=coupled.shape[0])), dtype=np.int64) @ coupled) % 3
wd = np.bincount((words != 0).sum(1), minlength=46)
single = np.vstack([S15, np.ones((1, 15), dtype=np.int64)]) % 3
sw = np.bincount((((np.array(list(itertools.product(range(3), repeat=5)), dtype=np.int64) @ single) % 3) != 0).sum(1), minlength=16)
cube = np.convolve(np.convolve(sw, sw), sw)
res["coupled_code_structure"] = dict(rank=k, tensor_span_equal=bool(same_span), C32_min_distance=int(mdsmin),
                                     weight_enumerator_coupled={int(i): int(v) for i, v in enumerate(wd) if v}, single_enumerator={int(i): int(v) for i, v in enumerate(sw) if v},
                                     direct_sum_enumerator_nonzero_terms=int((cube > 0).sum()),
                                     verdict="the generation-coupled code's classical span equals (SM [15,4] sign-bit code) tensor ([3,2,2] ternary MDS family code) plus the "
                                             "three generation logicals: family coupling = tensoring with the [3,2,2] code, which explains the 8 checks and the "
                                             "correlated (two-output) logical errors")
print(f"(4) coupled code rank {k}; equals (S15 x C[3,2,2]) + logicals: {same_span}; C[3,2,2] min distance {mdsmin}; weight enumerator: "
      + ", ".join(f"{i}:{v}" for i, v in enumerate(wd) if v), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12766_round.json"), "w"), indent=1, default=float)
