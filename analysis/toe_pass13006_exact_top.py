"""Pass 13006, part 12.  Exact light states.  With a universal coupling x the light Yukawa of a partner of mass M (units of v') is y = x^2/sqrt(x^2 + M^2), so M^2 = x^4/y^2 - x^2: same eigenvectors, only the top eigenvalue moves, by sqrt(1 - 1/r^2), r = x/y_t.  Refit for several r."""
from toe_pass13006_shared2 import *
L0 = float(G.LM[1])
def job(q):
    r, s = q; G.LM[1] = L0 - .5 * math.log(1 - 1 / r**2); return r, run((s, (), 0, 40))[:2]
if __name__ == "__main__":
    from toe_pass13006_predict import vals; RS = [1.01, 1.1, 1.25, 1.5, 2., 3.]; O = {}
    with Pool(7) as p: A = p.map(job, [(r, s) for r in RS for s in range(14)], chunksize=1)
    for r in RS: b = sorted(sum((list(x[1]) for x in A if x[0] == r), []))[0]; G.LM[1] = L0 - .5 * math.log(1 - 1 / r**2); q = fq(np.array(b[1]), target(0)); O[r] = dict(chi2=b[0], x=b[1], pulls=q.tolist()); print("x/y_t", r, "chi2 %.2f" % b[0], "pulls", np.round(q, 1), flush=True)
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13006_exact_top.json"), "w"), indent=1)
