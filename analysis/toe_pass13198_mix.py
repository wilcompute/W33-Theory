"""Pass 13198 E: do the heavy up quark and the heavy down quark sit in the same doublet?  exact: rank of the up and down tables side by side as maps into the three Q."""
import ast, glob, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
import toe_pass13198_texture as X
def mix(r, a, h): T = H.tables(r, a, h); u, d, l, n = (T[k][:, :, 0] for k in ("up", "down", "lepton", "neutrino")); return [F.rank(u), F.rank(n), F.rank(d), F.rank(l)], F.rank(np.c_[u, d])
if __name__ == "__main__":
    S = {}
    for i in range(6):
        for x in json.load(open("C:/Users/wiljd/AppData/Local/Temp/min_%d.json" % i)):
            r = X.build(x["sh"], {ast.literal_eval(t) for t in x["drop"]}, 11, {ast.literal_eval(t) for t in x["dq"]}); t, m = mix(r, x["a"], x["h"]); k = str((x["sh"], x["h"], x["a"], t, "joint", m, "proton", x["QQQL"], x["uude"])); S.setdefault(k, [0, x["zeros"], x["drop"]]); S[k][0] += 1
    for sh, c in ((1, 2),):                                                # the rank one kind on its own condition
        for seed in (1, 2):
            L = H.Line(0, sh, seed); r = L.at([t for t in H.roots(L, c + 2 * sh)[0] if t][0])
            for h in (c, 5 - c):
                for a in range(1, 5):
                    if 2 * a % 5 not in (h, 5 - h): q = Q.study(r, a, h); t, m = mix(r, a, h); S[str(("rank one kind", sh, h, a, seed, t, "joint", m, q["QQQL"]["rank"], q["uude"]["rank"]))] = [1, 1, []]
    for k, v in sorted(S.items()): print(k, v[:2])
    json.dump(S, open("../data/toe_pass13198_mix.json", "w"), indent=1)
