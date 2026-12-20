"""Pass 13011, part 1.  The flavour relation is imposed at the high scale L and run down to v' through every partner threshold (Passes 13007-13010 imposed it at v').
 Parity-symmetric universal seesaw, SU(3)xSU(2)LxSU(2)RxU(1)X, X = (B-L)/2.  16 pi^2 d/dln mu:
   X_u = (K_u/2 - 3/2 K_d) X_u + X_u X_u^+X_u + (T - G_u) X_u,  K_f = X_f X_f^+ over ACTIVE partners, T = Tr(3K_u + 3K_d + K_e);  same for d (u<->d), e (no partner type, N ignored)
   M_f = X_f^+X_f M_f + h.c. - 6 (C3 g3^2 + X_F^2 gX^2) M_f
   below a partner: C_f = X M^-1 X^+ with the same q and H legs; gauge part differs from X^2/M only in U(1)X, by -6 X_H^2 gX^2 (check: the same rules give -3 g2^2 and 0 for the Weinberg operator).
   The quartic |H|^2|H'|^2 also enters below thresholds; it is ~0 in Higgs Parity and dropped.
 F legs cancel in X M^-1 X^+; what breaks the old relation is the doublet leg: partners of different families decouple at different scales."""
from toe_pass13007_joint import *
VP = float(os.environ.get('TOE_VP', 9e10)); _l = math.log(VP / 9e10) / (8 * math.pi**2); GV = {k: 1 / math.sqrt(1 / g**2 - b * _l) for k, g, b in (('g3', .627, -7), ('g2', .561, -19/6), ('gY', .407, 41/6))}     # SM couplings at v' (trajectory of Pass 12976)
P16 = 16 * math.pi**2; XF = dict(u=2/3, d=-1/3, e=-1.); C3 = dict(u=4/3, d=4/3, e=0.); XQ = dict(u=1/6, d=1/6, e=-.5); NC = dict(u=3, d=3, e=1)
def gauge(L):   # one-loop couplings squared as functions of ln mu; partners counted above a typical 1e14
    g3, g2, gX = GV["g3"]**2, GV["g2"]**2, 1 / (1 / GV["gY"]**2 - 1 / GV["g2"]**2); t0 = math.log(VP); t1 = math.log(1e14)
    def f(g, b, B): return lambda t: 1 / (1 / g - 2 * (b * (t - t0) + B * max(t - t1, 0)) / P16)
    return f(g3, -7 + 2/3, 2.), f(g2, -19/6, 0.), f(gX, 3 + 16/9, 5.)
AE = [.5, -1.5]   # lepton doublet leg: own partner, neutrino partner (E singlet).  Changed in Pass 13012 for a heavy lepton doublet
LEG = {}   # Pass 13013: {type: {partner type: coefficient}} for complete SO(10) multiplets; empty = singlet partners only
class Run:
    def __init__(s, x, M, L, hmax=1.5, nu=None):
        """x = dict of couplings at L, M = dict of Hermitian partner matrices at L (GeV); nu = (x_n, masses of the neutrino partners, real matrix of their family directions) adds their effect on the lepton doublet.  Returns light Yukawa matrices at v' (top-type with the full seesaw formula)."""
        s.g = gauge(L); t = math.log(L); t0 = math.log(VP); X = {}; m = {}; C = {}; s.th = {}; s.x3 = {}; f_ = list(M)
        for f in f_: X[f] = x[f] * np.eye(3, dtype=complex); m[f] = M[f].astype(complex); C[f] = np.zeros((3, 3), complex); s.th[f] = []
        def out(t):   # remove partners at or above mu
            for f in f_:
                while len(m[f]):
                    w, U = np.linalg.eigh(m[f]); i = int(np.argmax(abs(w)))
                    if math.log(abs(w[i])) < t - 1e-9: break
                    v = X[f] @ U[:, i]; s.x3[f] = float(np.linalg.norm(v)); C[f] = C[f] + np.outer(v, v.conj()) / w[i]; s.th[f].append(abs(w[i])); k = [j for j in range(len(w)) if j != i]; X[f] = X[f] @ U[:, k]; m[f] = np.diag(w[k]).astype(complex)
        def rhs(t, X, m, C):
            a3, a2, aX = (g(t) for g in s.g); K = {f: X[f] @ X[f].conj().T for f in f_}; Kn = nu[0]**2 * (nu[2] * (np.log(nu[1]) < t + 1e-9)) @ nu[2].T if nu else 0.; T = sum(NC[f] * np.trace(K[f]).real for f in f_) + (np.trace(Kn) if nu else 0.); dX, dm, dC = {}, {}, {}
            for f in f_:
                o = {"u": "d", "d": "u"}.get(f); a = sum(c * K[k] for k, c in LEG[f].items() if k in K) if LEG else K[f] / 2 - 1.5 * K[o] if o in K else AE[0] * K[f] + AE[1] * Kn if f == 'e' else K[f] / 2; q = X[f].conj().T @ X[f]; Gx = 6 * C3[f] * a3 + 9/4 * a2 + 3 * (XQ[f]**2 + XF[f]**2) * aX
                dX[f] = (a @ X[f] + X[f] @ q + (T - Gx) * X[f]) / P16; dm[f] = (q @ m[f] + m[f] @ q - 6 * (C3[f] * a3 + XF[f]**2 * aX) * m[f]) / P16
                dC[f] = (a @ C[f] + C[f] @ a + (2 * T - 6 * C3[f] * a3 - 9/2 * a2 - 6 * (XQ[f]**2 + .25) * aX) * C[f]) / P16
            return dX, dm, dC
        add = lambda A, B, h: {f: A[f] + h * B[f] for f in f_}
        out(t)
        while t > t0 + 1e-12:
            hi = max([math.log(abs(np.linalg.eigvalsh(m[f])).max()) for f in f_ if len(m[f])] + [t0] + ([z for z in np.log(nu[1]) if z < t - 1e-9] if nu else [])); h = -min(hmax, t - t0, max(t - hi, 0) if hi > t0 else 9e9)
            if abs(h) > 1e-9:
                k1 = rhs(t, X, m, C); k2 = rhs(t + h/2, *(add(p, k, h/2) for p, k in zip((X, m, C), k1))); k3 = rhs(t + h/2, *(add(p, k, h/2) for p, k in zip((X, m, C), k2))); k4 = rhs(t + h, *(add(p, k, h) for p, k in zip((X, m, C), k3)))
                X, m, C = ({f: p[f] + h / 6 * (a[f] + 2 * b[f] + 2 * c[f] + d[f]) for f in f_} for p, a, b, c, d in zip((X, m, C), k1, k2, k3, k4)); t += h
            out(t)
        s.X = X; s.left = m
        for f in f_:
            if len(m[f]): s.x3[f] = math.sqrt(np.linalg.eigvalsh(X[f] @ X[f].conj().T).max()); C[f] = C[f] + X[f] @ np.linalg.inv(m[f]) @ X[f].conj().T
        s.C = {f: VP * C[f] for f in f_}
def light(H): w, U = np.linalg.eigh(H); o = np.argsort(abs(w)); return abs(w[o]), U[:, o]
_g = None
def set_gauge():
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        src = open(os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py"), encoding="utf-8").read().split("show = lambda")[0]; G = {"__name__": "x", "__file__": os.path.join(ROOT, "analysis", "toe_pass12976_threshold.py")}; exec(src, G)
    v = G["traj"](172.6, .118)(math.log(VP / (172.6 - G["OFF3"]))); return dict(gY=float(v[0]), g2=float(v[1]), g3=float(v[2]), yt=float(v[3]))
if __name__ == "__main__": print(set_gauge())
