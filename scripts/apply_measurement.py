"""Apply an incoming measurement to the A vs B' odds (Claude track, Pass 12916). Prepares for the data the ledger is now waiting on.
 Under the ledger change policy (Pass 12915) a new measurement is the legitimate way to move the odds. This script computes the Bayes factor a
 result implies, from the certificates, without editing the ledger; record the result in a pass and then update analysis/toe_ledger.py.
 Modes:
   --belle2-null BR        Belle II inclusive B -> baryon + E_miss, 90% CL upper limit BR (signal-free): factor on B' = fraction of B'
                           (points reproducing the baryon asymmetry, Pass 12911 machinery) with required BR below the limit.
   --belle2-signal BR      a signal at BR: B' confirmed (A predicts none); reports where the value falls in B's predicted distribution.
   --haloscope-null LO HI G   a null over m_a in [LO, HI] ueV down to coupling G (GeV^-1): factor on A = 1 - P(m_a in range and g_A sqrt(f_DM) > G),
                           with A's mass band (Pass 12913/12914) and g_A = 0.4-1.7 g_KSVZ (flat in log), f_DM = 1 (pre-inflation).
   --mt MT ERR             a new top-quark pole mass (e.g. the FCC-ee threshold scan, ~0.04 GeV): if the quartic no longer vanishes below M_Pl
                           (absolute stability, M_t <~ 171.0) every quartic-zero completion is excluded; otherwise reports the new mu0 and A's
                           axion-mass band (scripts/watch_mu0_inputs.py machinery). Does not change A:B' by itself.
   --fsigma8 SHIFT ERR     a measured fractional fsigma8 offset from Planck-LCDM (e.g. -0.01 0.012): Bayes factor B'/A with B' predicting
                           -2..-3% (flat) and A predicting 0.
 Prints the factor and the resulting A:B' at the ledger's default (data/toe_ledger.json)."""
import argparse, json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = json.load(open(os.path.join(ROOT, "data", "toe_ledger.json"), encoding="utf-8"))
odds0 = L["odds_A_Bprime"]
rng = np.random.default_rng(12916); N = 2_000_000


def bprime_brneed():
    acp = 10 ** rng.uniform(-3, 0, N); TR = 10 ** rng.uniform(math.log10(6), math.log10(17), N); r = 10 ** rng.uniform(-1, 0, N)
    b = 1.3e-8 / (acp * TR / 60 * r)
    return b[b <= 1e-5]


def a_band():
    c = math.log10(2.78e10); s = 0.51                                      # toponium inputs, alpha_s 0.1181(7) (Pass 12913)
    return 230.0 * 2.476e10 / 10 ** rng.normal(c, s, N)


def report(lab, fA, fB):
    o = odds0 * fA / fB if fB > 0 else float("inf")
    print(f"{lab}: factor on A {fA:.3g}, on B' {fB:.3g} -> A:B' {odds0:.2f} -> {o:.3g}")
    return dict(measurement=lab, factor_A=fA, factor_Bprime=fB, odds_before=odds0, odds_after=o)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--belle2-null", type=float); ap.add_argument("--belle2-signal", type=float)
    ap.add_argument("--haloscope-null", nargs=3, type=float, metavar=("LO", "HI", "G"))
    ap.add_argument("--fsigma8", nargs=2, type=float, metavar=("SHIFT", "ERR"))
    ap.add_argument("--mt", nargs=2, type=float, metavar=("MT", "ERR"))
    a = ap.parse_args(); out = []
    if a.belle2_null:
        need = bprime_brneed(); out.append(report(f"Belle II inclusive null, BR < {a.belle2_null:g}", 1.0, float(np.mean(need < a.belle2_null))))
    if a.belle2_signal:
        need = bprime_brneed(); q = float(np.mean(need < a.belle2_signal))
        print(f"Belle II signal at BR = {a.belle2_signal:g}: A predicts none (A excluded); the value sits at quantile {q:.2f} of B's required-BR distribution")
        out.append(dict(measurement="Belle II signal", factor_A=0.0, quantile_in_Bprime=q))
    if a.haloscope_null:
        lo, hi, G = a.haloscope_null; ma = a_band(); gK = 3.92e-16 * ma
        gA = gK * 10 ** rng.uniform(math.log10(0.4), math.log10(1.7), N)
        excl = (ma >= lo) & (ma <= hi) & (gA > G)
        out.append(report(f"haloscope null {lo:g}-{hi:g} ueV, g < {G:g}", float(1 - excl.mean()), 1.0))
    if a.fsigma8:
        x, e = a.fsigma8
        sB = np.linspace(-0.03, -0.02, 201); LB = float(np.mean(np.exp(-(x - sB) ** 2 / (2 * e * e)))); LA = math.exp(-x * x / (2 * e * e))
        out.append(report(f"fsigma8 offset {x:+.3f} +- {e:.3f}", LA, LB))
    if a.mt:
        import importlib.util
        spec = importlib.util.spec_from_file_location("w", os.path.join(ROOT, "scripts", "watch_mu0_inputs.py")); w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
        src = open(os.path.join(ROOT, "analysis", "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
        G = {"__file__": os.path.join(ROOT, "analysis", "toe_pass12703_round.py")}; exec(src, G)
        m0 = G["mu0"](a.mt[0], a3=0.1181)
        if not math.isfinite(m0) or m0 > 2.4e18:
            print(f"M_t = {a.mt[0]}: no quartic zero below M_Pl (absolute stability): ALL quartic-zero completions (A, B', hybrid) are excluded")
            out.append(dict(measurement=f"M_t = {a.mt[0]} +- {a.mt[1]}", all_excluded=True))
        else:
            r = w.recompute(a.mt[0], a.mt[1], 0.1181, 0.0007)
            out.append(dict(measurement=f"M_t = {a.mt[0]} +- {a.mt[1]}", all_excluded=False, mu0=r["mu0"], m_a_median=r["m_a_median"], m_a_68=r["m_a_68"]))
    if not out: ap.print_help()
    else: print(json.dumps(out, indent=1))
