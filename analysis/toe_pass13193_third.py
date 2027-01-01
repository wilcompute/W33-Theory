"""Pass 13193 D+E+F: consequences of 'every cubic is diagonal in three orbits'.
 (1) two heights in two different orbits cost no cubic (flat), and give mass to the extra pieces of their own orbits only: count what stays massless.  random couplings and random kinetic tables, all clock charges different.
 (2) the one light Higgs pair sits in the third orbit: mass tables of rank one, top and bottom partner aligned.
 (3) its coloured twin stays light with it.  strengths: with and without supersymmetry, one loop, scan partner scale, twin mass, heights.
 (4) J' of 13192: does it give an axion?  QCD anomaly of the families, charge of the cubic mass term, charge of the allowed partner mass."""
import itertools, json
import numpy as np
import toe_pass13182_unify as U
g = np.random.default_rng(0); cx = lambda *s: g.normal(size=s) + 1j * g.normal(size=s)
def half(): x = cx(3, 3); w, v = np.linalg.eigh(x @ x.conj().T + .3 * np.eye(3)); return v @ np.diag(w ** -.5) @ v.conj().T        # K^(-1/2)
def light(n1, s2, n3=0., s3=0.):                                          # rows D (3), columns (D^c, d^c) ; rows Hu, columns (Hd, L).  heights: n in orbit 1, s in orbit 2
    out = []
    for _ in range(2):
        r = cx(3); S, N = np.diag(r * np.array([0, s2, s3])), np.diag(r * np.array([n1, 0, n3])); M = np.c_[half().T @ S @ half(), half().T @ N @ half()]; out.append(int(3 - np.linalg.matrix_rank(M, 1e-9)))
    return out                                                            # massless coloured pairs, massless Higgs pairs
def tables():
    r = cx(3); KQ, KU, KD, KL, KE = (half() for _ in range(5)); e = np.diag([0, 0, 1.]); Yu, Yd = KQ.T @ e @ KU, KQ.T @ e @ KD; a, b = np.linalg.svd(Yu), np.linalg.svd(Yd); return float(a[1][1] / a[1][0]), float(b[1][1] / b[1][0]), float(abs(np.vdot(a[0][:, 0], b[0][:, 0])))
SM = np.array([41 / 10, -19 / 6, -7.]); MS = np.array([33 / 5, 1., -3.]); TR = np.array([2 / 5, 0, 1.]); HP = np.array([3 / 5, 1., 0]); WR = np.array([6 / 5, 0, 0])
def miss(M, ms, mT, h, susy=True):
    L = lambda a, b: np.log(b / a) / 2 / np.pi
    if susy: v = U.A - SM * L(U.MZ, ms) - MS * L(ms, M) - TR * L(mT, M) + 2 * WR * L(.42 * h, M)          # pairs of the two heavy orbits come complete, same shift
    else: v = U.A - SM * L(U.MZ, M) - 2 / 3 * TR * L(mT, M) - 2 / 3 * (HP) * L(mT, M) + 7 / 2 * WR * L(.42 * h, M)
    return v
def scan():
    O = {}
    for s in (True, False):
        R = []
        for M in np.logspace(15.5, 18, 26):
            for ms in (np.logspace(3, 15, 25) if s else [0]):
                for mT in np.logspace(3, np.log10(M), 15):
                    for q in (.05, .1, .2, .5, 1., 2.): v = miss(M, ms, mT, q * M, s); R.append((float(np.ptp(v)), float(M), float(ms), float(mT), q, v.tolist()))
        O[str(s)] = R
    return O
if __name__ == "__main__":
    o = dict(two_heights=light(1., 1.), same_orbit_three=light(1., 1., 1., 0.), one_height=light(1., 0.), none=light(0., 0.)); print("massless (coloured pairs, Higgs pairs):", o); t = [tables() for _ in range(200)]; o["rank_one"] = float(max(max(x[0], x[1]) for x in t)); o["alignment"] = float(min(x[2] for x in t)); print("second over first", o["rank_one"], "overlap of top and bottom partner", o["alignment"])
    S = scan()
    for k, R in S.items():
        for nm, c in (("twin as light as partners", lambda r: r[3] <= max(r[2], 1e3) * 3), ("twin above 3e11", lambda r: r[3] > 3e11)):
            for hm, hc in (("any", lambda r: True), ("height < M/4", lambda r: r[4] < .25)): q = [r for r in R if c(r) and hc(r)]; b = min(q); ok = [r for r in q if r[0] < .5]; print("susy" if k == "True" else "plain", nm, hm, "best %.2f M %.1e ms %.1e twin %.1e h/M %.2f" % b[:5], np.round(b[5], 1), "ok", len(ok), ok and ("M %.0e-%.0e ms %.0e-%.0e twin %.0e-%.0e" % (min(r[1] for r in ok), max(r[1] for r in ok), min(r[2] for r in ok), max(r[2] for r in ok), min(r[3] for r in ok), max(r[3] for r in ok)))); o.setdefault("strengths", []).append(dict(susy=k, twin=nm, heights=hm, best=b, working=len(ok), ranges=[[min(r[i] for r in ok), max(r[i] for r in ok)] for i in (1, 2, 3, 4)] if ok else None))
    lam = (3.7e-3 * .97) * (3.7e-3 * .1); o["twin_bound_GeV"] = float(5e15 * np.sqrt(lam * 1. / .35)); print("twin bound (third family couplings, mixing suppressed) %.1e" % o["twin_bound_GeV"])
    import sys; import toe_pass13187_parent as P; import toe_pass13192_partner as Q; import toe_pass13189_label as B
    H, err, n, tt, k = Q.charge(); f, r = B.index(k); W = P.E8[78:159].reshape(27, 3, 8); q = .5 - W @ H; N = float((q.sum(1) * f[:, 2]).sum()); E = [float((q.sum(1) * f[:, i]).sum()) for i in range(3)]; o["axion"] = dict(QCD_anomaly=N, all_forces=E, cubic_mass_charge=.5 + .5 + 1, partner_mass_charge=0); print(o["axion"]); json.dump(o, open("../data/toe_pass13193_third.json", "w"), indent=1)
