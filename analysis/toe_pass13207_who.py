"""Pass 13207 C: which doublet does not lift?  compare the three waves that lift to P5 with the three leptons (the kernel of the coupling Q d X) and with H_d.
 also the tree couplings:  three lifted waves multiply to a class in H3(P5, O) = 0, so their coupling must vanish;  checked on udd, QdL, LLe against the same tables with H_d."""
import json, itertools
import numpy as np
import toe_pass13206_complex as C
Z = C.Z
def lifted(s, c):
    """basis of waves with  sum f_j u_j = 0  exactly, as vectors in the coordinates of s.bars(c)"""
    G = s.BC; ix, X = s.bars(c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([Z.nr(m) for _, m in ix]); w2 = np.array([Z.nr(m) for _, m in i2]); A = np.zeros((len(ix), len(i2)), complex)
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
    cl = C.NULL((A / w[:, None] * w2).T, 1e-10); M = cl @ (X * w).conj().T; U, x, V = np.linalg.svd(M, full_matrices=False); return V[x > 1e-6], ix, X         # projection on the normalised classes
def run(u, g):
    s = C.member(u, g); T = C.tables(s); P, ix, X = lifted(s, 0); V = T["V"]; hd, lep = V[0], V[1:]; b1 = s.bars(1); t = {c: s.tens(c) for c in range(3)}; i5, lam, _ = C.top(s, 0); Qd = Z.table(s, t[2], b1, (ix, X), i5, lam); eL = Z.table(s, t[0], (ix, X), (ix, X), i5, lam); ud = Z.table(s, t[1], b1, b1, i5, lam); big = np.abs(Qd @ hd).max(); ll = np.einsum("eab,ma,nb->emn", eL, lep, lep); n = np.linalg.norm
    return dict(leptons_in_lifted=float(np.linalg.svd(lep.conj() @ P.T, compute_uv=False).min()) if len(P) else 0., higgs_in_lifted=float(n(P.conj() @ hd)), lifted=len(P), udd=float(np.abs(ud).max() / big), QdL=float(np.abs(Qd @ lep.T).max() / big), LLe=float(np.abs(ll).max() / big), QdHd=1.)
if __name__ == "__main__":
    o = []
    for name, u in (("plain", np.zeros(7)), ("two knobs", np.array([-2, -3.5, 0, -2, -2, 0, -2.]))):
        for sd in (1, 2, 3): x = run(u, np.random.default_rng(sd).normal(size=800)); o.append(dict(member=name, seed=sd, **x)); print(name, sd, {k: "%.3g" % v for k, v in x.items()}, flush=True)
    json.dump(o, open("../data/toe_pass13207_who.json", "w"), indent=1)
