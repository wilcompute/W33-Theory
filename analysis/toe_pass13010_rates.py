"""Pass 13010, part 1.  Baryon asymmetry from the heavy neutrino partners: rate equations, sign, mirror side.
 Couplings h = x (1 + d |e><e|) U, h^+h = x^2 (1 + 2 d P): N_i talks only to its own lepton direction l_i, so there are three separate pairs (N_i, Delta_i).
   dN/dz = -D (N - Neq),  dDelta/dz = eps D (N - Neq) - (W_ID + W_2) Delta;  D = K z K1/K2, W_ID = K z^3 K1 / 4, K = m_i/1.08 meV,
   W_2 = 0.186/z^2 (M_i/1e10 GeV)(m_i/eV)^2  (Delta L = 2 tail, Buchmueller-Di Bari-Pluemacher; was missing in Pass 13009).
 d uses ln(M_E1/max(M_i, M_j)) (Pass 13009 used the lightest N: too large).  Start at T_RH with N = 0 or thermal.
 Mirror side: its N' give the opposite lepton number to l_R = (nu_R, e_R).  Total B-L = 0.  What survives is the part left in nu_R (Majorana, mass m_i (v'/v)^2), protected because the electron Yukawa is out of equilibrium: (B-L)_visible = L(nu_R).
   (a) below v', T ~ 3e8-1e9: chemical equilibrium with W_R exchange, solved exactly: fraction F of the electron-flavour charge R_e of l_R;
   (b) W_L, W_R sphalerons with strong sphalerons between 1e12 GeV and v' would remove the flavour-symmetric part: R_e -> -(Delta_e - Delta_tot/3); both limits given.
 eta = 0.96e-2 (B-L)."""
from toe_pass13009_lepto import *
from scipy.integrate import solve_ivp
from scipy.special import kn
MST = 1.08e-3
def fraction():
    # unknowns: q, H, l_e, l_m, l_t, eR1 ; singlets: u = q+H, d = q-H, e_m = l_m-H, e_t = l_t-H, nuR_a = eR_a + 2H
    n = 6; q, H, le, lm, lt, er = np.eye(n); u, d = q + H, q - H; em, et = lm - H, lt - H; nu = [er + 2 * H, em + 2 * H, et + 2 * H]; R = []
    B = 3 * (6 * q + 3 * u + 3 * d) / 3; L = [2 * l + e + v for l, e, v in zip((le, lm, lt), (er, em, et), nu)]
    Yc = 3 * (6 * q / 6 + 3 * u * 2 / 3 - 3 * d / 3) - (le + lm + lt) - (er + em + et) + 2 * H
    R = [9 * q + le + lm + lt] + [B / 3 - x for x in L[:2]] + [B / 3 - L[2], Yc, er + nu[0]]; x, res, rk, _ = np.linalg.lstsq(np.array(R), np.array([0, 0, 0, 0, 0, 1.]), rcond=None); assert np.allclose(np.array(R) @ x, [0, 0, 0, 0, 0, 1])
    return float(sum(v @ x for v in nu))   # L(nu_R)/R_e
def kappa(m, M, TRH, thermal=False, w2=True):
    K = m / MST; zi = max(M / TRH, .03); c = .186 * (M / 1e10) * m * m if w2 else 0.
    def f(z, y): k1, k2 = kn(1, z), kn(2, z); r = k1 / k2 if z < 300 else 1.; ne = .5 * z * z * k2; D = K * z * r; return [-D * (y[0] - ne), D * (y[0] - ne) - (.25 * K * z**3 * k1 + c / z**2 * (z * z / (1 + z * z))) * y[1]]
    if zi > 25: return 0.
    s = solve_ivp(f, (zi, 120), [.5 * zi * zi * kn(2, zi) if thermal else 0., 0.], method="LSODA", rtol=1e-8, atol=1e-13); return -s.y[1, -1] if False else s.y[1, -1]
def final(U, sg, m, x, TRH, thermal=False, F=None, w2=True):
    M = (x * 174.)**2 / (m * 1e-9); ME = x * x * 9e10 / Y["e"]; P = np.outer(U[0].conj(), U[0]); ph = np.where(np.array(sg) > 0, 1, 1j); Pp = P * np.outer(ph.conj(), ph); D = np.zeros(3); eps = np.zeros(3)
    for i in range(3):
        for j in range(3):
            if i == j or abs(math.log(M[j] / M[i])) < x * x / (8 * math.pi): continue
            d = 1.5 * x * x / (16 * math.pi**2) * max(math.log(ME / max(M[i], M[j])), 0); eps[i] += x * x * ((2 * d * Pp[i, j])**2).imag * gl((M[j] / M[i])**2) / (8 * math.pi)
        D[i] = eps[i] * kappa(m[i], M[i], TRH, thermal, w2)
    De = float(np.abs(U[0])**2 @ D); F = fraction() if F is None else F   # l_R carries the opposite of l_L
    a, b = -F * De, -F * (De - D.sum() / 3); return .96e-2 * a, .96e-2 * b, eps, D
def solutions():
    rng = np.random.default_rng(2); t = np.array([.3039, .0224, .48]); O = []
    for e in range(3):
        Ue = Ue_of(3., tuple(J[e][1]), J[e][2]); seen = []
        for _ in range(150):
            b = least_squares(lambda a: (ang(Ue.conj().T @ rot(a)) - t) / [.0055, .00055, .015], rng.uniform(-math.pi, math.pi, 3), method="lm")
            if b.cost > 1e-8: continue
            U = Ue.conj().T @ rot(b.x); d = round(dl(U)) % 360
            if d not in seen: seen.append(d); O.append((e, d, U))
    return O
def jb(q):
    x, TRH, th = q; R = []
    for e, d, U in SOL:
        if not 180 < d < 220: continue
        for m1 in (.001, .003, .0061, .01, .02, .03, .05):
            m = np.sqrt(m1**2 + np.array([0, 7.49e-5, 2.513e-3]))
            for sg in itertools.product([1, -1], repeat=3):
                if sg[0] < 0: continue
                a, b, *_ = final(U, sg, m, x, TRH, th); R.append((a / 6.1e-10, b / 6.1e-10, e, d, m1, sg))
    return q, R
SOL = None
def init(s): global SOL; SOL = s
if __name__ == "__main__":
    F = fraction(); print("L(nu_R)/R_e =", F); S = solutions(); out = dict(F=F)
    print("kappa for m = 6, 10.6, 50 meV at x=1 (thermal start / zero start at 5e15) with and without Delta L=2:", [[round(kappa(m, 3.03e13 / m, 1e17, True, w), 4), round(kappa(m, 3.03e13 / m, 5e15, False, w), 4)] for m in (.0061, .0106, .0505) for w in (False, True)])
    with Pool(8, init, (S,)) as P: A = P.map(jb, [(x, T, th) for x in (.5, .7, 1., 1.3, 1.6) for T, th in ((1e15, False), (5e15, False), (1e17, True))], chunksize=1)
    for (x, T, th), R in A:
        a = [r[0] for r in R]; b = [r[1] for r in R]; r = max(R, key=lambda r: max(r[0], r[1])); z = [q for q in R if q[4] == .0061]; out[f"{x},{T:.0e}"] = dict(best=r, frac_positive=float(np.mean(np.array(a) > 0)), max_a=max(a), max_b=max(b), median=float(np.median(np.abs(a))), m6=[max(q[0] for q in z), max(q[1] for q in z)]); print(f"x {x} T_start {T:.0e} {'thermal' if th else 'zero N'}: eta/observed max (no sphaleron reshuffle) {max(a):.2g}, (with) {max(b):.2g}; median |eta| {np.median(np.abs(a)):.2g}; m1=6 meV: {max(q[0] for q in z):.2g}/{max(q[1] for q in z):.2g}; best at delta {r[3]} m1 {r[4]} signs {r[5]}")
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13010_rates.json"), "w"), indent=1, default=float)
