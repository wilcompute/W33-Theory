"""Pass 13190 C: two heights in the vacua of the twisted circle.  for every ordered pair of orthogonal roots A1, A2 (weights 7/9, 2/9): contact energy of all spinless states (cost |b.A|/2, phases root +- ri), lowest pair, forces left, spinless states left light and untouched, and what they do to the three strengths."""
import json
import numpy as np
import toe_pass13187_parent as P
import toe_pass13188_turns as T8
import toe_pass13182_unify as U
E8 = P.E8; G = np.round(E8 @ E8.T).astype(int)
def sm(left):                                                            # left roots -> (dimension list of simple parts)
    idx = list(np.where(left)[0]); out = []
    while idx:
        c = {idx[0]}; new = {idx[0]}
        while new: j = {k for k in idx if k not in c and any(G[k, i] for i in new)}; c |= j; new = j
        out.append(len(c)); idx = [k for k in idx if k not in c]
    return sorted(out, reverse=True)
if __name__ == "__main__":
    V = json.load(open("../data/toe_pass13190_twist.json"))["vacua"]; o = []; pr = np.array([(i, j) for i in range(240) for j in range(240) if G[i, j] == 0])
    for z in V:
        p = E8 @ np.array(z["t"]) / 2 / np.pi; cost = np.zeros((len(pr), 1))
        for m in (.0045,):
            cs = sorted({round(m * (7 * a + 2 * b) / 18, 9) for a in (0, 1, 2) for b in (0, 1, 2)} - {0.}); D = np.zeros((240, len(cs)))
            for i, c in enumerate(cs): s = T8.spl(c); D[:, i] = sum(s((p + e * r) % 1) for r in z["r"] for e in (1, -1)) / 2
            a, b = abs(G[pr[:, 0]]), abs(G[pr[:, 1]]); E = np.zeros(len(pr))
            for i, c in enumerate(cs): E += (D[None, :, i] * (abs(m * (7 * a + 2 * b) / 18 - c) < 1e-8)).sum(1)
            best = np.where(E < E.min() + 1e-10)[0]; un = abs(p - np.round(p)) < 2e-3; res = {}
            for k in best:
                f = (a[k] == 0) & (b[k] == 0); left = un & f; L = [int(((abs((p + e * r) - np.round(p + e * r)) < 2e-3) & f).sum()) for r in z["r"] for e in (1,)]; key = (str(sm(left)), tuple(L)); res[key] = res.get(key, 0) + 1
            o.append(dict(r=z["r"], s=z["s"], forces=z["forces"], tie=len(best), result=[dict(parts=k[0], light_spinless_untouched=k[1], pairs=v) for k, v in res.items()], wanted=any(k[0] == "[6, 2]" for k in res)))
            any12 = sum(sm(un & (a[k] == 0) & (b[k] == 0)) == [6, 2] for k in range(0, len(pr), 97)); o[-1]["share_of_all_pairs_with_ours"] = any12 / len(range(0, len(pr), 97))
    for z in o: print(np.round(z["r"], 3), z["s"], z["forces"], "ties", z["tie"], [(r["parts"], r["light_spinless_untouched"]) for r in z["result"]][:3], z["wanted"], round(z["share_of_all_pairs_with_ours"], 3))
    json.dump(o, open("../data/toe_pass13190_heights.json", "w"), indent=1)
