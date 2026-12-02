r"""Pass 12778 (1): the deconfinement-margin vs SM-structure frontier of local balanced SM codes.
For every bipartition of the 14-site long check r = c - a into two ancilla-chain pieces (sizes >= 2, 16 qutrits) and a random sample of
3-piece splits (17 qutrits): class-sum ratio R = C_m / C_J (Pass 12777 convention), the number of holomorphic neutral invariants kept at
weight 3, and the max check weight.  Pareto frontier over (R, invariants kept).  Plus the other track's split codes (17/19/28 qutrits,
toe_20261201_balanced_SM_split_search.json), whose ratios were quoted per representative, re-evaluated with class sums.
usage: py -3 analysis/explore_pass12778_frontier.py"""
import json, os, io, contextlib, itertools, time
import numpy as np
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12777_classratio.py"), encoding="utf-8").read().split("out = {}")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12777_classratio.py"), "__name__": "z"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
class_ratio, gadget, supp, holv, r = (G[k] for k in ("class_ratio", "gadget", "supp", "holv", "r"))
supp = [int(s) for s in supp]
amp = G["amp"]


def _rank3(M):
    M = np.array(M, dtype=np.int64) % 3; r_ = 0
    for c_ in range(M.shape[1]):
        piv = next((i for i in range(r_, M.shape[0]) if M[i, c_]), None)
        if piv is None:
            continue
        M[[r_, piv]] = M[[piv, r_]]; M[r_] = (M[r_] * M[r_, c_]) % 3          # inverse of 1 is 1, of 2 is 2
        for i in range(M.shape[0]):
            if i != r_ and M[i, c_]:
                M[i] = (M[i] - M[i, c_] * M[r_]) % 3
        r_ += 1
    return r_


def class_ratio_lw(SA, SB, wmax=5):
    """Low-weight version of class_ratio: enumerate vectors by weight, no full rowspace (for n up to ~30)."""
    n = SA.shape[1]; rA = _rank3(SA); rB = _rank3(SB)
    def logicals(S_det, S_stab, rS):
        for w in range(1, wmax + 1):
            found = []
            for sup in itertools.combinations(range(n), w):
                for vals in itertools.product((1, 2), repeat=w):
                    v = np.zeros(n, dtype=np.int64); v[list(sup)] = vals
                    if ((S_det @ v) % 3).any():
                        continue
                    if _rank3(np.vstack([S_stab, v])) == rS:
                        continue
                    found.append(v)
            if found:
                return w, found
        return None, []
    dA, lA = logicals(SA, SB, rB); dB, lB = logicals(SB, SA, rA)
    LA = lA[0]; LB = next(v for v in lB if int(LA @ v) % 3 == 1)
    cA = [v for v in lA if int(LB @ v) % 3 == 1]; cB = [v for v in lB if int(LA @ v) % 3 == 1]
    CJ = float(sum(amp(v, SA, scale=2) for v in cA)); Cm = float(sum(amp(v, SB) for v in cB))
    return dict(dA=int(dA), dB=int(dB), n_classA=len(cA), n_classB=len(cB), C_J_class=CJ, C_m_class=Cm, R=(Cm / CJ) if dA == dB else None)


def evaluate(parts):
    SX, SZ, _ = gadget(parts)
    nh = sum(1 for v in holv if all(((r[list(P)] * v[list(P)]).sum()) % 3 == 0 for P in parts))
    try:
        cr = class_ratio(SX, SZ)
    except Exception as e:
        return dict(parts=parts, error=str(e))
    return dict(parts=parts, n=int(SX.shape[1]), holomorphic_weight3=nh, max_X_weight=int((SX != 0).sum(1).max()),
                max_Z_weight=int((SZ != 0).sum(1).max()), **cr)


if __name__ == "__main__":
    out = {}
    T = json.load(open(os.path.join(ROOT, "data", "toe_20261201_balanced_SM_split_search.json")))
    other = []
    for res in T["results"]:
        X = np.array(res["X"]) % 3; Z = np.array(res["Z"]) % 3
        cr = class_ratio_lw(X, Z)
        other.append(dict(cap=res["cap"], n=res["n"], neutral_weights=res["neutralWeights"], **cr))
        print(f"other track cap {res['cap']} n={res['n']}: {cr}", flush=True)
    out["other_track_codes"] = other
    cr86 = class_ratio_lw(*gadget([[1, 3, 6, 7, 10, 12, 13, 14], [2, 4, 5, 8, 9, 11]])[:2]); print("8+6 via low-weight path:", cr86, flush=True)
    t0 = time.time(); e86 = evaluate([[1, 3, 6, 7, 10, 12, 13, 14], [2, 4, 5, 8, 9, 11]])
    print(f"8+6 check: {e86} ({time.time()-t0:.1f}s)", flush=True)
    bip = []
    rest = supp[1:]
    for k in range(1, len(rest) + 1):
        for comb in itertools.combinations(rest, k):
            P1 = [supp[0]] + list(comb); P2 = [s for s in supp if s not in P1]
            if len(P1) >= 2 and len(P2) >= 2:
                bip.append([P1, P2])
    rng = np.random.default_rng(12778); tri = []
    for _ in range(1500):
        perm = list(map(int, rng.permutation(supp))); a, b = sorted(rng.choice(np.arange(2, len(supp) - 1), 2, replace=False))
        if b - a >= 2 and len(supp) - b >= 2:
            tri.append([sorted(perm[:a]), sorted(perm[a:b]), sorted(perm[b:])])
    print(f"{len(bip)} bipartitions, {len(tri)} tripartitions", flush=True)
    with Pool(8) as pool:
        B = pool.map(evaluate, bip, chunksize=16)
        print(f"bipartitions done ({time.time()-t0:.0f}s)", flush=True)
        Tr = pool.map(evaluate, tri, chunksize=16)
    for name, S in (("bipartitions", B), ("tripartitions", Tr)):
        ok = [s for s in S if s.get("R")]
        front = {}
        for s in ok:
            h = s["holomorphic_weight3"]
            if h not in front or s["R"] > front[h]["R"]:
                front[h] = s
        dec = {h: sum(1 for s in ok if s["holomorphic_weight3"] == h and s["R"] > 2.65) for h in range(5)}
        tot = {h: sum(1 for s in ok if s["holomorphic_weight3"] == h) for h in range(5)}
        out[name] = dict(n_total=len(S), n_balanced=len(ok), frontier={str(h): front[h] for h in sorted(front)},
                         deconfined_fraction_by_invariants={str(h): [dec[h], tot[h]] for h in range(5)})
        print(f"{name}: balanced {len(ok)}/{len(S)}", flush=True)
        for h in sorted(front):
            f = front[h]
            print(f"   keeps {h} holomorphic: best R {f['R']:.2f} (class sizes {f['n_classA']}/{f['n_classB']}, max X wt {f['max_X_weight']}) "
                  f"parts {f['parts']}; R > 2.65 in {dec[h]}/{tot[h]}", flush=True)
    out["all_bipartitions"] = [dict(parts=s["parts"], R=s.get("R"), h=s.get("holomorphic_weight3"), nA=s.get("n_classA"), wX=s.get("max_X_weight")) for s in B]
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12778_frontier.json"), "w"), indent=1)
