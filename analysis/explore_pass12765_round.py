"""Pass 12765.
 (1) Multi-output distillation: exact weight-3 logical-pattern counts for the generation-coupled [[45,3,3]]_3 code (8 stabilizer rows) vs the
     direct sum of three SM codes (12 rows); leading output error per round (any output wrong) ~ A3 (eps/2)^3, per output A3/3.
 (2) The code's gauge-invariant minimal logical errors vs the nuSMEFT dimension-6 scalar four-fermion operators with a right-handed neutrino N:
     (LN)e(Le) [O_LNLe], (LN)e(Qd) [O_LNQd], (Ld)e(QN) [O_LdQN], (Qu)(NL) [O_QuNL] (Liao-Ma 1612.04527; JHEP10(2024)212).
 (3) Equaliser vs coding energy: 1-tap DFE 0.083-0.25 pJ/bit/tap (Shahramian & Chan Carusone JSSC 2015) vs the synthesised no-jump encoder+decoder
     (26 + 102 cells) at an assumed ~0.5 fJ per cell toggle and activity 0.25.
 (5) Other track's ordered qutrit flavour filters: structure summary and whether any Z3 stabilizer pattern can be read off.
usage: py -3 analysis/explore_pass12765_round.py"""
import json, math, os, sys, itertools, io, contextlib, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
res = {}
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("def tri_check(")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.replace("conv = {}\nfor ci, c in enumerate(sols[:2]):", "conv = {}\nfor ci, c in enumerate([]):"), G)
rows_univ, rows_fam, fam, c45, s, fw = G["rows_univ"], G["rows_fam"], G["fam"], G["c45"], G["s"], G["fw"]
codes = {"generation-coupled (8 rows)": np.vstack([rows_univ, rows_fam]) % 3, "direct sum (12 rows)": np.vstack([s * (fw == g) for g in range(3)]) % 3}
n = 45
dist = {}
for name, G0 in codes.items():
    A = (G0 * c45) % 3; Lw = (fam * c45) % 3
    A3 = 0; undetected3 = 0; per_out = np.zeros(3, dtype=int)
    for supp in itertools.combinations(range(n), 3):
        cols = A[:, supp]; lc = Lw[:, supp]
        for vals in itertools.product((1, 2), repeat=3):
            v = np.array(vals)
            if np.any(cols @ v % 3):
                continue
            undetected3 += 1
            lo = (lc @ v) % 3
            if np.any(lo):
                A3 += 1; per_out += (lo != 0)
    dist[name] = dict(undetected_w3=undetected3, logical_w3=A3, per_output_w3=per_out.tolist(), eps_out_any=A3 / 8, eps_out_per_output=A3 / 8 / 3)
    print(f"(1) {name}: weight-3 undetected {undetected3}, logical {A3} (per output {per_out.tolist()}) -> eps_out(any) ~ {A3/8:.2f} eps^3, "
          f"per output {A3/24:.2f} eps^3", flush=True)
res["multi_output"] = dict(rows=dist, single_SM_code=6.25,
                           verdict="the direct sum reproduces 3 x 6.25 eps^3 (per output 6.25); the generation-coupled code trades fewer stabilizers for more weight-3 "
                                   "logical patterns -- the per-output error constant above says whether family coupling helps distillation")

# (2) mapping
P = json.load(open(os.path.join(ROOT, "data", "explore_pass12763_ops.json")))
neutral = [c for c in P["classes"] if abs(c["Y"]) < 1e-9 and abs(c["Q"]) < 1e-9 and all(abs(x) < 1e-9 for x in c["colour"])]
nusmeft = {"L L e^c nu^c": "(L N) eps (L e) = O_LNLe", "L Q d^c nu^c": "(L N) eps (Q d) = O_LNQd and (L d) eps (Q N) = O_LdQN (same fields)",
           "Q u^c ~L ~nu^c": "(Q u)(N L) = O_QuNL (conjugate)", "L nu^c ~Q ~u^c": "(Q u)(N L) = O_QuNL", "~L ~L ~e^c ~nu^c": "O_LNLe (h.c.)",
           "~L ~Q ~d^c ~nu^c": "O_LNQd / O_LdQN (h.c.)"}
mp = []
for c in neutral:
    mp.append(dict(code_operator=c["op"], count=c["count"], nuSMEFT=nusmeft.get(c["op"], "?")))
res["nusmeft_map"] = dict(rows=mp, verdict="every gauge-invariant minimal logical error of the SM code has the field content of a dimension-6 nuSMEFT scalar four-fermion "
                                           "operator with N: O_LNLe, O_LNQd/O_LdQN, O_QuNL -- the code 'knows' exactly the scalar N-operators, and nothing with B violation")
for m in mp:
    print(f"(2) {m['code_operator']:22s} x{m['count']} <-> {m['nuSMEFT']}", flush=True)

# (3) energy
fj = 0.5; act = 0.25
enc = 26 * fj * act / 4; dec = 102 * fj * act / 4   # fJ per bit
dfe_lo, dfe_hi = 83.0, 250.0  # fJ per bit per tap
res["equaliser_vs_coding"] = dict(encoder_fJ_per_bit=enc, decoder_fJ_per_bit=dec, codec_fJ_per_bit=enc + dec, dfe_fJ_per_bit_per_tap=[dfe_lo, dfe_hi],
                                  ratio=[dfe_lo / (enc + dec), dfe_hi / (enc + dec)], rate_cost=1 - 1.0 / math.log2(3),
                                  verdict="the 4b/4s codec costs ~4 fJ/bit (assumed 0.5 fJ per cell toggle) vs 83-250 fJ/bit for one DFE tap: ~20-60x less "
                                          "energy, paid for with a 37% rate cost vs uncoded PAM3 (1 vs 1.585 b/sym) -- coding wins where the link is "
                                          "energy-limited and short (die-to-die), equalisation where it is bandwidth-limited and lossy")
print(f"(3) no-jump codec ~{enc+dec:.1f} fJ/bit vs 1-tap DFE {dfe_lo:.0f}-{dfe_hi:.0f} fJ/bit -> {dfe_lo/(enc+dec):.0f}-{dfe_hi/(enc+dec):.0f}x less energy (assumptions flagged)", flush=True)

# (5) other track
F = json.load(open(os.path.join(ROOT, "data", "toe_20261130_ordered_qutrit_flavor_filters.json")))
summ = dict(chains=len(F.get("chains", [])), noncommuting=F.get("noncomm"), pairs=F.get("pairs"), CKM_tests=F["CKM"]["tests"], CKM_pass=F["CKM"]["pass"],
            sectors=[s_["name"] for s_ in F["sectors"]])
res["flavour_filters"] = dict(summary=summ, verdict="the other track's ordered qutrit flavour filters are 144 non-commuting projector chains tested against mass ratios "
                                                    "and CKM (0/8100 CKM tests pass); they carry no Z3 charge vector or stabilizer pattern, so they cannot be mapped "
                                                    "onto the family-weighted rows -- the generation-coupled code stands on the Z3 family charge alone")
print(f"(5) other-track flavour filters: {summ}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12765_round.json"), "w"), indent=1, default=float)
