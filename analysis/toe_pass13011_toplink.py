"""Pass 13011, part 7.  Correction of the top-mass / baryon-asymmetry link of Pass 13010, which ran x with QCD only.  The couplings also damp themselves: T = Tr(3K_u + 3K_d + K_e + K_n) is large while many partners are active.
 x_u, x_d, x_e, x_n (family-universal) from L down; number of active families counted from the masses y -> M = x^2 v'/y and M_N = x_n^2 v^2/m_nu.  Output: x_n at the masses of N, x_u(v'), M_t.  Asymmetry needs x_n >= 0.95 (best neutrino masses) or 1.29 (m1 = 6 meV), Pass 13010."""
from toe_pass13011_rge import *
MT = json.load(open(os.path.join(ROOT, "data", "toe_pass13010_top.json")))
def mt(xv, lab): k = sorted((float(a.split(",")[1]), v) for a, v in MT.items() if a.split(",")[0] == lab); return float(np.interp(xv / .511, *zip(*k)))
def run(x, L, n=4000, only=None):
    x = np.array(x, float); G = gauge(L); ts = np.linspace(math.log(L), math.log(VP), n); h = ts[1] - ts[0]; tr = []
    th = [[math.log(x[0]**2 * VP / Y[k]) for k in "uc"] + [0.], [math.log(x[1]**2 * VP / Y[k]) for k in "dsb"], [math.log(x[2]**2 * VP / Y[k]) for k in "eml"], [math.log(x[3]**2 * 3.03e13 / m) for m in (.0061, .0106, .0505)]]
    for t in ts:
        a3, a2, aX = (g(t) for g in G); N = np.array([sum(m < t for m in q) for q in th]); on = N > 0; T = 3 * x[0]**2 * N[0] + 3 * x[1]**2 * N[1] + x[2]**2 * N[2] + x[3]**2 * N[3]; o = x[[1, 0, 3, 2]]**2 * on[[1, 0, 3, 2]]
        g = np.array([8 * a3 + 9/4 * a2 + 17/12 * aX, 8 * a3 + 9/4 * a2 + 5/12 * aX, 9/4 * a2 + 15/4 * aX, 9/4 * a2 + 3/4 * aX]); tr.append((t, *x)); x = x + h * on * x * (1.5 * x**2 - 1.5 * o + T - g) / P16
    return np.array(tr)
if __name__ == "__main__":
    O = []
    for L in (3e16, 2e17):
        for nm, rat in (("equal", (1, 1, 1, 1)), ("fitted", (1, 1.09, 1.165, 1.165)), ("leptons only, quarks 0.6", None)):
            for x in (.6, .8, 1., 1.3, 1.6, 2., 3.):
                z = run(np.array(rat) * x if rat else (.6, .6, x, x), L); f = lambda m, i: float(np.interp(math.log(m), z[::-1, 0], z[::-1, i + 1])); xn = f(3e15, 3), f(6e14, 3); xv = float(z[-1, 1])
                O.append(dict(L=L, case=nm, x=x, xn_3e15=xn[0], xn_6e14=xn[1], xu_v=xv, Mt54=mt(xv, "54"), Mt45=mt(xv, "45+"))); print(f"L {L:.0e} {nm:26s} x {x}: x_n(3e15) {xn[0]:.2f} x_n(6e14) {xn[1]:.2f}  x_u(v') {xv:.2f}  M_t {mt(xv, '54'):.2f}/{mt(xv, '45+'):.2f}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13011_toplink.json"), "w"), indent=1)
