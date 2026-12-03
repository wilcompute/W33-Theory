r"""Pass 12785 (1): the photon of qutrit quantum links at the generalised-RK point, by the single-mode bound.
For the stochastic-matrix-form quantum-link Hamiltonian with ground state sqrt(pi(C)), pi(C) ~ exp(-K sum e^2), and symmetric plaquette
transition amplitudes W(C -> C') = sqrt(pi(C') / pi(C)) (H = sum of -W off-diagonal plus the diagonal that makes rows sum to zero), the
first frequency moment of the transverse electric probe O = e_y(q) is M1(q) = (1/2) sum_C pi(C) sum_C' W(C->C') |O(C') - O(C)|^2.
With S(q) = <|O|^2>, the single-mode bound omega(q) <= M1(q)/S(q) bounds the lowest transverse excitation.  Measured by classical Monte
Carlo (L = 12, q = 2 pi n / L along x, n = 1..4): the RK photon is soft, omega ~ q^2, so omega/q^2 (a photon stiffness) should be finite in
the Coulomb window K < 1.45 and behave differently in the confined phase.
usage: py -3 analysis/explore_pass12785_sma.py"""
import json, os, time
import numpy as np
from numba import njit
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)


@njit
def run(L, K, nsweep, seed, nq):
    np.random.seed(seed); e = np.zeros((L, L, L, 3), dtype=np.int64)
    M1 = np.zeros(nq); S = np.zeros(nq); cnt = 0
    for sw in range(nsweep):
        for t in range(3 * L * L * L):
            x = np.random.randint(L); y = np.random.randint(L); z = np.random.randint(L); pl = np.random.randint(3)
            mu, nu = (0, 1) if pl == 0 else ((0, 2) if pl == 1 else (1, 2))
            s = 1 if np.random.random() < 0.5 else -1
            xm = [x, y, z]; xm[mu] = (xm[mu] + 1) % L; xn = [x, y, z]; xn[nu] = (xn[nu] + 1) % L
            a = e[x, y, z, mu] + s; b = e[xm[0], xm[1], xm[2], nu] + s; c = e[xn[0], xn[1], xn[2], mu] - s; d = e[x, y, z, nu] - s
            if abs(a) > 1 or abs(b) > 1 or abs(c) > 1 or abs(d) > 1: continue
            old = e[x, y, z, mu] ** 2 + e[xm[0], xm[1], xm[2], nu] ** 2 + e[xn[0], xn[1], xn[2], mu] ** 2 + e[x, y, z, nu] ** 2
            dE = K * (a * a + b * b + c * c + d * d - old)
            if dE <= 0 or np.random.random() < np.exp(-dE):
                e[x, y, z, mu] = a; e[xm[0], xm[1], xm[2], nu] = b; e[xn[0], xn[1], xn[2], mu] = c; e[x, y, z, nu] = d
        if sw >= nsweep // 4 and sw % 4 == 0:
            V = L ** 3
            for n in range(1, nq + 1):
                qx = 2 * np.pi * n / L
                # S(q) for O = e_y(q) = V^-1/2 sum_r e_y(r) exp(-i q x)
                re = 0.0; im = 0.0
                for i in range(L):
                    col = 0.0
                    for j in range(L):
                        for k in range(L): col += e[i, j, k, 1]
                    re += col * np.cos(qx * i); im -= col * np.sin(qx * i)
                S[n - 1] += (re * re + im * im) / V
                # M1: sum over every allowed plaquette move from this configuration of W |Delta O|^2 / 2; only xy plaquettes change e_y with
                # q along x (a yz move changes e_y at fixed x by +s and -s -> cancels).  An xy move at (x,y,z) changes e_y at sites x+1 (+s) and x (-s).
                m1 = 0.0
                for i in range(L):
                    for j in range(L):
                        for k in range(L):
                            ip = (i + 1) % L; jp = (j + 1) % L
                            for s in (-1, 1):
                                a = e[i, j, k, 0] + s; b = e[ip, j, k, 1] + s; c = e[i, jp, k, 0] - s; d = e[i, j, k, 1] - s
                                if abs(a) > 1 or abs(b) > 1 or abs(c) > 1 or abs(d) > 1: continue
                                old = e[i, j, k, 0] ** 2 + e[ip, j, k, 1] ** 2 + e[i, jp, k, 0] ** 2 + e[i, j, k, 1] ** 2
                                W = np.exp(-0.5 * K * (a * a + b * b + c * c + d * d - old))
                                # Delta O = V^-1/2 s (exp(-i q (i+1)) - exp(-i q i)); |Delta O|^2 = (2 - 2 cos q) / V
                                m1 += 0.5 * W * (2 - 2 * np.cos(qx)) / V
                M1[n - 1] += m1
            cnt += 1
    return M1 / cnt, S / cnt


out = []
L = 12
for K in (0.0, 0.5, 1.0, 1.25, 1.4, 1.6, 2.0):
    t0 = time.time(); M1, S = run(L, K, 3000, 77 + int(10 * K), 4)
    qs = 2 * np.pi * np.arange(1, 5) / L; s2 = (2 * np.sin(qs / 2)) ** 2
    w = M1 / np.maximum(S, 1e-300)
    row = dict(K=K, q=qs.tolist(), M1=M1.tolist(), S=S.tolist(), omega_SMA=w.tolist(), omega_over_s2=(w / s2).tolist(), seconds=time.time() - t0)
    out.append(row)
    print(f"K={K}: omega_SMA/(2 sin(q/2))^2 = " + ", ".join(f"{x:.3f}" for x in w / s2) + f"   S(q) = " + ", ".join(f"{x:.3f}" for x in S) + f" ({row['seconds']:.0f}s)", flush=True)
    json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12785_sma.json"), "w"), indent=1)
