r"""Pass 12781 (2): a cage that works ONLY at leading order, tested nonperturbatively.  The qutrit Shor block-phase cage is exact to all
orders by symmetry (Pass 12780).  Break the symmetry: weight the two S_A (hopping-detecting) checks of block 0 by w0 = 1.3.  The three
block hopping representatives then have unequal leading amplitudes a_0 < a_1 = a_2; continuous phases (0, phi, -phi) with
a_0 + 2 a_1 cos(phi) = 0 cancel the leading class sum exactly, but higher orders no longer cancel.  Using the full 1.6M-state two-block
model (explore_pass12780_simultaneous.py machinery with weighted energies):
  (a) hopping only (g = 0), caged      -> residual J from higher-order pure hopping (leading-order-only cage)
  (b) simultaneous g = h, caged          -> residual J from higher orders + matter-hopping mixing
  (c) simultaneous g = h, uncaged        -> reference
usage: py -3 analysis/explore_pass12781_leadingcage.py [g]"""
import json, os, sys, time, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12780_simultaneous.py"), encoding="utf-8").read().split('if __name__ == "__main__":')[0]
G = {"__file__": os.path.join(HERE, "explore_pass12780_simultaneous.py"), "__name__": "s"}
exec(src, G)
w0 = 1.3
wA = np.array([w0, w0, 1, 1, 1, 1], float)                                  # weights of the six S_A rows (block 0 first)
SA, SB, cR, eR = G["SA"], G["SB"], G["cR"], G["eR"]
viol_c_w = (((cR @ SA.T) % 3 != 0) * wA[None, :]).sum(1)
de, dc = G["de"], G["dc"]
G["diag"][:] = (G["viol_e"][:, None, None] + G["viol_e"][None, :, None] + 2 * viol_c_w[None, None, :]).reshape(-1)


def wamp(rep, checks, w):
    sup = list(np.nonzero(rep)[0]); tot = 0.0
    for order in itertools.permutations(sup):
        e = np.zeros(len(rep), dtype=np.int64); den = 1.0
        for k in range(len(sup) - 1):
            e[order[k]] = rep[order[k]]; den *= float(w[((checks @ e) % 3 != 0)].sum())
        tot += 1 / den
    return tot


reps = [np.array([1, 1, 1, 0, 0, 0, 0, 0, 0]), np.array([0, 0, 0, 1, 1, 1, 0, 0, 0]), np.array([0, 0, 0, 0, 0, 0, 1, 1, 1])]
a = [wamp(v, SA, 2 * wA) for v in reps]
phi = float(np.arccos(-a[0] / (2 * a[1])))
cage = np.zeros(9); cage[3] = phi; cage[6] = -phi                              # one site per block carries the block phase
lead = abs(a[0] + a[1] * np.exp(1j * phi) + a[2] * np.exp(-1j * phi))
print(f"weighted leading amplitudes {np.round(a, 5).tolist()}, phi = {phi:.6f} rad, leading caged |C| = {lead:.2e}", flush=True)
g = float(sys.argv[1]) if len(sys.argv) > 1 else 0.1
path = os.path.join(ROOT, "data", "explore_pass12781_leadingcage.json")
out = json.load(open(path)) if os.path.exists(path) else dict(w0=w0, amps=a, phi=phi, leading_caged=lead, rows=[])
done = {(r["g"], r["h"], r["phases"]) for r in out["rows"]}
for (gg, hh, lab, th) in ((0.0, g, "caged", cage), (g, g, "caged", cage), (g, g, "no phase", np.zeros(9))):
    if (gg, hh, lab) in done: continue
    t0 = time.time(); lev, herm = G["low_levels_lobpcg"](gg, hh, th); f = G["fit"](lev)
    row = dict(g=gg, h=hh, phases=lab, levels=lev.tolist(), hermiticity=herm, **f, seconds=time.time() - t0); out["rows"].append(row)
    print(f"g={gg} h={hh} [{lab}]: g_m {f['g_m']:.4e} |J| {f['J']:.4e} rms {f['rms']:.1e} ({row['seconds']:.0f}s)", flush=True)
    json.dump(out, open(path, "w"), indent=1)
