"""Pass 13011, part 6.  Must the vector vanish in the up sector?  M_u = S + i k [A]x, M_d = S + mu + i[A]x, M_e = cS + mu_e + i s[A]x (c = 3), at v', all light = inverse.
 k = (A_u/A_d) r, with r = S_d/S_u.  Directions of A for partners in 16: 1/2+T3R -> 0; T3R -> A_u/A_d = -1; singlet or B-L -> +1; hypercharge -> -2.  With S along hypercharge r = 1/2 (measured 0.42-0.50).
 Quarks: 7 numbers + scales at each k (S2/S1, S3/S1, mu, A).  10 starts x signs.  Then the leptons on top."""
from toe_pass13007_joint import *
def H2(y, k, sg): S = np.array([1., sg[0] * math.exp(y[0]), sg[1] * math.exp(y[1])]); A = sh(y[3:6]); return herm(S, k * A), herm(S + sh(y[2]), A), S, A
def rq(y, k, sg, T=T0): INV[:] = [1, 1]; a, b, *_ = H2(y, k, sg); return obsq(a, b, T)[0]
def jk(q):
    k, sd, T = q; rng = np.random.default_rng(sd); B = []
    for sg in itertools.product([1, -1], [1, -1]):
        for i in range(30):
            y = np.r_[-LM[0] + rng.normal(0, .5), -LM[0] - LM[1] + rng.normal(0, 1.), np.cbrt(np.r_[rng.choice([-1, 1]) * 10 ** rng.uniform(-5, -1), rng.choice([-1, 1], 3) * 10 ** rng.uniform([-4, -4, -2.5], [-.5, -.5, 0.5])])]
            try: b = least_squares(rq, y, args=(k, sg, T), x_scale="jac", max_nfev=150)
            except Exception: continue
            B.append((2 * b.cost, sg, b.x.tolist()))
    B.sort(key=lambda b: b[0]); return k, B[:6]
def leps(k, b, s=1., c=3, te=.03):
    c2, sg, y = b; out = []
    def f(z): _, _, S, A = H2(z, k, sg); e = ev(herm(c * S + sh(z[6]), s * A)); d = ev(herm(S + sh(z[2]), A)); return np.r_[rq(z[:6], k, sg), (np.diff(np.log(e)) - LEPT) / te]
    for m in [g * 10**t for g in (1, -1) for t in np.linspace(-4.5, -1.5, 10)]:
        try: o = least_squares(f, np.r_[y, np.cbrt(m)], x_scale="jac", max_nfev=100); out.append((2 * o.cost, sh(o.x[6]) / sh(o.x[2])))
        except Exception: pass
    return min(out)
def jl(a): return a[0], a[1][0], leps(*a[:2], *a[2:])
if __name__ == "__main__":
    KS = sorted({*np.round(np.linspace(-1.2, 1.2, 25), 3), -.02, -.01, .01, .02, -.05, .05, -.43, .43, -.86}); np.set_printoptions(precision=4, suppress=True)
    with Pool(8) as P:
        O = {}
        for k, B in P.imap(jk, [(k, s, T0) for k in KS for s in range(3)]): O[k] = sorted(O.get(k, []) + B)[:8]
        L = {}
        for k, c2, l in P.imap(jl, [(k, b) for k in KS for b in O[k][:3] if b[0] < 30]): L[k] = min(L.get(k, (9e9, 0)), l)
    for k in KS: print(f"k {k:+.3f} quark chi2 {O[k][0][0]:.2f} signs {O[k][0][1]} with lepton ratios {L.get(k, (np.nan,0))}  y {np.array(O[k][0][2])[:2]} mu,A {sh(np.array(O[k][0][2])[2:])}")
    json.dump(dict(quark={str(k): O[k][:3] for k in KS}, lepton={str(k): v for k, v in L.items()}), open(os.path.join(ROOT, "data", "toe_pass13011_up.json"), "w"), indent=1, default=float)
