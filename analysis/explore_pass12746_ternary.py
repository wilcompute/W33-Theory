"""Pass 12746 (5): ternary-weight (BitNet b1.58) matrix units vs INT4/INT8: energy per multiply-accumulate in the memory-bound decode regime.
Literature-level energies (Horowitz ISSCC 2014, 45 nm, scaled ~0.4x to ~5-7 nm): INT8 add 0.03 pJ, INT8 mult 0.2 pJ, INT32 add 0.1 pJ ;
HBM3 ~3.9 pJ/bit, LPDDR5 ~5 pJ/bit, on-chip SRAM ~0.1-0.2 pJ/bit (large arrays).  Ternary weight x INT8 activation = sign-select + add.
Storage: 5 trits per byte (1.6 b/weight, 99.1% of log2 3).  Decode: every weight read once per token (batch 1)."""
import json, math, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = 0.4
e = dict(add8=0.03 * s, mul8=0.2 * s, add32=0.1 * s, mul4=0.2 * s / 3.5)
mac = {"ternary (sign-select + INT32 accumulate)": e["add32"] * 0.6, "INT4 x INT8": e["mul4"] + e["add32"],
       "INT8 x INT8": e["mul8"] + e["add32"], "FP16 (mult 1.1 + add 0.4, x0.4)": (1.1 + 0.4) * s}
bits = {"ternary (sign-select + INT32 accumulate)": 1.6, "INT4 x INT8": 4.0, "INT8 x INT8": 8.0, "FP16 (mult 1.1 + add 0.4, x0.4)": 16.0}
rows = []
for k in mac:
    for mem, pjb in (("HBM3", 3.9), ("LPDDR5", 5.0), ("SRAM-resident", 0.15)):
        tot = mac[k] + bits[k] * pjb
        rows.append(dict(scheme=k, memory=mem, mac_pJ=mac[k], weight_fetch_pJ=bits[k] * pjb, total_pJ=tot))
def total(k, mem):
    return [r["total_pJ"] for r in rows if r["scheme"] == k and r["memory"] == mem][0]
gain_hbm = total("INT4 x INT8", "HBM3") / total("ternary (sign-select + INT32 accumulate)", "HBM3")
gain_sram = total("INT4 x INT8", "SRAM-resident") / total("ternary (sign-select + INT32 accumulate)", "SRAM-resident")
native_ternary_logic_share = mac["ternary (sign-select + INT32 accumulate)"] / total("ternary (sign-select + INT32 accumulate)", "HBM3")
J_token_2B = 2.0e9 * total("ternary (sign-select + INT32 accumulate)", "LPDDR5") * 1e-12
out = dict(rows=rows, gain_vs_int4_HBM=gain_hbm, gain_vs_int4_SRAM=gain_sram, compute_share_ternary_HBM=native_ternary_logic_share,
           J_per_token_2B_LPDDR5=J_token_2B,
           verdict="in memory-bound decode, energy per MAC is ~99% weight fetch; ternary's 2.5x gain over INT4 comes from 1.6-bit packing in "
                   "BINARY memory, not from ternary logic (the multiplier-free MAC is <1% of the total). Even SRAM-resident, fetch still "
                   "dominates (~90%) and the gain stays 2.5x. A 2B-parameter ternary model needs ~16 mJ/token of weight traffic "
                   "on LPDDR5 -- same order as the bitnet.cpp CPU measurements' scale")
for r in rows:
    if r["memory"] != "LPDDR5":
        print(f"{r['scheme']:42s} {r['memory']:14s}: MAC {r['mac_pJ']:.3f} pJ + fetch {r['weight_fetch_pJ']:.2f} pJ = {r['total_pJ']:.2f} pJ")
print(f"ternary vs INT4: x{gain_hbm:.2f} (HBM), x{gain_sram:.2f} (SRAM-resident); ternary compute share {100*native_ternary_logic_share:.2f}%; "
      f"2B model weight traffic {J_token_2B*1e3:.0f} mJ/token (LPDDR5)")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12746_ternary.json"), "w"), indent=1)
