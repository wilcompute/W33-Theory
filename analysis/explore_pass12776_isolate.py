r"""Pass 12776 (4b): from the exact flat-manifold H_eff (explore_pass12776_lowdin.py, saved as data/explore_pass12776_heff.npy):
the resonant cluster of f_a (states at zero detuning linked by any coupling), the transfer it implies, and a search for single-qutrit
diagonal fields lambda * [link l has value v] (free on hardware; first order in the flat manifold) that isolate the (f_a, f_b) pair.
usage: py -3 analysis/explore_pass12776_isolate.py"""
import json, math, os, io, contextlib
import numpy as np
from scipy.linalg import eigh
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12771_trotter.py"), encoding="utf-8").read().split("# sparse electric term")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12771_trotter.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
digits, cand, NL, flat = G["digits"], G["cand"], G["NL"], G["flat"]
Pidx = np.where(flat)[0]; nP = len(Pidx)
a = int(cand[0]); b = next(int(c) for c in cand[1:] if ((digits[:, c] - digits[:, a]) % 3 != 0).sum() == 4)
ia, ib = int(np.where(Pidx == a)[0][0]), int(np.where(Pidx == b)[0][0])
Hs = np.load(os.path.join(ROOT, "data", "explore_pass12776_heff.npy"))
t_ab = Hs[ia, ib]
D = np.diag(Hs); res_ = np.abs(D - D[ia]) < 1e-5; strong = np.abs(Hs) > 1e-5
cl = {ia}; frontier = [ia]
while frontier:
    i = frontier.pop()
    for j in np.where(strong[i] & res_)[0]:
        if j not in cl:
            cl.add(int(j)); frontier.append(int(j))
cl = sorted(cl)
sub = Hs[np.ix_(cl, cl)]
print(f"resonant cluster of f_a: {len(cl)} states; f_b in it: {ib in cl}; couplings inside (abs) {sorted(set(np.round(np.abs(sub[np.triu_indices(len(cl), 1)]), 7)))[-4:]}", flush=True)


def transfer(Hm, T, n=4000):
    ew, ev = eigh(Hm); ts = np.linspace(0, T, n)
    Pb = (np.abs((ev[ib] * ev[ia])[None, :] @ np.exp(-1j * np.outer(ew, ts))) ** 2)[0]
    k = int(np.argmax(Pb)); return float(Pb[k]), float(ts[k])


T = 4 * math.pi / abs(2 * t_ab)
base = transfer(Hs, T)
ci = [cl.index(ia), cl.index(ib)]
ew, ev = eigh(sub); ts = np.linspace(0, T, 4000)
Pc = (np.abs((ev[ci[1]] * ev[ci[0]])[None, :] @ np.exp(-1j * np.outer(ew, ts))) ** 2)[0]
print(f"full 243-state max P_b {base[0]:.3f} at t={base[1]:.0f}; resonant cluster alone {Pc.max():.3f}", flush=True)
fields = []; Hcur = Hs.copy(); cur = base
for it in range(6):
    best = None
    for l in range(NL):
        for v in range(3):
            proj = (digits[l, Pidx] == v).astype(float)
            if proj[ia] != proj[ib]:
                continue
            for lam in (-0.02, -0.01, -0.005, -0.0025, 0.0025, 0.005, 0.01, 0.02):
                r = transfer(Hcur + lam * np.diag(proj), T, 2000)
                if best is None or r[0] > best[0][0]:
                    best = (r, l, v, lam)
    if best[0][0] <= cur[0] + 2e-3:
        break
    cur, l, v, lam = best; Hcur = Hcur + lam * np.diag((digits[l, Pidx] == v).astype(float)); fields.append(dict(link=l, value=v, lam=lam))
    print(f"  field {it+1}: link {l} = {v}, lambda {lam}: max P_b {cur[0]:.3f} at t = {cur[1]:.0f}", flush=True)
out = dict(t_ab=float(t_ab), cluster_size=len(cl), cluster_alone_max=float(Pc.max()), base_max_Pb=base[0], base_t=base[1], fields=fields,
           isolated_max_Pb=cur[0], t_first_max=cur[1], two_qutrit_gates_dt0p2=32 * int(math.ceil(cur[1] / 0.2)),
           pair_limit_t=math.pi / abs(2 * t_ab), pair_limit_gates_dt0p2=32 * int(math.ceil(math.pi / abs(2 * t_ab) / 0.2)))
print("result:", out, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12776_isolate.json"), "w"), indent=1)
