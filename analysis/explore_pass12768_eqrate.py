r"""Pass 12768 add-on: link budget at EQUAL BIT RATE.
The main budget compares schemes at equal symbol rate, which flatters NRZ. Here every scheme carries the same bit rate, so its baud is 1/rate relative
to a reference; channel impairments scale with baud: ISI alpha ~ baud (fixed channel time constant), jitter in UI ~ baud (fixed jitter in seconds),
crosstalk ~ baud (edge-rate coupling), noise sigma ~ sqrt(baud) (bandwidth).  Reference = the scheme with rate 1 (NRZ / 4b4s) at the preset values.
usage: py -3 analysis/explore_pass12768_eqrate.py"""
import json, math, os, sys, itertools, re, warnings
import numpy as np
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12768_round.py"), encoding="utf-8").read()
part = src.split("# ---------------------------------------------------------------- (4) link budget with crosstalk and jitter")[1].split("CH = {")[0]
G = dict(np=np, math=math, os=os, re=re, itertools=itertools, HERE=HERE, rng=np.random.default_rng(127682))
exec(part, G)
tx, rx_bits, channel_rx, SCHEMES, lev = G["tx"], G["rx_bits"], G["channel_rx"], G["SCHEMES"], G["lev"]
CH = {"clean D2D": dict(alpha=0.1, sigma=0.03, jitter=0.03, xt=0.05), "moderate": dict(alpha=0.25, sigma=0.04, jitter=0.06, xt=0.10),
      "harsh": dict(alpha=0.35, sigma=0.05, jitter=0.10, xt=0.15)}
NNIB = 15 * 2400
rows = []
for chn, ch0 in CH.items():
    for dfe in (False, True):
        line = []
        for sc, rate in SCHEMES.items():
            b = 1.0 / rate                                    # baud relative to a rate-1 scheme at the same bit rate
            ch = dict(alpha=min(0.6, ch0["alpha"] * b), sigma=ch0["sigma"] * math.sqrt(b), jitter=ch0["jitter"] * b, xt=ch0["xt"] * b)
            bits, sym = tx(sc, NNIB); _, agg = tx(sc, NNIB)
            dec = channel_rx(sym, agg[:len(sym)], ch, dfe, nrz=(sc == "NRZ"))
            if sc == "NRZ":
                rb = (dec == 2).astype(int); er = np.zeros(len(rb), dtype=bool)
            else:
                rb, er = rx_bits(sc, dec, len(bits))
            ne = ((rb != bits) & ~er).reshape(-1, 4).any(1); nx = er.reshape(-1, 4).any(1); ne &= ~nx
            E = ne.reshape(-1, 15).sum(1); X = nx.reshape(-1, 15).sum(1)
            best = max(((t, (15 - 2 * t) / 15 * (1 - float(np.mean(2 * E + X > 2 * t)))) for t in (0, 1, 2, 3)), key=lambda z: z[1])
            # delivered fraction of the offered bit rate (same for all schemes), and switching energy per bit at that rate
            sw = float(np.mean(np.diff(lev[sym]) ** 2)) / rate
            rows.append(dict(channel=chn, receiver="DFE" if dfe else "slicer", scheme=sc, baud=b, scaled=ch, best_t=best[0], delivered_fraction=best[1],
                             symbol_error=float(np.mean(dec != sym)), switching_energy_per_bit=sw))
            line.append(f"{sc} {best[1]:.3f} (t={best[0]})")
        win = max([r for r in rows if r["channel"] == chn and r["receiver"] == ("DFE" if dfe else "slicer")], key=lambda r: (r["delivered_fraction"], -r["switching_energy_per_bit"]))
        print(f"{chn:9s} {'DFE   ' if dfe else 'slicer'} equal bit rate, delivered fraction: " + "; ".join(line) + f" -> best {win['scheme']}", flush=True)
sw = {r["scheme"]: r["switching_energy_per_bit"] for r in rows if r["channel"] == "clean D2D" and r["receiver"] == "slicer"}
print("switching energy per bit (swing^2 units):", {k: round(v, 4) for k, v in sw.items()}, flush=True)
json.dump(dict(rows=rows, switching_energy_per_bit=sw,
               model="equal bit rate: baud ~ 1/rate; alpha, jitter(UI), crosstalk ~ baud; sigma ~ sqrt(baud); reference = rate-1 scheme at preset values"),
          open(os.path.join(ROOT, "data", "explore_pass12768_eqrate.json"), "w"), indent=1, default=float)
