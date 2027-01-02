"""Pass 13204 E: neutrinos.  the partners N of the neutrinos are small changes of the field V itself (H1 of End V).  a change (df, dg) keeps  sum g_j f_j = 0  on the space.
 coupling L H_u N: a doublet  L = sum b_j u_j c  stays closed only if  sum df_j u_j = 0  in R_4;  the number is  phi( sum df_j u_j ),  phi = functional of the up type Higgs.
 output: rank of (doublets x changes), for all four doublets and for the three leptons;  rank of changes that keep the Higgs pair massless;  number of independent changes."""
import sys, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_down as D
import toe_pass13204_slow as L
def changes(v):
    """basis of neutral (df_0..6, dg_6) with the identity kept;  dg_0..5 are removed by a change of frame of the six O"""
    MO, wt, W = D.MO, D.wt, D.W; sh = v.sh; var = [(("f", j), m) for j in range(6) for m in MO[2] if wt(m) == (sh - W[j]) % 3] + [(("f", 6), m) for m in MO[1] if wt(m) == 0] + [(("g", 6), m) for m in MO[2] if wt(m) == sh]
    eq = {m: i for i, m in enumerate(m for m in MO[3] if wt(m) == sh)}; R = np.zeros((len(var), len(eq)), np.int64)
    for a, ((k, j), m) in enumerate(var):
        for n, x in (v.g[j] if k == "f" else v.f[6]).items(): R[a, eq[F.add(m, n)]] = x
    return var, np.array(F.null(R.T, len(var)), np.int64), v            # the cubics have charge 0, the identity charge 1: no multiple of them can enter
def run(s, seed=1, p=32003):
    L.setp(p); q, b, v = D.build(s, 2, seed); r, _ = D.report(s, seed, built=(q, b, v)); B = [D.comp(x) for x in v.bars(0)]; Qd = np.array(r["QdL"], np.int64).reshape(-1, 4); Wl = np.array(F.null(Qd, 4), np.int64); x = next(e for e in np.eye(4, dtype=np.int64) if (Qd @ e % p).any())
    ix, A, pv, fr = v.five(0); phi = np.zeros(len(ix), np.int64); phi[fr[0]] = 1
    for row, j in zip(A, pv): phi[j] = -row[fr[0]] % p
    var, N, _ = changes(v); T = np.zeros((4, len(var)), np.int64)
    for i, u in enumerate(B):
        for a, ((k, j), m) in enumerate(var):
            if k == "f":
                for n, c in u[j].items(): T[i, a] = (T[i, a] + c * phi[ix["cc", F.add(m, n)]]) % p
    Y = T @ N.T % p; rk = lambda M: int(F.rank(M.copy())); H = x @ Y % p; keep = np.array(F.null(H[None], len(H)), np.int64); return dict(support=s, seed=seed, prime=p, changes=len(N), all_doublets=rk(Y), leptons=rk(Wl @ Y % p), higgs_mass_term=bool(H.any()), leptons_with_light_higgs=rk((Wl @ Y % p) @ keep.T % p))
if __name__ == "__main__":
    o = []
    for a in sys.argv[1:]: s, sd = map(int, a.split(":")); o.append(run(s, sd)); print(o[-1], flush=True)
    json.dump(o, open("../data/toe_pass13204_nu.json", "w"), indent=1)
