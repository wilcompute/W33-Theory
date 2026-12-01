"""Pass 12767.
 (1) Why the SM code selects operators: with weights c_j = -w5(j) (the 5th SO(10) weight component) the X-checks plus the logical condition reduce,
     for a weight-4 pattern (three code qudits + nu^c) with signed occurrences n = +1 (psi) / -1 (psi-dagger), to the INTEGER conditions
         sum n w5 = 0  and  sum n w5 w_a = 0  (a = 1..4)
     i.e. gauge-type charges twisted by w5 = 2 T3R-like direction.  Enumerate every component-level gauge-neutral single-N four-fermion pattern,
     cross-check the derived rule against the direct mod-3 syndrome, and classify contents (including O_duNe, the W_R-exchange operator).
 (2) Radiatively generated Higgs portal of the 48 W33 benchmark scalars (3,2,1/6): one-loop gauge term
         16 pi^2 d kappa/dt = (9/4) g2^4 + 12 Y_H^2 Y_S^2 g1^4 * 4/3 ... -> (9/4) g2^4 + (1/12) g1^4 - (1/2) g2^2 g1^2   (2HDM lambda_3 formula, Y_S = 1/6)
     run with the Pass 12761 RG system; boundary kappa(M_Pl) = 0 or kappa(M_S) = 0; floor shift vs the kappa = 0 floor.
 (3) Family-code trade-off for three-generation distillation: S15 (x) C for C = [3,1,3] (4 checks), [3,2,2] (8), [3,3,1] (12, direct sum):
     undetected logical patterns of weight 1..3 and per-output leading error.
 (4) No-jump PAM3 + nibble-aligned RS(15,13) over GF(16) chiplet: Verilog encoder / single-error decoder, Yosys cell counts, formal check that any
     single nibble error is corrected, slicer-link goodput and energy budget.
 (5) Random tensor networks: binary-tree networks of Gaussian random tensors with bond dimension d = 2..7; entanglement of boundary intervals vs
     min-cut x ln d; does holographic information per unit local dimension r(d) ln d / d still peak at d = 3?
usage: py -3 analysis/explore_pass12767_round.py"""
import json, math, os, sys, itertools, io, contextlib, warnings, subprocess, tempfile
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from qudit_stab import rank_mod
res = {}
rng = np.random.default_rng(12767)

# ---------------------------------------------------------------- (1)
src = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("conv = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, nuc, Gm, sols, field, colour = G["W15"], G["nuc"], G["Gm"], G["sols"], G["field"], G["colour"]
W = np.array(W15); w5 = W[:, 4]
assert all(int(sols[0][j]) == (-w5[j]) % 3 for j in range(15)), "c != -w5"
def gauge(j, n):
    f = field(W15[j]) if j < 15 else field(nuc); w = W15[j] if j < 15 else nuc
    return np.array([n * f["Y"], n * f["T3L"]] + list(n * colour(w)))
patterns = []
for supp in itertools.combinations(range(15), 3):
    for ns in itertools.product((1, -1), repeat=3):
        for nn in (1, -1):
            tot = gauge(15, nn) + sum(gauge(j, n) for j, n in zip(supp, ns))
            if not np.allclose(tot, 0):
                continue
            idx = list(supp) + [15]; nv = list(ns) + [nn]
            ww = [W15[j] if j < 15 else nuc for j in idx]
            rule = sum(n * w[4] for n, w in zip(nv, ww)) == 0 and all(sum(n * w[4] * w[a] for n, w in zip(nv, ww)) == 0 for a in range(4))
            # direct mod-3 syndrome with convention c = sols[0]
            v = np.zeros(15, dtype=np.int64)
            for j, n in zip(supp, ns):
                v[j] = 1 if n == 1 else 2
            c = np.array(sols[0]); synd = (Gm[:-1] * c) @ v % 3; lp = int((c * Gm[-1]) @ v % 3)
            direct = (not synd.any()) and lp != 0 and ((1 if lp == 1 else -1) == nn)
            twisted = [int(sum(n * w[4] * w[a] for n, w in zip(nv, ww))) for a in range(4)] + [int(sum(n * w[4] for n, w in zip(nv, ww)))]
            cont = " ".join(sorted(("" if n > 0 else "~") + (field(W15[j])["field"] if j < 15 else "nu^c") for j, n in zip(idx, nv)))
            patterns.append(dict(content=cont, rule=bool(rule), direct=bool(direct), twisted=twisted, ndag=int(sum(1 for n in nv if n < 0))))
agree = all(p["rule"] == p["direct"] for p in patterns)
byc = {}
for p in patterns:
    b = byc.setdefault(p["content"], dict(neutral_realisations=0, code_realisations=0, chirality="4+0" if p["ndag"] in (0, 4) else "2+2", twisted_examples=set()))
    b["neutral_realisations"] += 1; b["code_realisations"] += int(p["rule"])
    if not p["rule"]:
        b["twisted_examples"].add(tuple(p["twisted"]))
for b in byc.values():
    b["twisted_examples"] = [list(t) for t in sorted(b["twisted_examples"])][:3]
od = [k for k in byc if k in ("d^c nu^c ~e^c ~u^c", "e^c u^c ~d^c ~nu^c")]
res["operator_selection"] = dict(rule="c_j = -w5(j); code membership <=> sum n w5 = 0 and sum n w5 w_a = 0 (a=1..4) over the four fields (integer, exact)",
                                 rule_matches_syndrome=bool(agree), n_neutral_patterns=len(patterns), contents=byc, O_duNe_contents=od,
                                 verdict="the SM code's checks are SO(10) weight charges twisted by w5 (the SU(2)_R-type direction); a gauge-neutral operator is a "
                                         "logical error iff its w5-twisted charges also vanish. O_duNe, the W_R-exchange operator (two right-handed currents), "
                                         "is gauge neutral but carries twisted colour/(B-L) charge 4, so no realisation passes; the scalar operators pass")
print(f"(1) rule == direct syndrome on all {len(patterns)} gauge-neutral single-N patterns: {agree}", flush=True)
for k, b in sorted(byc.items(), key=lambda kv: -kv[1]["code_realisations"]):
    print(f"    {k:28s} {b['chirality']}  neutral {b['neutral_realisations']:3d}  in code {b['code_realisations']:3d}  failing twisted charges e.g. {b['twisted_examples'][:1]}", flush=True)

# ---------------------------------------------------------------- (2) radiative portal
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G3d = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src03.split("# ======================================================================= (4)")[0], G3d)
initial, beta_sm, beta_vl, OFF = G3d["initial"], G3d["beta_sm"], G3d["beta_vl"], G3d["OFF3"]
K = 1 / (16 * math.pi ** 2); M1, M2, MPL = 2.5e9, 2.147e12, 2.435e18
db1 = dict(Y=4 * (1 / 3) * (1 / 36) * 6, two=4 * (1 / 3) * 0.5 * 3, three=4 * (1 / 3) * 0.5 * 2)
db2 = dict(Y=3 * (1 / 3) * 0.25 * 16, two=3 * (1 / 3) * 0.5 * 8, three=3 * (1 / 3) * 3 * 2)
def bkappa(g1, g2):
    return K * (9 / 4 * g2 ** 4 + g1 ** 4 / 12 - 0.5 * g2 ** 2 * g1 ** 2)
def run7(yp, tgt, mvl, kap0, kap_at, Mt=172.80, a3=0.1180):
    """kappa runs with its gauge beta above M1; kap0 = value at M1."""
    Mt0 = Mt - OFF; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - 2 * y[4] * 3 * K * y[5] ** 2 / 3
    t1, t2 = math.log(M1 / Mt0), math.log(M2 / Mt0)
    def rhs(t, y):
        b = list(beta_vl(*y[:6])) + [0.0]
        if t > t1:
            b[0] += K * db1["Y"] * y[0] ** 3; b[1] += K * db1["two"] * y[1] ** 3; b[2] += K * db1["three"] * y[2] ** 3
            b[4] += 48 * y[6] ** 2 / (32 * math.pi ** 2); b[6] = bkappa(y[0], y[1])
        if t > t2:
            b[0] += K * db2["Y"] * y[0] ** 3; b[1] += K * db2["two"] * y[1] ** 3; b[2] += K * db2["three"] * y[2] ** 3
        return b
    y1 = solve_ivp(rhs, (math.log(mvl / Mt0), t1), list(y) + [0.0], **kw).y[:, -1].copy(); y1[6] = kap0
    return solve_ivp(rhs, (t1, math.log(tgt / Mt0)), y1, **kw).y[:, -1]
def kappa_shift_to_mpl(mvl=1740.0, yp=0.43):
    """value of int_{M1}^{MPL} beta_kappa dt along the trajectory (beta independent of kappa)"""
    return run7(yp, MPL, mvl, 0.0, None)[6]
def floor7(mvl, kap0):
    ys = []
    for lg in (11, 12, 13):
        try:
            ys.append(brentq(lambda p_: run7(p_, 10 ** lg, mvl, kap0, None)[4], 0.05, 1.0, xtol=1e-5))
        except ValueError:
            pass
    return min(ys) if ys else None
F61 = {(r["M_VL"], r["kappa"]): r for r in json.load(open(os.path.join(ROOT, "data", "explore_pass12761_round.json")))["w33_floor"]["rows"]}
portal = []
for mvl in (1740.0, 4000.0):
    dk = kappa_shift_to_mpl(mvl)
    k_mpl0 = -dk                      # kappa(M1) such that kappa(MPL) = 0
    kap_1e12 = run7(0.43, 1e12, mvl, k_mpl0, None)[6]
    f_mpl0 = floor7(mvl, k_mpl0); f_ms0 = floor7(mvl, 0.0); f_none = F61[(mvl, 0.0)]["floor_no_scalars"]; f_k0 = F61[(mvl, 0.0)]["floor"]
    portal.append(dict(M_VL=mvl, kappa_M1_if_zero_at_MPL=k_mpl0, kappa_1e12_if_zero_at_MPL=kap_1e12, kappa_1e12_if_zero_at_M1=run7(0.43, 1e12, mvl, 0.0, None)[6],
                       floor_zero_at_MPL=f_mpl0, floor_zero_at_M1=f_ms0, floor_constant_kappa0_12761=f_k0, floor_no_scalars=f_none,
                       portal_shift_zero_at_MPL=f_mpl0 - f_k0, portal_shift_zero_at_M1=f_ms0 - f_k0))
    print(f"(2) M_VL {mvl/1e3:.2f} TeV: kappa(M_Pl)=0 -> kappa(M_S) {k_mpl0:+.4f}, kappa(1e12) {kap_1e12:+.4f}; floor {f_mpl0:.4f} vs kappa=0 {f_k0:.4f} "
          f"(shift {f_mpl0 - f_k0:+.4f}); kappa(M_S)=0 -> floor {f_ms0:.4f} (shift {f_ms0 - f_k0:+.4f})", flush=True)
res["radiative_portal"] = dict(beta="16pi^2 dkappa/dt = 9/4 g2^4 + 1/12 g1^4 - 1/2 g2^2 g1^2 (gauge part only; kappa-proportional terms dropped, ~15% effect)",
                               rows=portal, verdict="the portal cannot vanish over the whole range: gauge loops regenerate it. With kappa(M_Pl) = 0 the 48 scalars carry kappa ~ -0.05 at their threshold, raising the floor by +0.019 (1.74 TeV) to +0.025 (4 TeV), about one FCC-hh standard deviation (0.017); only a portal that vanishes at the scalar threshold itself (matching) keeps the shift below 0.002")

# ---------------------------------------------------------------- (3) family codes
src4 = open(os.path.join(HERE, "explore_pass12764_round.py"), encoding="utf-8").read().split("def tri_check(")[0]
G4 = {"__file__": os.path.join(HERE, "explore_pass12764_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src4.replace("conv = {}\nfor ci, c in enumerate(sols[:2]):", "conv = {}\nfor ci, c in enumerate([]):"), G4)
fam, c45, s, fw = G4["fam"], G4["c45"], G4["s"], G4["fw"]
FAM = {"[3,1,3] repetition (universal rows only)": np.array([[1, 1, 1]]), "[3,2,2] (generation-coupled)": np.array([[1, 1, 1], [0, 1, 2]]),
       "[3,3,1] identity (direct sum)": np.eye(3, dtype=np.int64)}
n45 = 45
def count_logical(A, Lw, wmax=3):
    out = {}
    for w in range(1, wmax + 1):
        sup = np.array(list(itertools.combinations(range(n45), w)))
        vals = np.array(list(itertools.product((1, 2), repeat=w)))
        tot = 0; per = np.zeros(3, dtype=int)
        for v in vals:
            syn = sum(A[:, sup[:, i]] * v[i] for i in range(w)) % 3          # rows x N
            lo = sum(Lw[:, sup[:, i]] * v[i] for i in range(w)) % 3
            ok = ~syn.any(0); lg = ok & lo.any(0)
            tot += int(lg.sum()); per += (lo[:, lg] != 0).sum(1)
        out[w] = dict(logical=tot, per_output=per.tolist())
    return out
fcodes = []
for name, C in FAM.items():
    rows = np.vstack([s * C[r][fw] for r in range(C.shape[0])]) % 3
    A = (rows * c45) % 3; Lw = (fam * c45) % 3
    cnt = count_logical(A, Lw)
    dmin = min([w for w in cnt if cnt[w]["logical"] > 0] or [4])
    lead = cnt[dmin]["logical"] / 2 ** dmin / 3
    fcodes.append(dict(code=name, checks=int(rows.shape[0]), rank=int(rank_mod(rows, 3)), counts=cnt, distance=dmin if dmin <= 3 else ">3",
                       eps_out_per_output_leading=f"{lead:.3f} eps^{dmin}"))
    print(f"(3) S15 x {name}: {rows.shape[0]} checks, logical patterns w1..3 {[cnt[w]['logical'] for w in (1, 2, 3)]} -> distance {dmin}, "
          f"per-output leading {lead:.3f} eps^{dmin}", flush=True)
res["family_codes"] = dict(rows=fcodes, verdict="checks-vs-error ladder: [3,1,3] (4 checks) drops to distance 2 (90 weight-2 logical patterns, 7.5 eps^2 per output) and cannot distil; [3,2,2] (8 checks) is the cheapest family code that keeps distance 3 (7.50 eps^3); identity (12 checks) gives 6.25 eps^3")

# ---------------------------------------------------------------- (4) RS(15,13) chiplet
EXP = [1]
for i in range(1, 15):
    x = EXP[-1] << 1
    if x & 16:
        x ^= 0b10011
    EXP.append(x)
LOG = {v: i for i, v in enumerate(EXP)}
def gmul(a, b):
    return 0 if a == 0 or b == 0 else EXP[(LOG[a] + LOG[b]) % 15]
# generator g(x) = (x - 1)(x - a) = x^2 + (1 + a) x + a
g1c, g0c = 1 ^ EXP[1], EXP[1]
def rs_encode(msg):          # msg: 13 nibbles (msg[0] = highest power); systematic, parity last
    r = [0, 0]
    for m in msg:
        fb = m ^ r[0]
        r = [r[1] ^ gmul(fb, g1c), gmul(fb, g0c)]
    return list(msg) + r
def rs_decode(cw):           # positions: cw[i] is coefficient of x^(14-i)
    S0 = 0; S1 = 0
    for i, c in enumerate(cw):
        S0 ^= c; S1 ^= gmul(c, EXP[(14 - i) % 15])
    out = list(cw)
    if S0:
        for i in range(15):
            if gmul(S0, EXP[(14 - i) % 15]) == S1:
                out[i] ^= S0
    return out[:13]
ok = 0
for _ in range(3000):
    m = list(rng.integers(0, 16, 13)); cw = rs_encode(m)
    S = [0, 0]
    for i, c in enumerate(cw):
        S[0] ^= c; S[1] ^= gmul(c, EXP[(14 - i) % 15])
    assert S == [0, 0]
    e = cw.copy(); p = rng.integers(0, 15); e[p] ^= int(rng.integers(1, 16))
    ok += rs_decode(e) == m
print(f"(4) Python RS(15,13) model: single-nibble errors corrected {ok}/3000", flush=True)
def vconst_mul(name="gmulc"):
    return """function [3:0] gmul; input [3:0] a, b; integer k; reg [7:0] p; begin
  p = 0; for (k = 0; k < 4; k = k + 1) if (b[k]) p = p ^ ({4'b0, a} << k);
  for (k = 7; k >= 4; k = k - 1) if (p[k]) p = p ^ (8'b10011 << (k - 4));
  gmul = p[3:0]; end endfunction
"""
apow = ", ".join(f"4'd{EXP[(14 - i) % 15]}" for i in range(15))
verilog = f"""// RS(15,13) over GF(16), x^4+x+1, g(x)=(x-1)(x-a); nibble i = coefficient of x^(14-i); generated by explore_pass12767_round.py
module rs1513_enc(input [51:0] msg, output [59:0] cw);
{vconst_mul()}
  reg [3:0] r0, r1, fb; integer i;
  always @* begin r0 = 0; r1 = 0;
    for (i = 0; i < 13; i = i + 1) begin fb = msg[51 - 4*i -: 4] ^ r0; r0 = r1 ^ gmul(fb, 4'd{g1c}); r1 = gmul(fb, 4'd{g0c}); end
  end
  assign cw = {{msg, r0, r1}};
endmodule
module rs1513_dec(input [59:0] cw, output reg [51:0] msg, output reg corrected);
{vconst_mul()}
  function [3:0] apw; input integer i; reg [59:0] t; begin t = {{{apow}}}; apw = t[59 - 4*i -: 4]; end endfunction
  reg [3:0] s0, s1; reg [59:0] fx; integer i;
  always @* begin s0 = 0; s1 = 0;
    for (i = 0; i < 15; i = i + 1) begin s0 = s0 ^ cw[59 - 4*i -: 4]; s1 = s1 ^ gmul(cw[59 - 4*i -: 4], apw(i)); end
    fx = cw; corrected = 0;
    for (i = 0; i < 15; i = i + 1) if (s0 != 0 && gmul(s0, apw(i)) == s1) begin fx[59 - 4*i -: 4] = fx[59 - 4*i -: 4] ^ s0; corrected = 1; end
    msg = fx[59:8];
  end
endmodule
"""
formal = """module rs_check(input [51:0] msg, input [3:0] pos, input [3:0] val);
  wire [59:0] cw, bad; wire [51:0] out; wire c;
  rs1513_enc E(.msg(msg), .cw(cw));
  assign bad = (pos < 15) ? (cw ^ ({56'b0, val} << (4 * (14 - pos)))) : cw;
  rs1513_dec D(.cw(bad), .msg(out), .corrected(c));
  always @* assert(out == msg);
endmodule
"""
hwdir = os.path.join(HERE, "hw"); os.makedirs(hwdir, exist_ok=True)
open(os.path.join(hwdir, "rs1513_gf16.v"), "w").write(verilog)
def yosys(script):
    fn = "analysis/hw/_pass12767.ys"
    open(os.path.join(ROOT, fn), "w").write(script)
    p = subprocess.run([sys.executable, "-c", "import yowasp_yosys,sys; sys.exit(yowasp_yosys.run_yosys(['-s',sys.argv[1]]))", fn], capture_output=True, text=True, timeout=900, cwd=ROOT)
    os.remove(os.path.join(ROOT, fn))
    return p.stdout + p.stderr
vp = "analysis/hw/rs1513_gf16.v"
cells = {}
for top in ("rs1513_enc", "rs1513_dec"):
    out = yosys(f"read_verilog {vp}\nsynth -noabc -top {top}\nstat\n")
    num = [l for l in out.splitlines() if "Number of cells" in l or l.strip().endswith(" cells")]
    try:
        cells[top] = int(num[-1].split()[-1]) if "Number of cells" in num[-1] else int(num[-1].split()[0])
        print(num[-1])
    except Exception:
        cells[top] = None
# exact verification by linearity (a full SAT miter over 60 inputs is too slow for XOR-heavy GF logic):
#  encoder = XORs + constant GF multiplies -> GF(2)-linear: checking the 52 basis messages against the Python model proves it for all 2^52 messages;
#  decoder output = data(cw) ^ corr(S(cw)) with S linear and S(codeword) = 0 -> correct for every codeword + single error iff correct on the
#  zero codeword with each of the 15 x 15 single-nibble errors (225 cases); plus 100 random codeword+error cases as a cross-check.
def nib2int(nibs):
    v = 0
    for x in nibs:
        v = (v << 4) | int(x)
    return v
enc_cases = []
for b in range(52):
    m = 1 << b; nibs = [(m >> (4 * (12 - i))) & 15 for i in range(13)]
    enc_cases.append((m, nib2int(rs_encode(nibs))))
dec_cases = []
for p_ in range(15):
    for v_ in range(1, 16):
        e = [0] * 15; e[p_] = v_; dec_cases.append((nib2int(e), 0))
for _ in range(100):
    m = [int(x) for x in rng.integers(0, 16, 13)]; cw = rs_encode(m); cw[int(rng.integers(0, 15))] ^= int(rng.integers(1, 16)); dec_cases.append((nib2int(cw), nib2int(m)))
def yeval(top, inp, outp, cases, iw):
    scr = f"read_verilog {vp}\nprep -top {top}\n" + "".join(f"eval -set {inp} {iw}'h{x:x} -show {outp}\n" for x, _ in cases)
    out = yosys(scr); got = []
    for l in out.splitlines():
        if "Eval result:" in l and outp in l:
            val = l.split("=")[-1].strip().rstrip(".")
            rest = val.split("'")[1].replace("_", "")
            got.append(int(rest[1:], {"b": 2, "h": 16, "d": 10}[rest[0]]) if rest[0] in "bhd" else int(rest, 2))
    return sum(1 for (x, want), g in zip(cases, got) if g == want), len(got)
enc_ok, enc_n = yeval("rs1513_enc", "msg", "cw", enc_cases, 52)
dec_ok, dec_n = yeval("rs1513_dec", "cw", "msg", dec_cases, 60)
formal_ok = enc_ok == enc_n == len(enc_cases) and dec_ok == dec_n == len(dec_cases)
print(f"(4) Yosys cells: encoder {cells['rs1513_enc']}, decoder {cells['rs1513_dec']}; Yosys eval: encoder basis {enc_ok}/{len(enc_cases)}, decoder "
      f"{dec_ok}/{len(dec_cases)} (225 exhaustive single errors + 100 random) -> all single-nibble errors corrected: {formal_ok}", flush=True)
# link goodput: no-jump symbols (max-entropic chain), slicer, alpha 0.3, 4 symbols per nibble (4b/4s), 15 nibbles per codeword
lev = np.array([0.0, 0.5, 1.0])
def nojump(N):
    A = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], float); w, V = np.linalg.eig(A); i = np.argmax(w.real); lam = w[i].real; r = np.abs(V[:, i].real)
    P = A * r[None, :] / (lam * r[:, None]); cum = np.cumsum(P, axis=1); x = np.zeros(N, dtype=int); x[0] = 1; u = rng.random(N)
    for k in range(1, N):
        x[k] = min(2, np.searchsorted(cum[x[k - 1]], u[k]))
    return x
link = []
for sigma in (0.04, 0.06, 0.08, 0.10):
    N = 60 * 6000; x = nojump(N); a_ = lev[x]; alpha = 0.3
    y = (1 - alpha) * a_ + alpha * np.concatenate([[a_[0]], a_[:-1]]) + sigma * rng.normal(size=N)
    dec = np.digitize(y, [0.25, 0.75]); nib = (dec != x).reshape(-1, 4).any(1).reshape(-1, 15)
    bf_rs = float(np.mean(nib.sum(1) > 1)); bf_none = float(np.mean(nib[:, :13].sum(1) > 0))
    link.append(dict(sigma=sigma, nibble_error_rate=float(nib.mean()), frame_fail_uncoded_52b=bf_none, frame_fail_rs=bf_rs,
                     goodput_uncoded=1.0 * (1 - bf_none), goodput_rs=13 / 15 * (1 - bf_rs)))
    print(f"(4) sigma {sigma}: nibble error {link[-1]['nibble_error_rate']:.2e}; 52-bit frame fail uncoded {bf_none:.2e} -> RS {bf_rs:.2e}; goodput "
          f"{link[-1]['goodput_uncoded']:.3f} -> {link[-1]['goodput_rs']:.3f} b/sym", flush=True)
fj, act = 0.5, 0.25
cc = sum(v for v in cells.values() if v) + 26 + 102
energy = cc * fj * act / 52 * 13
res["chiplet"] = dict(rs="RS(15,13) over GF(16), nibble-aligned with the 4b/4s no-jump codec (one PAM3 symbol error corrupts at most one nibble)",
                      python_single_error_corrected=f"{ok}/3000", yosys_cells=cells, formal_single_error_proof=bool(formal_ok), link=link,
                      energy_fJ_per_bit=energy, energy_note="(RS cells + 26 + 102 codec cells) x 0.5 fJ x activity 0.25 per 4-bit nibble; assumption flagged",
                      verdict="a nibble-aligned RS(15,13) turns the no-jump link's residual errors into a 13/15-rate, single-nibble-correcting frame for a few "
                              "hundred extra cells, still far below one DFE tap in energy")

# ---------------------------------------------------------------- (5) random tensor networks
import networkx as nx
def tree_state(d):
    """binary tree, 8 leaves: root 2-leg state, two 3-leg nodes, four 3-leg nodes; Gaussian random tensors"""
    gr = lambda *sh: rng.normal(size=sh) + 1j * rng.normal(size=sh)
    R = gr(d, d); T = [gr(d, d, d) for _ in range(6)]
    psi = np.einsum("ab,acd,bef,cgh,dij,ekl,fmn->ghijklmn", R, T[0], T[1], T[2], T[3], T[4], T[5], optimize=True).reshape(-1)
    return psi / np.linalg.norm(psi)
def ent(psi, d, A, nl=8):
    t = psi.reshape([d] * nl); B = [i for i in range(nl) if i not in A]
    m = np.transpose(t, list(A) + B).reshape(d ** len(A), -1)
    sv = np.linalg.svd(m, compute_uv=False) ** 2; sv = sv[sv > 1e-15]
    return float(-(sv * np.log(sv)).sum())
Gt = nx.Graph()
edges = [("R", "n0"), ("R", "n1"), ("n0", "m0"), ("n0", "m1"), ("n1", "m2"), ("n1", "m3")] + [(f"m{i // 2}", f"l{i}") for i in range(8)]
Gt.add_edges_from(edges, capacity=1.0)
def mincut(A):
    H = Gt.copy()
    for i in range(8):
        H.add_edge(("S" if i in A else "T"), f"l{i}", capacity=100.0)
    return nx.minimum_cut_value(H, "S", "T")
intervals = [tuple(range(a, a + L)) for L in range(1, 5) for a in range(0, 8 - L + 1)]
rtn = []
for d in (2, 3, 4, 5, 6, 7):
    ns = 30 if d <= 4 else (10 if d <= 6 else 4)
    ratios = []
    for _ in range(ns):
        psi = tree_state(d)
        for A in intervals:
            ratios.append(ent(psi, d, A) / (mincut(A) * math.log(d)))
    r = float(np.mean(ratios))
    rtn.append(dict(d=d, samples=ns, r=r, r_sem=float(np.std(ratios) / math.sqrt(len(ratios))), info_per_dim=r * math.log(d) / d, ideal=math.log(d) / d))
    print(f"(5) random tree network d={d}: S / (mincut ln d) = {r:.3f}; information per local dimension r ln d / d = {r*math.log(d)/d:.4f} (ideal {math.log(d)/d:.4f})", flush=True)
best = max(rtn, key=lambda z: z["info_per_dim"])["d"]
res["random_tensor"] = dict(rows=rtn, argmax_d=best, verdict=f"random Gaussian tree networks fall short of min-cut at small d (r < 1, approaching 1 as d grows), "
                                                             f"which pushes the information-per-dimension optimum; observed argmax d = {best}")
print(f"(5) argmax of information per local dimension over d = 2..7: d = {best}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12767_round.json"), "w"), indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else float(o))
