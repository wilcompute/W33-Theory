"""Pass 13011, part 11.  Hypercharge fit in each sign branch of S, with the sign of det M_u det M_d for a linear charge (-4 : 2).  +1 means theta = 0 at tree level, -1 means theta = pi (excluded)."""
import toe_pass13011_hyper as H
from toe_pass13011_vacuum import detsign
import json, os, itertools
from multiprocessing import Pool
def j(q): H.SG = [q[0]]; o = H.job2((.55, 2e17, .5, .03, .1)); return o and dict(sg=q[0], chi2=o["chi2"], det=detsign(o)[0], xd_xu=o["xd_xu"], xe_xd=o["xe_xd"], gamma=float(o["abg"][2]), delta=o["delta"], mu_ratio=o["mus"][1] / o["mus"][0])
if __name__ == "__main__":
    with Pool(4) as P: R = [r for r in P.map(j, [(s,) for s in itertools.product([1, -1], [1, -1])], chunksize=1) if r]
    for r in R: print(r)
    json.dump(R, open(os.path.join(H.ROOT, "data", "toe_pass13011_branch.json"), "w"), indent=1, default=float)
