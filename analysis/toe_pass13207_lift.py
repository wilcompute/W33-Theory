"""Pass 13207 B: do strings on lines give masses or proton decay in the two cubics model?
 the sum over all lines of the space is a residue sum on the (compact) space of all lines in P5: it is zero when the whole field, with the matter waves switched on, already lives on P5 (Beasley Witten hep-th/0304115, here for charged matter).
 V lives on P5 because  sum g_j f_j = 0  holds without the cubics.  tens: classes of polynomials of degree 2, no cubic can enter.  fives: a wave u is closed if  sum f_j u_j  is a multiple of the cubics;  it lifts to P5 if it can be chosen with  sum f_j u_j = 0.
 output per sector: number of waves on the space, number that lift, and for the d type sector whether the Higgs H_d lifts."""
import sys, json, itertools
import numpy as np
import toe_pass13206_complex as C
Z = C.Z
def lift(s, c):
    G = s.BC; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([Z.nr(m) for _, m in ix]); w2 = np.array([Z.nr(m) for _, m in i2]); A = np.zeros((len(ix), len(i2)), complex)
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
    I = np.array(s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {})); pr = list(itertools.combinations(range(7), 2)); rows = s.rel(G, c, ix, [((i, j), s.db[i] + s.db[j], s.sb[i] + s.sb[j]) for i, j in pr], {(i, j): [(j, s.f[i]), (i, Z.plus((-1, s.f[j])))] for i, j in pr}) + s.rel([], c, ix, [("a", 1, s.ga)], {"a": [(j, s.g[j]) for j in range(7)]})
    E = Z.rowspace(np.array(rows) * w); sc = lambda M: M * w[:, None] ** -1 * w2; B = Z.rowspace(I * w2); As = sc(A); Ax = As - As @ B.conj().T @ B
    def classes(M): cl = C.NULL(M.T, 1e-10); cl = cl - cl @ E.conj().T @ E; U, x, V = np.linalg.svd(cl, full_matrices=False); n = int((x > 1e-6).sum()); return V[:n], float(x[n - 1]) if n else 0., float(x[n]) if n < len(x) else 0.
    X, a, b = classes(Ax); P, a2, b2 = classes(As); ov = np.linalg.svd(X.conj() @ P.T, compute_uv=False) if len(P) else np.zeros(0); return dict(sector=c, on_space=len(X), lifted=int((ov > 1e-6).sum()), on_P5=len(P), overlaps=np.round(ov, 6).tolist(), gaps=[a, b, a2, b2])
if __name__ == "__main__":
    o = []
    for name, u in (("plain", np.zeros(7)), ("two knobs", np.array([-2, -3.5, 0, -2, -2, 0, -2.]))):
        for sd in (1, 2, 3):
            s = C.member(u, np.random.default_rng(sd).normal(size=800)); r = [lift(s, c) for c in range(3)]; o.append(dict(member=name, seed=sd, sectors=r)); print(name, sd, [(x["sector"], x["on_space"], x["lifted"], x["on_P5"], ["%.0e" % g for g in x["gaps"]]) for x in r], flush=True)
    json.dump(o, open("../data/toe_pass13207_lift.json", "w"), indent=1)
