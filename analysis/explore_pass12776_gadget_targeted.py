r"""Pass 12776 (1b): targeted ancilla-chain splitting of the weight-14 check that keeps all four holomorphic SM invariants as weight-3
logicals: every piece P must satisfy sum_{i in P} r_i v_i = 0 mod 3 for each holomorphic logical vector v.  Exhaustive over 7+7 splits,
random-filtered for 5+5+4 and 4+4+3+3; survivors through the Pass 12774 statistics.
usage: py -3 analysis/explore_pass12776_gadget_targeted.py"""
import json, os, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12776_gadget.py"), encoding="utf-8").read().split("rng = np.random")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12776_gadget.py"), "__name__": "y"}
exec(src, G)
supp, r, holv, evaluate = G["supp"], G["r"], G["holv"], G["evaluate"]
Hm = np.array(holv)
ok = lambda P: not ((Hm[:, list(P)] * r[list(P)]).sum(1) % 3).any()
res = {}
t0 = time.time()
two = [(P, tuple(x for x in supp if x not in P)) for P in itertools.combinations(supp, 7) if supp[0] in P]
two = [p for p in two if ok(p[0]) and ok(p[1])]
print(f"7+7 splits keeping all 4 holomorphic: {len(two)} ({time.time()-t0:.0f}s)", flush=True)
rng = np.random.default_rng(3)
def sample(sizes, N):
    found = set()
    for _ in range(N):
        perm = list(rng.permutation(supp)); parts = []; i = 0
        for s in sizes:
            parts.append(tuple(sorted(perm[i:i + s]))); i += s
        if all(ok(P) for P in parts):
            found.add(tuple(parts))
    return list(found)
cands = {"7+7": two[:40], "5+5+4": sample((5, 5, 4), 400000)[:40], "4+4+3+3": sample((4, 4, 3, 3), 400000)[:40]}
for k, lst in cands.items():
    ev = [evaluate(list(map(list, p)), k) for p in lst]
    bal = [e for e in ev if e["dA"] == e["dB"]]
    full = [e for e in ev if e["holomorphic_weight3"] == 4]
    best = max(bal, key=lambda e: min(e.get("g_m_over_J_range", [0]))) if bal else None
    res[k] = dict(n_filtered=len(lst), n_balanced=len(bal), n_all4=len(full),
                  census={f"({e['dA']},{e['dB']})": sum(1 for x in ev if (x['dA'], x['dB']) == (e['dA'], e['dB'])) for e in ev},
                  deconfined=sum(1 for e in bal if e.get("deconfined")), best=best)
    print(f"{k}: {len(lst)} holomorphic-preserving splits, census {res[k]['census']}, balanced {len(bal)}, deconfined {res[k]['deconfined']}; "
          f"best g_m/J {best and best['g_m_over_J_range']}, max X wt {best and best['max_X_weight']}, Z wt {best and best['max_Z_weight']}", flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12776_gadget_targeted.json"), "w"), indent=1, default=str)
