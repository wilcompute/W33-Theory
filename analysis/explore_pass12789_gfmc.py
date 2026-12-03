r"""Pass 12789 (1): sign-free Green's-function Monte Carlo for spin-1 (qutrit) U(1) quantum links OFF the RK point.
H = (U/2) sum_l e_l^2 - J sum_p (U_p + U_p^dag), spin-1 matrix elements (each S+ or S- step contributes sqrt(2)), periodic L^3, Gauss law and
zero winding (walkers start at e = 0 and move only by plaquette flips).  H is stoquastic, so the importance-sampled projector
G(C'<-C) = delta - tau (H - E_T) (psi_T(C') / psi_T(C)) is non-negative; guide psi_T = exp(-K' sum e^2 / 2) (the exact ground state of the
stochastic-matrix-form point).  Each walker step: enumerate all allowed flips, move with probability proportional to the off-diagonal
weights, multiply the walker weight by the local sum; population control by branching every few steps.
Observables (diagonal): transverse structure factor S_T(q) = <|e_y(q)|^2>, q = (2 pi n / L, 0, 0), as mixed estimates; with the guide's own
(variational) value from the classical ensemble, the extrapolated estimator 2 <S>_mixed - <S>_guide removes leading guide bias.
Discriminant: RK-type S_T(q) ~ const (omega ~ q^2) vs quantum Coulomb S_T(q) ~ |q| (linear photon): ratio S_T(q1)/S_T(q2) ~ 1 vs ~ q1/q2.
usage: py -3 analysis/explore_pass12789_gfmc.py"""
import json, os, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
S2 = np.sqrt(2.0)


@njit
def amp_step(m, d):
    # <m+d| S^{sign d} |m> for spin 1 (m in {-1,0,1}), d = +-1: sqrt(2) when allowed, else 0
    if abs(m + d) > 1: return 0.0
    return 1.4142135623730951


@njit
def flips(e, L):
    """list allowed plaquette flips: arrays (x,y,z,mu,nu,s) and their matrix-element amplitude (product of four spin-1 factors = 4)."""
    n = 0
    out = np.zeros((6 * L * L * L, 6), dtype=np.int64); amps = np.zeros(6 * L * L * L)
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for pl in range(3):
                    mu, nu = (0, 1) if pl == 0 else ((0, 2) if pl == 1 else (1, 2))
                    p = (x, y, z); pm = [x, y, z]; pm[mu] = (pm[mu] + 1) % L; pn = [x, y, z]; pn[nu] = (pn[nu] + 1) % L
                    for s in (1, -1):
                        a = amp_step(e[x, y, z, mu], s) * amp_step(e[pm[0], pm[1], pm[2], nu], s) * amp_step(e[pn[0], pn[1], pn[2], mu], -s) * amp_step(e[x, y, z, nu], -s)
                        if a > 0:
                            out[n, 0] = x; out[n, 1] = y; out[n, 2] = z; out[n, 3] = mu; out[n, 4] = nu; out[n, 5] = s; amps[n] = a; n += 1
    return out[:n], amps[:n]


@njit
def e2_of(e):
    return float((e * e).sum())


@njit
def apply(e, f, L):
    x, y, z, mu, nu, s = f[0], f[1], f[2], f[3], f[4], f[5]
    pm = [x, y, z]; pm[mu] = (pm[mu] + 1) % L; pn = [x, y, z]; pn[nu] = (pn[nu] + 1) % L
    e[x, y, z, mu] += s; e[pm[0], pm[1], pm[2], nu] += s; e[pn[0], pn[1], pn[2], mu] -= s; e[x, y, z, nu] -= s


@njit
def sq(e, L, nq):
    S = np.zeros(nq)
    for n in range(1, nq + 1):
        qx = 2 * np.pi * n / L; re = 0.0; im = 0.0; re2 = 0.0; im2 = 0.0
        for i in range(L):
            cy = 0.0; cz = 0.0
            for j in range(L):
                for k in range(L): cy += e[i, j, k, 1]; cz += e[i, j, k, 2]
            re += cy * np.cos(qx * i); im += cy * np.sin(qx * i); re2 += cz * np.cos(qx * i); im2 += cz * np.sin(qx * i)
        S[n - 1] = 0.5 * ((re * re + im * im) + (re2 * re2 + im2 * im2)) / L ** 3
    return S


@njit
def rates(e, L, J, Kg):
    fl, am = flips(e, L); r = np.zeros(len(am))
    for k in range(len(am)):
        x, y, z, mu, nu, s = fl[k, 0], fl[k, 1], fl[k, 2], fl[k, 3], fl[k, 4], fl[k, 5]
        pm = [x, y, z]; pm[mu] = (pm[mu] + 1) % L; pn = [x, y, z]; pn[nu] = (pn[nu] + 1) % L
        d = ((e[x, y, z, mu] + s) ** 2 - e[x, y, z, mu] ** 2 + (e[pm[0], pm[1], pm[2], nu] + s) ** 2 - e[pm[0], pm[1], pm[2], nu] ** 2
             + (e[pn[0], pn[1], pn[2], mu] - s) ** 2 - e[pn[0], pn[1], pn[2], mu] ** 2 + (e[x, y, z, nu] - s) ** 2 - e[x, y, z, nu] ** 2)
        r[k] = J * am[k] * np.exp(-0.5 * Kg * d)
    return fl, r


@njit
def gfmc(L, U, J, Kg, Tgen, nw, ngen, seed, nq):
    """continuous-time importance-sampled GFMC: no time-step error."""
    np.random.seed(seed)
    W = np.zeros((nw, L, L, L, 3), dtype=np.int64); wt = np.ones(nw)
    ET = 0.0; Sacc = np.zeros(nq); e2acc = 0.0; Eacc = 0.0; norm = 0.0
    for g in range(ngen):
        Eg = 0.0; wg = 0.0
        for w in range(nw):
            e = W[w]; t = 0.0
            while True:
                fl, r = rates(e, L, J, Kg); G = r.sum()
                El = 0.5 * U * e2_of(e) - G
                dt = -np.log(np.random.random()) / G if G > 0 else 1e9
                if t + dt >= Tgen:
                    wt[w] *= np.exp(-(Tgen - t) * (El - ET)); break
                wt[w] *= np.exp(-dt * (El - ET)); t += dt
                u = np.random.random() * G; acc = 0.0
                for k in range(len(r)):
                    acc += r[k]
                    if u <= acc:
                        apply(e, fl[k], L); break
            fl, r = rates(e, L, J, Kg); El = 0.5 * U * e2_of(e) - r.sum()
            Eg += wt[w] * El; wg += wt[w]
        Emix = Eg / wg
        ET = Emix                                               # reference energy tracks the mixed estimate
        cw = np.cumsum(wt / wt.sum()); newW = np.zeros_like(W)
        for w in range(nw):
            u = (w + np.random.random()) / nw; k = 0
            while cw[k] < u and k < nw - 1: k += 1
            newW[w] = W[k]
        W = newW; wt = np.ones(nw)
        if g > ngen // 3:
            Eacc += Emix; norm += 1.0
            for w in range(nw):
                Sacc += sq(W[w], L, nq) / nw; e2acc += e2_of(W[w]) / nw
    return Sacc / norm, Eacc / norm, e2acc / norm


out = []
# validation against exact diagonalisation on L = 2 (Pass 12783: spin-1, U = J = 1: E0/plaq = -3.1339, <e^2>/link = 0.4409)
Sv, Ev, e2v = gfmc(2, 1.0, 1.0, 1.0, 0.05, 200, 1500, 3, 1)
val = dict(E0_per_plaq=Ev / 24, e2_per_link=e2v / 24, ED_E0_per_plaq=-3.1339, ED_e2_per_link=0.4409)
print("validation L=2 U=J=1:", val, flush=True)
out.append(dict(validation=val))
for L in (4, 6):
    for (U, J) in ((0.5, 1.0), (1.0, 1.0), (2.0, 1.0)):
        Kg = U                                                   # guide tension ~ U (classical electric cost)
        t0 = time.time()
        S_mix, E0, e2 = gfmc(L, U, J, Kg, 0.05, 100 if L == 4 else 50, 800 if L == 4 else 500, 7 + L, L // 2)
        out.append(dict(L=L, U=U, J=J, K_guide=Kg, S_mixed=S_mix.tolist(), E0_per_plaq=E0 / (3 * L ** 3), e2_per_link=e2 / (3 * L ** 3),
                        ratio_q1_q2=float(S_mix[0] / S_mix[1]), seconds=time.time() - t0))
        print(f"L={L} U/J={U/J}: S_T(q) mixed = " + ", ".join(f"{x:.4f}" for x in S_mix) + f"   S(q1)/S(q2) = {S_mix[0]/S_mix[1]:.3f}   E0/plaq {E0/(3*L**3):+.4f}  <e^2> {e2/(3*L**3):.4f} ({time.time()-t0:.0f}s)", flush=True)
        json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12789_gfmc.json"), "w"), indent=1)
