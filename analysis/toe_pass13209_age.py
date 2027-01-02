"""Pass 13209 P: copying with SMALL errors.  every copy is  1 + h G  (G random table).  question: does only the total noise time  t = h^2 (number of copies)  matter, whatever h is?  then a family pattern has an age.
 scan the age of the tens and of the fives for h = .2, .35, .5 and look for the best pair."""
import json, sys
import numpy as np
import toe_pass13209_layers as L
def prod(h):
    def f(r, n, N):
        A = np.broadcast_to(np.eye(3) + 0j, (n, 3, 3)).copy()
        for _ in range(N): A = A + h * L.g(r, n) @ A; A /= np.linalg.norm(A, axis=(1, 2))[:, None, None]
        return A
    return f
if __name__ == "__main__":
    h = float(sys.argv[1]); L.prod = prod(h); o = []; n = 6000
    for a in (1, 2, 3, 4, 5, 7, 10):
        for b in (0, .25, .5, 1, 2): w = np.maximum(L.worlds(n, round(a / h ** 2), round(b / h ** 2), int(10 * a + 4 * b)), 1e-15); x = L.score(w); o.append(dict(h=h, t10=a, t5=b, chi2=x["chi2"], p=x["p"], logdens=x["logdens"]))
    o.sort(key=lambda x: -x["logdens"]); w = np.exp(np.array([x["logdens"] for x in o]) - o[0]["logdens"]); m = [float((w * [x[k] for x in o]).sum() / w.sum()) for k in ("t10", "t5")]; print("h", h, "best", [(x["t10"], x["t5"], round(x["chi2"], 1), round(x["p"], 2), round(x["logdens"], 1)) for x in o[:3]], "weighted mean ages", [round(v, 2) for v in m], flush=True); json.dump(dict(h=h, rows=o, mean=m), open("../data/toe_pass13209_age_%d.json" % round(100 * h), "w"), indent=1)
