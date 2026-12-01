r"""Pass 12776 (1): can the weight-14 fifth check of the balanced SM code be made local without losing balance?
Weight reduction by an ancilla chain: split r = r_1 + ... + r_m (disjoint supports, max piece weight p) and replace r by the m checks
r_1 + y_1, r_2 - y_1 + y_2, ..., r_m - y_{m-1} on m - 1 new gauge-singlet ancilla qutrits; Z checks = nullspace([X checks; c]) on the
enlarged register.  The X-check sum still equals r, k = 1 is kept.  For p = 7, 5, 4, 3 and random / charge-grouped partitions: distances
(dA, dB), g_m/J (Pass 12774 statistics), how many of the 4 holomorphic SM invariants stay weight-3 logicals (each piece must annihilate
them), and the largest X- and (greedy minimum-weight basis) Z-check weight.  Baseline: original sign-bit X checks have weight ~8.
usage: py -3 analysis/explore_pass12776_gadget.py"""
import json, os, io, contextlib, itertools, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12774_round.py"), encoding="utf-8").read().split("codes = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12774_round.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
W15, stats, nullspace_mod, rowspace, field, colour, nuc = (G[k] for k in ("W15", "stats", "nullspace_mod", "rowspace", "field", "colour", "nuc"))
W = np.array(W15); c = (-W[:, 4]) % 3
GX = (((1 - W[:, :4].T) // 2) * c) % 3
a = np.zeros(15, dtype=np.int64); a[[0, 13, 14]] = [1, 2, 1]
r = (c - a) % 3; supp = list(np.nonzero(r)[0])
lab = [field(tuple(w)) for w in W15]
qn = lambda i: np.array([lab[i]["Y"], lab[i]["T3L"]] + list(colour(tuple(W15[i]))))
qN = np.array([field(tuple(nuc))["Y"], field(tuple(nuc))["T3L"]] + list(colour(tuple(nuc))))
hol = [s for s in itertools.combinations(range(15), 3) if 14 in s and np.allclose(sum(qn(i) for i in s) + qN, 0)]
SX5 = np.vstack([GX, r]) % 3
holv = []
for s in hol:   # the logical vector on each holomorphic support
    for vals in itertools.product((1, 2), repeat=3):
        v = np.zeros(15, dtype=np.int64); v[list(s)] = vals
        if not ((SX5 @ v) % 3).any() and (c @ v) % 3:
            holv.append(v); break
print(f"r weight {len(supp)}; holomorphic supports {hol}; logical vectors found {len(holv)}", flush=True)


def minweight_basis(M):
    R = [x for x in rowspace(M % 3) if x.any()]; R.sort(key=lambda x: (x != 0).sum()); target = rank3(M); basis = []
    for x in R:
        if rank3(np.array(basis + [x])) > len(basis):
            basis.append(x)
        if len(basis) == target:
            break
    return np.array(basis)


def rank3(M):
    M = np.array(M) % 3; rk = 0
    for col in range(M.shape[1]):
        piv = next((i for i in range(rk, M.shape[0]) if M[i, col]), None)
        if piv is None:
            continue
        M[[rk, piv]] = M[[piv, rk]]; M[rk] = M[rk] * pow(int(M[rk, col]), -1, 3) % 3
        for i in range(M.shape[0]):
            if i != rk and M[i, col]:
                M[i] = (M[i] - M[i, col] * M[rk]) % 3
        rk += 1
    return rk


def gadget(parts):
    m = len(parts); n = 15 + m - 1
    rows = [np.concatenate([g, np.zeros(m - 1, dtype=np.int64)]) for g in GX]
    for k, P in enumerate(parts):
        x = np.zeros(n, dtype=np.int64); x[list(P)] = r[list(P)]
        if k < m - 1:
            x[15 + k] = 1
        if k > 0:
            x[15 + k - 1] = 2
        rows.append(x)
    SX = np.array(rows) % 3; cc = np.concatenate([c, np.zeros(m - 1, dtype=np.int64)])
    SZ = nullspace_mod(np.vstack([SX, cc]) % 3, 3) % 3
    return SX, SZ, cc


def evaluate(parts, name):
    SX, SZ, cc = gadget(parts)
    with contextlib.redirect_stdout(io.StringIO()):
        st = stats(SX, SZ, name)
    nh = sum(1 for v in holv if all(((r[list(P)] * v[list(P)]).sum()) % 3 == 0 for P in parts))
    SZm = minweight_basis(SZ)
    st.update(parts=[[int(i) for i in P] for P in parts], n_qutrits=int(SX.shape[1]), max_X_weight=int((SX != 0).sum(1).max()),
              max_Z_weight=int((SZm != 0).sum(1).max()), holomorphic_weight3=nh)
    return st


rng = np.random.default_rng(7)
base_SZ = nullspace_mod(np.vstack([SX5, c]) % 3, 3) % 3
baseline = dict(orig_X_weights=[int(x) for x in (GX != 0).sum(1)], r_weight=len(supp), Z_weight_balanced=int((minweight_basis(base_SZ) != 0).sum(1).max()))
print("baseline:", baseline, flush=True)
results = {}
for p in (7, 5, 4, 3):
    t0 = time.time(); m = -(-len(supp) // p); cands = []
    tries = []
    for _ in range(60):
        perm = list(rng.permutation(supp)); tries.append([perm[i * p:(i + 1) * p] for i in range(m)])
    # charge-grouped: sort by field label so pieces collect like fields
    srt = sorted(supp, key=lambda i: (lab[i]["field"], i)); tries.append([srt[i * p:(i + 1) * p] for i in range(m)])
    # holomorphic-aware: pieces that annihilate every holomorphic logical (greedy search)
    for t in tries:
        try:
            cands.append(evaluate(t, f"p{p}"))
        except Exception as e:
            pass
    bal = [x for x in cands if x["dA"] == x["dB"]]
    keyf = lambda x: (x["holomorphic_weight3"], min(x.get("g_m_over_J_range", [0])), -x["max_Z_weight"])
    best = max(bal, key=keyf) if bal else None
    results[f"p{p}"] = dict(pieces=m, ancillas=m - 1, tried=len(cands), balanced=len(bal),
                            dist_census={f"{k}": v for k, v in zip(*np.unique([f"({x['dA']},{x['dB']})" for x in cands], return_counts=True))},
                            best=best, max_holomorphic_kept=max((x["holomorphic_weight3"] for x in bal), default=None),
                            deconfined_fraction=float(np.mean([x.get("deconfined", False) for x in bal])) if bal else None)
    b = best or {}
    print(f"p={p}: {m} pieces, {len(cands)} partitions, distance census {results[f'p{p}']['dist_census']}, balanced {len(bal)}, "
          f"deconfined fraction {results[f'p{p}']['deconfined_fraction']}; best: g_m/J {b.get('g_m_over_J_range')}, holomorphic kept {b.get('holomorphic_weight3')}/4, "
          f"max X weight {b.get('max_X_weight')}, max Z weight {b.get('max_Z_weight')} ({time.time()-t0:.0f}s)", flush=True)
json.dump(dict(baseline=baseline, holomorphic_supports=[list(map(int, s)) for s in hol], results=results),
          open(os.path.join(ROOT, "data", "explore_pass12776_gadget.json"), "w"), indent=1, default=str)
