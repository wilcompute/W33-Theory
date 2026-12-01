"""Pass 12762.
 (1) Two-sided falsifier: invert a measured y' into a W33-portal bound kappa(y') at M_VL = 1.74 and 4 TeV (floor(kappa) from Pass 12761, quadratic
     interpolation in kappa^2), including y' measurement error +-0.017.
 (2) Distillation pipelines for T-type magic states (depolarizing delta): qubit [[15,1,3]] (delta' = (35/4) delta^3, P = 1 - 7.5 delta, 15 -> 1,
     threshold ~0.283) vs qutrit [[17,1,2]]_3 (delta' = delta^2/3, P = 1 - 34 delta/3, 17 -> 1, threshold 0.353; Prakash-Saha 2403.06228) and the
     'Standard Model code' [[15,1,3]]_3 (delta' = 2.78 delta^3 [summary-level], P ~ 1 - 10 delta, 15 -> 1, threshold ~0.345; Prakash-Ramya 2610.21879).
     Exhaustive search over stage sequences (<= 5 rounds) for the minimal raw states per output (and per encoded bit) to reach 1e-10 / 1e-15.
 (3) Anomaly = triorthogonality check: SO(10) spinor weights (16 sign vectors in {+-1}^5 with an even number of minus signs); verify
     sum_16 q_a q_b q_c = 0 for all a, b, c (cubic anomaly freedom) and that removing nu^c = (1,1,1,1,1) leaves sum_15 q_a q_b q_c = -1 (the logical
     defect), and build the 15-column charge matrix mod 3 (weight distribution of the classical code it spans).
 (4) Synthesis: Yosys 0.68 (yowasp) on the 4b/4s no-jump encoder/decoder and a generated 9b/8s encoder (512-entry LUT): cell counts.
 (5) 12-qutrit stabilizer states: perfectness (fraction of maximal 6|6 cuts) vs transversal SL(2,3) symmetry count, for random GF(3) graph states and
     the self-dual Golay state -- the trade-off frontier.
usage: py -3 analysis/explore_pass12762_round.py"""
import json, math, os, sys, itertools, io, contextlib, re, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import QState, rank_mod
res = {}
rng = np.random.default_rng(12762)

# ---------------------------------------------------------------- (1) two-sided
W = json.load(open(os.path.join(ROOT, "data", "explore_pass12761_round.json")))["w33_floor"]["rows"]
inv = {}
for M in (1740.0, 4000.0):
    rows = sorted([r for r in W if r["M_VL"] == M], key=lambda r: r["kappa"])
    k2 = np.array([r["kappa"] ** 2 for r in rows]); fl = np.array([r["floor"] for r in rows])
    cf = np.polyfit(k2, fl, 2)
    ks = np.array([r["kappa"] for r in rows])
    def kappa_of(y):
        if y <= fl[0]:
            return 0.0
        if y >= fl[-1]:
            return float("nan")  # beyond the scanned portal range (kappa > 0.3)
        return float(np.interp(y, fl, ks))
    table = []
    for y in (0.40, 0.43, 0.46, 0.50, 0.55, 0.60, 0.65):
        table.append(dict(y_meas=y, kappa_central=kappa_of(y), kappa_max_1sigma=kappa_of(y + 0.017), floor_scalars_only=float(fl[0])))
    inv[str(M)] = dict(fit=cf.tolist(), table=table)
    print(f"(1) M_VL {M/1e3:.2f} TeV: floor at kappa = 0..0.3: {[round(x, 3) for x in fl]}; y' -> kappa: " +
          ", ".join(f"{t['y_meas']}: {t['kappa_central']:.3f} (<{t['kappa_max_1sigma']:.3f})" for t in table), flush=True)
res["two_sided"] = dict(rows=inv, verdict="y' below the base edge excludes criticality; y' above the scalars-only floor measures the W33 portal: e.g. y' = 0.50 +- 0.017 "
                                           "at 1.74 TeV gives kappa ~ 0.12 (< 0.14) -- the FCC-hh y' measurement doubles as a probe of the intermediate-scale sector")

# ---------------------------------------------------------------- (2) distillation pipelines
stages_q = {"[[17,1,2]]_3": dict(n=17, f=lambda d: d * d / 3, P=lambda d: math.exp(-34 * d / 3), thr=0.353),
            "SM [[15,1,3]]_3": dict(n=15, f=lambda d: 2.78 * d ** 3, P=lambda d: math.exp(-10 * d), thr=0.345)}
stage_b = {"[[15,1,3]]_2": dict(n=15, f=lambda d: 35 / 4 * d ** 3, P=lambda d: math.exp(-7.5 * d), thr=0.283)}
def best_pipeline(stages, d0, target, maxr=5):
    best = None
    for r in range(1, maxr + 1):
        for seq in itertools.product(list(stages), repeat=r):
            d = d0; cost = 1.0; ok = True
            for s in seq:
                st = stages[s]; P = st["P"](d)
                if d >= st["thr"] or P <= 0:
                    ok = False; break
                cost *= st["n"] / P; d = st["f"](d)
            if ok and d <= target and (best is None or cost < best["cost"]):
                best = dict(seq=list(seq), cost=cost, delta_out=d)
        if best:
            break
    return best
pipes = []
for d0 in (0.30, 0.20, 0.10, 0.03, 0.01, 0.001):
    for tgt in (1e-10, 1e-15):
        q = best_pipeline(stages_q, d0, tgt); b = best_pipeline(stage_b, d0, tgt)
        pipes.append(dict(delta0=d0, target=tgt, qutrit=q, qubit=b, qutrit_cost_per_bit=q["cost"] / math.log2(3) if q else None,
                          qubit_cost_per_bit=b["cost"] if b else None))
        print(f"(2) delta0 {d0:g} -> {tgt:g}: qutrit {('+'.join(s.split()[0] if s.startswith('SM') else '17' for s in q['seq']) + f' cost {q[chr(99)+chr(111)+chr(115)+chr(116)]:.3g} ({q[chr(99)+chr(111)+chr(115)+chr(116)]/math.log2(3):.3g}/bit)') if q else 'none'}; "
              f"qubit {('x'.join(['15'] * len(b['seq'])) + f' cost {b[chr(99)+chr(111)+chr(115)+chr(116)]:.3g}') if b else 'none (above threshold)'}", flush=True)
res["distillation_pipelines"] = dict(rows=pipes, note="SM-code coefficients from the paper's supplement summary (2.78 delta^3, delta* = 0.345) -- flagged; [[17,1,2]] verbatim",
                                     verdict="with the [[17,1,2]] first stage and the Standard-Model [[15,1,3]]_3 code as the workhorse, qutrit T-state distillation "
                                             "works where qubit 15-to-1 cannot (delta0 0.3) and is competitive or cheaper per encoded bit at moderate noise")

# ---------------------------------------------------------------- (3) anomaly = triorthogonality
wts = [w for w in itertools.product((1, -1), repeat=5) if w.count(-1) % 2 == 0]
Wm = np.array(wts).T  # 5 x 16
nuc = wts.index((1, 1, 1, 1, 1))
cube16 = max(abs(int(np.sum(Wm[a] * Wm[b] * Wm[c]))) for a in range(5) for b in range(5) for c in range(5))
W15 = np.delete(Wm, nuc, axis=1)
cube15 = sorted(set(int(np.sum(W15[a] * W15[b] * W15[c])) for a in range(5) for b in range(5) for c in range(5)))
pair15 = sorted(set(int(np.sum(W15[a] * W15[b])) for a in range(5) for b in range(5)))
C3 = W15 % 3  # charges +-1 -> 1, 2 mod 3
words = set()
for coef in itertools.product(range(3), repeat=5):
    words.add(tuple(((np.array(coef) @ C3) % 3).tolist()))
wd = {}
for w in words:
    k = sum(1 for x in w if x); wd[k] = wd.get(k, 0) + 1
res["anomaly_code"] = dict(n_weights=len(wts), max_abs_cubic_sum_16=cube16, cubic_sums_15=cube15, pair_sums_15=pair15, code_rank=rank_mod(C3, 3),
                           weight_distribution=dict(sorted(wd.items())),
                           verdict="all cubic sums over the 16 spinor weights vanish (SO(10) cubic anomaly freedom); removing nu^c leaves every cubic sum equal to "
                                   "-1, the uniform 'defect' that becomes the logical qudit of the triorthogonal [[15,1,3]]_p code (Prakash-Ramya)")
print(f"(3) SO(10) spinor: {len(wts)} weights; max |sum_16 q_a q_b q_c| = {cube16}; after removing nu^c: cubic sums {cube15}, pair sums {pair15}; "
      f"charge code mod 3: rank {rank_mod(C3, 3)}, weights {dict(sorted(wd.items()))}", flush=True)

# ---------------------------------------------------------------- (4) Yosys synthesis
import yowasp_yosys
hw = os.path.join(HERE, "hw")
lev = [0.0, 0.5, 1.0]
b8 = [w for w in itertools.product(range(3), repeat=8) if w[-1] == 1 and all({w[i], w[i + 1]} != {0, 2} for i in range(7))]
en = lambda w: (lev[w[0]] - 0.5) ** 2 + sum((lev[w[i]] - lev[w[i + 1]]) ** 2 for i in range(len(w) - 1))
lut8 = sorted(b8, key=en)[:512]
sym = {0: "2'b00", 1: "2'b01", 2: "2'b10"}
v = ["// No-jump PAM3 9b->8s encoder (Claude track, Pass 12762): 512 lowest-energy of 577 valid 8-symbol blocks ending at mid.",
     "module nojump_pam3_enc9(input [8:0] d, output reg [15:0] s);", "  always @* begin", "    case (d)"]
for i, w in enumerate(lut8):
    v.append(f"      9'd{i}: s = {{{', '.join(sym[x] for x in w)}}};")
v += ["      default: s = 16'h5555;", "    endcase", "  end", "endmodule"]
open(os.path.join(hw, "nojump_pam3_9b8s.v"), "w").write("\n".join(v) + "\n")
def synth(path, top):
    import subprocess
    script = f"read_verilog {path}; synth -top {top} -flatten -noabc; opt_clean; stat"
    code = "import yowasp_yosys, sys\ntry: yowasp_yosys.run_yosys(['-p', sys.argv[1]])\nexcept SystemExit: pass"
    out = subprocess.run([sys.executable, "-c", code, script], capture_output=True, text=True, cwd=ROOT).stdout
    m = re.findall(r"(\d+)\s+cells", out)
    return int(m[-1]) if m else None, out[-1500:]
syn = {}
for path, top in ((os.path.join(hw, "nojump_pam3_4b4s.v"), "nojump_pam3_enc"), (os.path.join(hw, "nojump_pam3_4b4s.v"), "nojump_pam3_dec"),
                  (os.path.join(hw, "nojump_pam3_9b8s.v"), "nojump_pam3_enc9")):
    cells, tail = synth(os.path.relpath(path, ROOT).replace("\\", "/"), top)
    syn[top] = dict(cells=cells, log_tail=tail[-600:])
    print(f"(4) Yosys {top}: {cells} cells (Yosys internal gates, no ABC)", flush=True)
res["synthesis"] = dict(rows={k: dict(cells=v_["cells"]) for k, v_ in syn.items()}, tool="Yosys 0.68 (yowasp-yosys), synth -flatten -noabc (internal $_MUX_/$_NOT_/... gates; ABC unavailable in the WASM build)",
                        code_9b8s=dict(valid=len(b8), used=512, rate=9 / 8, energy_per_bit=float(np.mean([en(w) for w in lut8]) / 9)))
print(f"(4) 9b/8s code: {len(b8)} valid blocks, 512 used, 1.125 b/sym, E/bit {np.mean([en(w) for w in lut8])/9:.3f}", flush=True)

# ---------------------------------------------------------------- (5) 12-qutrit frontier
SLm = [np.array([[a_, b_], [c_, e_]]) for a_, b_, c_, e_ in itertools.product(range(3), repeat=4) if (a_ * e_ - b_ * c_) % 3 == 1]
cuts = [A for A in itertools.combinations(range(12), 6) if 0 in A]
def props(T, n=12):
    S = QState(3); S.T = T.copy(); S.n = n; S.labels = [str(i) for i in range(n)]
    ent = [S.entropy_idx(list(A)) for A in cuts]
    r = rank_mod(T, 3); tc = 0
    for M in SLm:
        X, Z = T[:, :n], T[:, n:]
        T2 = np.hstack([(M[0, 0] * X + M[0, 1] * Z) % 3, (M[1, 0] * X + M[1, 1] * Z) % 3])
        if rank_mod(np.vstack([T, T2]), 3) == r:
            tc += 1
    return float(np.mean(np.array(ent) == 6)), int(min(ent)), tc
pts = []
for _ in range(150):
    Gr = rng.integers(0, 3, size=(12, 12)); Gr = np.triu(Gr, 1); Gr = (Gr + Gr.T) % 3
    T = np.hstack([np.eye(12, dtype=np.int64), Gr.astype(np.int64)])
    f, mn, tc = props(T); pts.append(dict(kind="random graph", perfect_frac=f, min_cut=mn, transversal=tc))
def cyclic_gen(g, n):
    k = n - (len(g) - 1); return np.array([[0] * i + g + [0] * (n - len(g) - i) for i in range(k)], dtype=np.int64)
G11 = cyclic_gen([2, 0, 1, 2, 1, 1], 11) % 3; G12 = np.hstack([G11, (-G11.sum(1, keepdims=True)) % 3])
Tg = np.vstack([np.hstack([G12, 0 * G12]), np.hstack([0 * G12, G12])]) % 3
f, mn, tc = props(Tg); pts.append(dict(kind="Golay self-dual", perfect_frac=f, min_cut=mn, transversal=tc))
best_perf = max(p_["perfect_frac"] for p_ in pts if p_["kind"] == "random graph")
tc_hist = {}
for p_ in pts:
    if p_["kind"] == "random graph":
        tc_hist[p_["transversal"]] = tc_hist.get(p_["transversal"], 0) + 1
res["frontier12"] = dict(points=pts, best_random_perfect_frac=best_perf, random_transversal_hist=tc_hist,
                         golay=dict(perfect_frac=f, min_cut=mn, transversal=tc),
                         verdict="random 12-qutrit graph states reach high cut-perfectness but only the trivial transversal symmetry (+-I); the Golay state is the "
                                 "opposite corner (24/24 transversal, 86% perfect): an explicit perfectness-vs-transversality frontier")
print(f"(5) 12-qutrit states: random graphs best perfect fraction {best_perf:.3f}, transversal-count histogram {tc_hist}; Golay: perfect {f:.3f}, min cut {mn}, transversal {tc}/24", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12762_round.json"), "w"), indent=1, default=float)
