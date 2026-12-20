"""Pass 13007, part 3.  Leptons with the S and A of the 8-number quark model (M_u = S, M_d = S + mu + i[A]x, both heavy).
 A: charged leptons M_e = S + mu_e + i k_e [A]x (heavy or direct): fixed by the two mass ratios; compare mu_e/mu_d and k_e/k_d with simple group factors.
 B: Dirac neutrinos of the same form (heavy or direct): 2 numbers for splitting ratio, three angles, delta.
 C: a second real vector b seen by leptons only: M_e = S + mu_e + i[b]x (4 numbers, 2 masses), neutrinos Majorana in {1, S, b b^T}: subsets.  Usage: AB | C <procs>"""
from toe_pass13006_shared_lepton import *
from toe_pass13006_lepton import ang, dl
from toe_pass13005_common import ddelta
RAT = 7.49e-5 / 2.513e-3; DST = lambda n: os.path.join(ROOT, "data", f"toe_pass13007_{n}.json")
def quark(): _, sg, S, x = json.load(open(DST("clean_variants")))["('u', (1, 1))"][0]; return np.array(S), np.array(x[1:]), x[0]
def eigs(H, inv): w, U = np.linalg.eigh(H); w = np.where(abs(w) < 1e-25, 1e-25, w); w = 1 / w if inv else w; o = np.argsort(abs(w)); return abs(w[o]), U[:, o]
def score(Ue, w, On):
    V = Ue.conj().T @ On; t = ang(V); r = (w[1]**2 - w[0]**2) / (w[2]**2 - w[0]**2 + 1e-300); d = dl(V) if 1e-9 < t.min() and t.max() < 1 - 1e-9 else 0.; return np.r_[(math.log(abs(r) + 1e-30) - math.log(RAT)) / .025, (t[0] - .3039) / .0055, (t[1] - .0224) / .00055, (t[2] - .48) / .03, math.sqrt(ddelta(d))], t, d, w / w[2]
def optim(f, n, k, rng, lo=-6, hi=1.):
    B = (1e99,)
    for _ in range(k):
        try: b = least_squares(f, np.cbrt(rng.choice([-1, 1], n) * 10 ** rng.uniform(lo, hi, n)), x_scale="jac", max_nfev=100)
        except Exception: continue
        if 2 * b.cost < B[0]: B = (2 * b.cost, sh(b.x).tolist())
    return B
def jobC(q):
    S, ie, iv, terms, s, tg = q; S = np.array(S); rng = np.random.default_rng(s); n = 4 + len(terms); LEP = np.log(np.array(tg[:2])) if tg else LE   # terms: subset of 1, S, P
    def f(y, full=False):
        x = sh(y); we, Ue = eigs(herm(S + x[0], x[1:4]), ie); b = x[1:4] / np.linalg.norm(x[1:4]); c = x[4:]; M = np.zeros((3, 3)); BA = {"1": np.eye(3), "S": np.diag(S), "P": np.outer(b, b), "B": np.diag(S) @ np.outer(b, b) + np.outer(b, b) @ np.diag(S)}
        M = BA[terms[0]] + sum(ci * BA[t] for ci, t in zip(c, terms[1:])); w, O = eigs(M, iv); r, t, d, m = score(Ue, w, O); l = np.log(we); q = np.r_[(np.array([l[1] - l[0], l[2] - l[1]]) - LEP) / .02, r]; return (q, t, d, m) if full else q
    n = 4 + len(terms) - 1; B = optim(f, n, 60, rng, -5, .7)
    if len(B) > 1: _, t, d, m = f(np.cbrt(B[1]), True); B += (np.array(t).tolist(), d, m.tolist())
    return (terms, ie, iv), B
if __name__ == "__main__":
    S, A, mu = quark(); np.set_printoptions(precision=4, suppress=True, linewidth=170); rng = np.random.default_rng(1); print("S", S, "A", A, "mu_d", mu)
    if sys.argv[1] == "AB":
        O = []
        for ie in (1, 0):
            d, a, L = lepton(S, A, ie, rng)
            for m, k in L:
                we, Ue = eigs(herm(d + m, a * k), ie); ke = k / np.linalg.norm(A); row = dict(inv_e=ie, mu_ratio=m / mu, k_ratio=ke); print("e", "heavy" if ie else "direct", f"mu_e/mu_d {m / mu:.4g}  k_e/k_d {ke:.4g}")
                for iv in (1, 0):
                    f = lambda y: score(Ue, *eigs(herm(d + sh(y[0]), a * sh(y[1])), iv))[0]; B = optim(f, 2, 150, rng)
                    _, t, dd, w = score(Ue, *eigs(herm(d + B[1][0], a * B[1][1]), iv)); row[f"dirac_{iv}"] = [B[0], t.tolist(), dd]; print("     Dirac nu", "heavy" if iv else "direct", "chi2 %.1f" % B[0], "sin2", t, "delta %.0f" % dd, "m", w, flush=True)
                O.append(row)
        json.dump(O, open(DST("lepton_dirac"), "w"), indent=1)
    else:
        J = [(S.tolist(), ie, iv, t, s, None) for t in ("1P", "SP", "PS1"[0:2], "1SP", "SB", "PB", "1B") for ie in (1, 0) for iv in (1, 0) for s in range(6)]; O = {}
        with Pool(int(sys.argv[2])) as p:
            for k, B in p.imap_unordered(jobC, J): O.setdefault(str(k), []).append(B)
        for k in O: O[k].sort(key=lambda b: b[0])
        json.dump(O, open(DST("lepton_vector"), "w"), default=float)
        for k in sorted(O, key=lambda k: O[k][0][0]): B = O[k][0]; print(k, "n", len(B[1]), "for 7: chi2 %.1f" % B[0], "x", np.array(B[1]), "sin2", np.array(B[2]), "delta %.0f" % B[3], "m", np.array(B[4]))
