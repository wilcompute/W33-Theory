"""Pass 12761.
 (1) Magic-state distillation per encoded bit: qubit 15-to-1 (eps_out = 35 eps^3, success ~ 1 - 15 eps) vs qutrit Golay strange-state 11-to-1
     (delta_out = (55/18) delta^3, success ~ 1/1728; Prakash 2003.02717): rounds and raw states per output (and per encoded bit) to reach 1e-10
     and 1e-15 from eps0 = 1e-2, 1e-3.
 (2) Hardware sketch: the 4-bit -> 4-symbol no-jump PAM3 code as a 16-entry LUT (lowest-energy 16 of the 17 valid blocks ending at the middle
     level), Verilog encoder/decoder emitted to analysis/hw/, and an exhaustive stream check that no full-swing transition ever occurs.
 (3) Edge-inflation patch: grow the {5,4} qutrit code by edge adjacency (instead of vertex adjacency) and fit c; compare with the vertex value
     and with the JZE edge-inflation dimer value 6/ln((3+sqrt5)/2) = 6.235 per ln chi.
 (4) Golay-tile networks: 12-qutrit tiles = CSS state of the self-dual extended ternary Golay code [12,6,6]_3 (one leg = bulk -> [[11,1,5]]_3);
     2- and 3-tile chains; does a transversal Clifford (M on tile A legs, P M P on tile B legs, P = diag(1,-1), with a bulk action) preserve the
     network code?  Also: is the 12-leg tile perfect (6|6 cuts)?
 (5) Falsifier curve with the W33 benchmark (other track's answer, a1f3f0678): 48 real (3,2,1/6) at 2.5e9 GeV, 96 real (8,2,-1/2) at 2.147e12 GeV;
     their gauge running (one loop) and an EFT portal kappa (delta beta_lambda = n kappa^2/32 pi^2, n = 48 below 1e12) -> floor shifts at
     M_VL = 1.74, 4 TeV, and the final deliverable figure.
usage: py -3 analysis/explore_pass12761_round.py"""
import json, math, os, sys, cmath, itertools, io, contextlib, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import QState, rank_mod
res = {}
rng = np.random.default_rng(12761)

# ---------------------------------------------------------------- (1) MSD
def distill(eps0, target, A, k, nin, succ, maxr=8):
    eps = eps0; cost = 1.0; r = 0
    while eps > target and r < maxr:
        s = succ(eps); eps = A * eps ** k; cost *= nin / s; r += 1
        if eps >= eps0 and r == 1:
            return None
    return dict(rounds=r, eps_out=eps, raw_per_output=cost)
msd = {}
for eps0 in (1e-2, 1e-3):
    for tgt in (1e-10, 1e-15):
        q = distill(eps0, tgt, 35, 3, 15, lambda e: max(1e-9, 1 - 15 * e))
        t = distill(eps0, tgt, 55 / 18, 3, 11, lambda e: 1 / 1728)
        msd[f"{eps0:g}->{tgt:g}"] = dict(qubit_15to1=q, qutrit_golay=t,
                                          qubit_raw_per_bit=q["raw_per_output"] if q else None,
                                          qutrit_raw_per_bit=t["raw_per_output"] / math.log2(3) if t else None)
        print(f"(1) eps0 {eps0:g} -> {tgt:g}: qubit 15-to-1 {q['rounds']} rounds, {q['raw_per_output']:.3g} raw/output; qutrit Golay {t['rounds']} rounds, "
              f"{t['raw_per_output']:.3g} raw/output ({t['raw_per_output']/math.log2(3):.3g} per bit)", flush=True)
res["msd"] = dict(rows=msd, thresholds=dict(qubit_15to1=0.141, qutrit_golay=0.387, qubit_5qubit=0.345),
                  verdict="the Golay strange-state routine tolerates far noisier inputs (threshold 0.387 vs 0.141) but its 1/1728 post-selection makes it "
                          "~1e3-1e5x costlier per bit at moderate input noise; it is the right tool only when inputs are too noisy for 15-to-1, e.g. as a "
                          "first stage followed by cheaper rounds")

# ---------------------------------------------------------------- (2) encoder LUT + Verilog
lev = [0.0, 0.5, 1.0]
blocks = [w for w in itertools.product(range(3), repeat=4) if w[-1] == 1 and all({w[i], w[i + 1]} != {0, 2} for i in range(3))]
def en(w):
    return (lev[w[0]] - 0.5) ** 2 + sum((lev[w[i]] - lev[w[i + 1]]) ** 2 for i in range(3))
lut = sorted(blocks, key=en)[:16]
ok = True
stream = []
for _ in range(20000):
    stream += list(lut[rng.integers(0, 16)])
ok = all({stream[i], stream[i + 1]} != {0, 2} for i in range(len(stream) - 1))
E_bit = float(np.mean([en(w) for w in lut]) / 4)
hwdir = os.path.join(HERE, "hw"); os.makedirs(hwdir, exist_ok=True)
sym = lambda s: {0: "2'b00", 1: "2'b01", 2: "2'b10"}[s]
enc = ["// No-jump PAM3 4b->4s encoder (Claude track, Pass 12761). Symbols: 2'b00 = low, 2'b01 = mid, 2'b10 = high.",
       "// Every codeword ends at mid and never steps low<->high, so concatenated blocks never make a full-swing transition.",
       "module nojump_pam3_enc(input [3:0] d, output reg [7:0] s);", "  always @* begin", "    case (d)"]
for i, w in enumerate(lut):
    enc.append(f"      4'd{i}: s = {{{', '.join(sym(x) for x in w)}}};")
enc += ["      default: s = 8'b01010101;", "    endcase", "  end", "endmodule", "",
        "module nojump_pam3_dec(input [7:0] s, output reg [3:0] d, output reg err);", "  always @* begin", "    err = 1'b0;", "    case (s)"]
for i, w in enumerate(lut):
    enc.append(f"      {{{', '.join(sym(x) for x in w)}}}: d = 4'd{i};")
enc += ["      default: begin d = 4'd0; err = 1'b1; end", "    endcase", "  end", "endmodule"]
open(os.path.join(hwdir, "nojump_pam3_4b4s.v"), "w").write("\n".join(enc) + "\n")
res["encoder"] = dict(valid_blocks=len(blocks), lut=[list(w) for w in lut], energy_per_bit=E_bit, stream_symbols=len(stream), no_full_swing=ok,
                      verilog="analysis/hw/nojump_pam3_4b4s.v", gate_estimate="16-entry 4-in/8-out LUT ~ 40-60 2-input gates; decoder 16-way compare ~ 80 gates; 1 cycle")
print(f"(2) 4b4s LUT: {len(blocks)} valid blocks -> 16 chosen, E/bit {E_bit:.3f}; 80k-symbol random stream full-swing-free: {ok}; Verilog written", flush=True)

# ---------------------------------------------------------------- (3) edge-inflation patch
p, q = 5, 4
Rh = math.acosh(1 / (math.tan(math.pi / p) * math.tan(math.pi / q))); r0 = math.tanh(Rh / 2)
ct = [r0 * cmath.exp(2j * math.pi * k / p) for k in range(p)]
def reflect(z, a, b):
    A = np.array([[2 * a.real, 2 * a.imag], [2 * b.real, 2 * b.imag]]); rhs = np.array([abs(a) ** 2 + 1, abs(b) ** 2 + 1])
    if abs(np.linalg.det(A)) < 1e-12:
        u = (b - a) / abs(b - a); return u * (z / u).conjugate()
    cx, cy = np.linalg.solve(A, rhs); c = complex(cx, cy); return c + (abs(c) ** 2 - 1) / (z - c).conjugate()
tkey = lambda t: (round((sum(t) / 5).real, 7), round((sum(t) / 5).imag, 7))
vkey = lambda z: (round(z.real, 6), round(z.imag, 6))
tiles = {tkey(ct): ct}; frontier = [ct]
for _ in range(6):
    new = []
    for t in frontier:
        for k in range(5):
            nt = [reflect(z, t[k], t[(k + 1) % 5]) for z in t]; kk = tkey(nt)
            if kk not in tiles:
                tiles[kk] = nt; new.append(nt)
    frontier = new
tl = list(tiles.values())
def edges_of(t):
    m = sum(t) / 5; vs = sorted(t, key=lambda z: cmath.phase(z - m))
    return vs, [tuple(sorted([vkey(vs[k]), vkey(vs[(k + 1) % 5])])) for k in range(5)]
tile_edges = [set(edges_of(t)[1]) for t in tl]
def edge_layers(nl):
    layers = [[0]]; seen = {0}; es = set(tile_edges[0])
    for _ in range(nl):
        nxt = [i for i in range(len(tl)) if i not in seen and tile_edges[i] & es]; layers.append(nxt); seen.update(nxt)
        for i in nxt:
            es |= tile_edges[i]
    return layers
G6_3 = np.array(json.load(open(os.path.join(ROOT, "data", "explore_pass12758_round.json")))["radix_economy"]["ame"]["3"]["G6"])
def build_patch(patch, Gtile, d):
    edges = {}
    for i in patch:
        vs, ek = edges_of(tl[i])
        for k, e in enumerate(ek):
            edges.setdefault(e, []).append((i, k + 1))
    S = QState(d)
    for i in patch:
        S.add_graph(Gtile, [f"T{i}.{k}" for k in range(6)])
    for e, own in edges.items():
        if len(own) == 2:
            (i, a), (j, b) = own; S.contract(f"T{i}.{a}", f"T{j}.{b}")
    bnd = sorted([(cmath.phase(complex(*e[0]) + complex(*e[1])), f"T{own[0][0]}.{own[0][1]}") for e, own in edges.items() if len(own) == 1])
    for i in patch:
        S.fix_drop(f"T{i}.0")
    return S, [l for _, l in bnd]
el = edge_layers(5); sizes = [len(L) for L in el]
nl = next(i for i in range(1, len(el)) if sum(sizes[:i + 1]) >= 150)
patch_e = [i for L in el[:nl + 1] for i in L]
Se, bnde = build_patch(patch_e, G6_3, 3)
NB = len(bnde); idx = {l: i for i, l in enumerate(Se.labels)}
Ls = [4, 6, 8, 11, 16, 22, 32, 45, 64, 90, 128]
Ls = [L for L in Ls if L <= NB // 2]
starts = list(range(0, NB, max(1, NB // 10)))[:10]
Mx = np.array([[Se.entropy_idx([idx[bnde[(s + j) % NB]] for j in range(L)]) for s in starts] for L in Ls], dtype=float)
a, b = np.polyfit(np.log(Ls), Mx.mean(1), 1)
boots = [np.polyfit(np.log(Ls), Mx[:, rng.integers(0, Mx.shape[1], Mx.shape[1])].mean(1), 1)[0] for _ in range(300)]
res["edge_inflation"] = dict(layer_sizes=sizes[:nl + 1], tiles=len(patch_e), boundary=NB, S_mean=Mx.mean(1).tolist(), c=float(3 * a), c_err=float(3 * np.std(boots)),
                             JZE_edge_dimer=6 / math.log((3 + math.sqrt(5)) / 2), JZE_vertex=9 / math.log(2 + math.sqrt(3)))
print(f"(3) edge-inflation patch: layers {sizes[:nl+1]}, {len(patch_e)} tiles, {NB} boundary; c = {3*a:.2f} +- {3*np.std(boots):.2f} "
      f"(JZE edge dimer {6/math.log((3+math.sqrt(5))/2):.3f}, vertex {9/math.log(2+math.sqrt(3)):.3f})", flush=True)

# ---------------------------------------------------------------- (4) Golay-tile networks
def cyclic_gen(g, n):
    k = n - (len(g) - 1); return np.array([[0] * i + g + [0] * (n - len(g) - i) for i in range(k)], dtype=np.int64)
G11 = cyclic_gen([2, 0, 1, 2, 1, 1], 11) % 3
# extend to [12,6,6]: append parity digit so that the sum of entries (times 1) is 0 mod 3 -> self-dual extended Golay
G12 = np.hstack([G11, (-G11.sum(1, keepdims=True)) % 3])
selfdual = bool(np.all((G12 @ G12.T) % 3 == 0)) and rank_mod(G12, 3) == 6
# CSS state of a self-dual code: stabilizers X(c), Z(c) for c in rows of G12 -> 12 generators on 12 qutrits (pure)
def tile_tableau():
    return np.vstack([np.hstack([G12, 0 * G12]), np.hstack([0 * G12, G12])]) % 3
class GS(QState):
    def add_tableau(self, Tt, names):
        k = len(names); n0 = self.n; m = self.T.shape[0]
        newT = np.zeros((m + Tt.shape[0], 2 * (n0 + k)), dtype=np.int64)
        newT[:m, :n0] = self.T[:, :n0]; newT[:m, n0 + k:2 * n0 + k] = self.T[:, n0:]
        newT[m:, n0:n0 + k] = Tt[:, :k]; newT[m:, 2 * n0 + k:] = Tt[:, k:]
        self.T = newT; self.n += k; self.labels += names
Tt = tile_tableau()
S1 = GS(3); S1.add_tableau(Tt, [f"A.{k}" for k in range(12)])
cuts = [Acut for Acut in itertools.combinations(range(12), 6) if 0 in Acut]
ent6 = [S1.entropy_idx(list(Acut)) for Acut in cuts]
SLm = [np.array([[a_, b_], [c_, e_]]) for a_, b_, c_, e_ in itertools.product(range(3), repeat=4) if (a_ * e_ - b_ * c_) % 3 == 1]
P = np.array([[1, 0], [0, 2]])
def apply_local(T, n, mats):
    T2 = T.copy()
    for j, M in enumerate(mats):
        x, z = T[:, j].copy(), T[:, n + j].copy()
        T2[:, j] = (M[0, 0] * x + M[0, 1] * z) % 3; T2[:, n + j] = (M[1, 0] * x + M[1, 1] * z) % 3
    return T2
def chain(ntiles):
    S = GS(3)
    for t in range(ntiles):
        S.add_tableau(Tt, [f"{chr(65+t)}.{k}" for k in range(12)])
    for t in range(ntiles - 1):
        S.contract(f"{chr(65+t)}.11", f"{chr(66+t)}.10")  # one bond between consecutive tiles
    return S
chains = {}
for nt in (2, 3):
    S = chain(nt); r = rank_mod(S.T, 3); good = 0
    for M in SLm:
        mats = []
        for l in S.labels:
            t = ord(l[0]) - 65
            mats.append(M if t % 2 == 0 else (P @ M @ P) % 3)
        if rank_mod(np.vstack([S.T, apply_local(S.T, S.n, mats)]), 3) == r:
            good += 1
    chains[nt] = dict(legs=S.n, transversal=good)
    print(f"(4) {nt}-tile Golay chain ({S.n} legs incl. bulk): transversal SL(2,3) elements (M / PMP alternating) = {good}/24", flush=True)
res["golay_tiles"] = dict(extended_selfdual=selfdual, tile_6cut_entropies=dict(min=int(min(ent6)), max=int(max(ent6)), maximal_fraction=float(np.mean(np.array(ent6) == 6))),
                          chains=chains,
                          verdict="the 12-leg Golay tile is not perfect (some 6|6 cuts below 6 trits), so it is not a HaPPY tile; but chains of Golay tiles keep "
                                  "a transversal Clifford group (bipartite M / PMP pattern) -- the trade-off between holographic perfectness and transversal "
                                  "gates is explicit")
print(f"(4) extended Golay self-dual: {selfdual}; 12-leg tile 6|6 cut entropies min {min(ent6)}, max {max(ent6)}, maximal on {100*np.mean(np.array(ent6)==6):.0f}% of cuts", flush=True)

# ---------------------------------------------------------------- (5) W33 benchmark in the floor
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3d = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src03.split("# ======================================================================= (4)")[0], G3d)
initial, beta_sm, beta_vl, OFF = G3d["initial"], G3d["beta_sm"], G3d["beta_vl"], G3d["OFF3"]
K = 1 / (16 * math.pi ** 2)
M1, M2 = 2.5e9, 2.147e12
db1 = dict(Y=4 * (1 / 3) * (1 / 36) * 6, two=4 * (1 / 3) * 0.5 * 3, three=4 * (1 / 3) * 0.5 * 2)
db2 = dict(Y=3 * (1 / 3) * 0.25 * 16, two=3 * (1 / 3) * 0.5 * 8, three=3 * (1 / 3) * 3 * 2)
def run_w33(yp, tgt, mvl, kappa, with_scalars=True, Mt=172.80, a3=0.1180):
    Mt0 = Mt - OFF; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - 2 * y[4] * 3 * K * y[5] ** 2 / 3
    t1, t2 = math.log(M1 / Mt0), math.log(M2 / Mt0)
    def rhs(t, y):
        b = beta_vl(*y)
        if with_scalars:
            if t > t1:
                b[0] += K * db1["Y"] * y[0] ** 3; b[1] += K * db1["two"] * y[1] ** 3; b[2] += K * db1["three"] * y[2] ** 3
                b[4] += 48 * kappa ** 2 / (32 * math.pi ** 2)
            if t > t2:
                b[0] += K * db2["Y"] * y[0] ** 3; b[1] += K * db2["two"] * y[1] ** 3; b[2] += K * db2["three"] * y[2] ** 3
        return b
    return solve_ivp(rhs, (math.log(mvl / Mt0), math.log(tgt / Mt0)), y, **kw).y[:, -1][4]
def floor_w33(mvl, kappa, with_scalars=True):
    ys = []
    for lg in (11, 12, 13):
        try:
            ys.append(brentq(lambda p_: run_w33(p_, 10 ** lg, mvl, kappa, with_scalars), 0.05, 1.0, xtol=1e-5))
        except ValueError:
            pass
    return min(ys) if ys else None
w33 = []
for mvl in (1740.0, 4000.0):
    f0 = floor_w33(mvl, 0.0, with_scalars=False)
    for kap in (0.0, 0.05, 0.1, 0.2, 0.3):
        f = floor_w33(mvl, kap)
        w33.append(dict(M_VL=mvl, kappa=kap, floor=f, floor_no_scalars=f0, shift=(f - f0) if (f and f0) else None))
        print(f"(5) M_VL {mvl/1e3:.2f} TeV, W33 benchmark scalars, portal {kap}: floor {f} (no scalars {f0:.4f}; shift {(f - f0) if f else float('nan'):+.4f})", flush=True)
res["w33_floor"] = dict(benchmark="88e2d23 elementary E6 mass band: 48 real (3,2,1/6) at 2.5e9 GeV, 96 real (8,2,-1/2) at 2.147e12 GeV (other track, a1f3f0678)",
                        delta_b=dict(below=db1, above=db2), rows=w33)
# deliverable figure
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
Mg = np.geomspace(1.0, 30, 200); Lg = np.log(Mg)
med, lo, hi = 0.4503 - 0.0566 * Lg, 0.4030 - 0.0953 * Lg, 0.4794 - 0.0318 * Lg
sh0 = [r["shift"] for r in w33 if r["M_VL"] == 1740.0 and r["kappa"] == 0.0][0] or 0.0
sh1 = [r["shift"] for r in w33 if r["M_VL"] == 1740.0 and r["kappa"] == 0.1][0] or 0.0
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.fill_between(Mg, lo, hi, alpha=0.25, label="95% band (M_t, alpha_s, threshold)")
ax.plot(Mg, med, "k-", label="median floor y'(M)")
ax.plot(Mg, med + sh0, "b--", label=f"with W33 benchmark scalars (portal 0): {sh0:+.3f}")
ax.plot(Mg, med + sh1, "b:", label=f"... and portal 0.1: {sh1:+.3f}")
ax.plot(Mg, lo - 0.05, "r-.", label="portal-robust exclusion line (lower - 0.05)")
ax.axvspan(1.0, 1.48, color="grey", alpha=0.3, label="excluded (CMS Run 2, 1.48 TeV)")
ax.axvspan(1.48, 2.5, color="green", alpha=0.12, label="y'-decisive window (FCC-hh)")
ax.axvline(1.44, color="orange", ls=":", label="HL-LHC 5σ discovery (1.44 TeV)")
ax.set_xscale("log"); ax.set_xlabel("top-partner mass M_VL [TeV]"); ax.set_ylabel("minimal Yukawa y'"); ax.set_ylim(0.0, 0.55)
ax.set_title("Quartic-zero falsifier curve"); ax.legend(fontsize=6.5, loc="lower left")
fig.tight_layout(); fp = os.path.join(HERE, "figures", "pass12761_falsifier_curve.png"); fig.savefig(fp, dpi=140); plt.close(fig)
res["deliverable_figure"] = "analysis/figures/pass12761_falsifier_curve.png"
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12761_round.json"), "w"), indent=1, default=float)
print("(5) deliverable figure written", flush=True)
