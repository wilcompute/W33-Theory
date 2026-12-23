"""Pass 13098: full-running flavour fit when the up-type partner is only the singlet U = (3,1,1)_{4/3} (what B-L flux supplies), without Q, T_L, T_R, S_0.
Same code as independent.py with the listed replacements.  Exact third family: y_t = x / sqrt(1 + a^2), a = M/(x v'); no doublet mixing, c_Q = 1."""
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "independent.py"), encoding="utf8").read().split("if __name__ ==")[0]
for old, new in (("xS = math.sqrt(3) / 2; xT = 1 / math.sqrt(2)", "xS = 0.; xT = 0."), ('o, k, False, eps[j, k], "u"))', 'o, k, False, 0., "u"))'), ('u_Q=coef(F.i["q"][0, 0], ids("Qc"), "u")', 'u_Q=coef(F.i["q"][0, 0], ids("Uc"), "u")'),
                 ('two = {"u": 2.', 'two = {"u": 1.'), ("(('u', 2., xu, MU)", "(('u', 1., xu, MU)"), ("math.log(2 * xu**2 * VP", "math.log(xu**2 * VP"),
                 ('a = 2 * x3["u"] / yu[2]; yu = yu.copy(); yt = 2 * x3["u"] * a / (1 + a * a); cQ = a / math.sqrt(1 + a * a)', 'a = x3["u"] / yu[2]; yu = yu.copy(); yt = x3["u"] / math.sqrt(1 + a * a); cQ = 1.')):
    assert SRC.count(old) == 1, (SRC.count(old), old); SRC = SRC.replace(old, new)
# Pass 13105: with atol = 1e-30 the solver stopped silently at the second partner threshold; tolerance now follows each block and failure raises
for old, new in (("rtol=1e-7, atol=1e-30)", "rtol=1e-7, atol=np.concatenate([np.full(a.size, 1e-9 * max(np.abs(a).max(initial=0.), 1e-40)) for f in st for a in st[f]]))"), ("new = unpack(s.y[:, -1])", "new = unpack(ok(s).y[:, -1])")):
    assert SRC.count(old) == 1, old; SRC = SRC.replace(old, new)
def ok(s):
    if not s.success: raise RuntimeError(s.message)
    return s
exec(compile(SRC, __file__, "exec"), globals())
if __name__ == "__main__":
    print("loops", loops()); J = [(s, x, sp, "") for x in (.6, .75, .9) for sp in (1, -1) for s in range(8)]
    with Pool(10) as P: R = P.map(fit1, J, chunksize=1)
    bad = [r[1] for r in R if not isinstance(r[1], dict)]; R = sorted((r for r in R if isinstance(r[1], dict)), key=lambda r: r[0]); print("failed", len(bad), bad[:2]); best = []
    for x in (.6, .75, .9):
        for sp in (1, -1):
            r = [q for q in R if q[1]["xu"] == x and q[1]["sp"] == sp]
            if r: c, o = r[0]; best.append([c, o]); print(f"xu {x} sign {sp:+d}: chi2 {c:.2f} (next {[round(q[0], 1) for q in r[1:4]]}) gamma {o['gamma']:.2f} k {o['k']:.3f} mu {o['mu']:.5f} a {np.round(o['a'], 4)} U {['%.2e' % m for m in o['th']['u']]} x_t(v') {o['x3']['u']:.3f} res {o['res']}")
    json.dump(best, open("u_only.json", "w"), indent=1, default=float)
