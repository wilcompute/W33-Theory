"""Pass 13159b: does light really carry the clock of a grain?  Nothing is put in.
A grain is a quantum walker with two inner states (Dirac's equation on a chain, mass m).  Light goes two ways at once; on way B one stretch of the world is a little different: a clock there runs faster by h/2 (h00), or a length is longer by h/2 (hxx).
The grain lives in that world, so light and grain become entangled, and light alone is read at the end:  c = <grain in world A | grain in world B>.   phase = arg c,  brightness left = |c|.
Einstein's table for a grain of mass m and speed v:  dphase = 1/2 T^ab h_ab dt ,  T^00 = E, T^xx = p v.     (sign: more clock time -> more phase; more length -> less)
(2) a grain made of two walkers that hold each other: is its whole mass, with the binding energy, read by light, and is the turn by length zero at rest (inner pressure cancels, von Laue 1911)?"""
import json

import numpy as np
from scipy.sparse import coo_matrix, diags, eye, kron
from scipy.sparse.linalg import eigsh, expm_multiply

sx, sz = np.array([[0, 1], [1, 0]], complex), np.array([[1, 0], [0, -1]], complex)


def dirac(N, a, m, clock, length):
    """H = 1/2 {speed(x), sz p} + m clock(x) sx,  speed = clock / length ; ring of N places"""
    s = clock / length
    s2 = (s + np.roll(s, -1)) / 2
    i = np.arange(N)
    # fourth-order-free simple hop: p = -i (right - left) / 2a ; a Wilson term would add its own mass, so packets are kept long instead
    hop = coo_matrix((-1j * s2 / (2 * a), (i, (i + 1) % N)), (N, N))
    return kron(hop + hop.conj().T, sz) + kron(diags(m * clock), sx)


def packet(N, a, m, k, x0, w):
    x = np.arange(N) * a
    q = np.sin(k * a) / a
    e, v = np.linalg.eigh(q * sz + m * sx)
    f = np.exp(-((x - x0) ** 2) / (4 * w * w) + 1j * k * x)
    y = np.kron(f, v[:, 1])
    return y / np.linalg.norm(y), e[1], q


def single():
    N, a, rows = 3000, 0.1, []
    x = np.arange(N) * a
    one = np.ones(N)
    bump = np.exp(-((x - 150) ** 2) / (2 * 25.0**2))
    for m in (0.5, 1.0):
        for k in (0.0, 0.5, 1.0):
            y, E, q = packet(N, a, m, k, 150, 8.0)
            v = q * np.cos(k * a) / E
            T = 12.0
            for kind in ("clock", "length"):
                for h in (0.01, 0.04):
                    g = one + h / 2 * bump
                    HA = dirac(N, a, m, one, one).tocsr()
                    HB = dirac(N, a, m, g if kind == "clock" else one, g if kind == "length" else one).tocsr()
                    A, B = y.copy(), y.copy()
                    want, n = 0.0, 24
                    for s in range(n):  # table of the grain, summed along its way
                        p = (abs(A.reshape(N, 2)) ** 2).sum(1)
                        A = expm_multiply(-1j * T / n * HA, A)
                        B = expm_multiply(-1j * T / n * HB, B)
                        p = (p + (abs(A.reshape(N, 2)) ** 2).sum(1)) / 2
                        want += h / 2 * (p @ bump) * T / n * (-E if kind == "clock" else q * v)
                    c = np.vdot(A, B)
                    rows.append(dict(m=m, k=k, speed=float(v), energy=float(E), kind=kind, h=h, phase=float(np.angle(c)), table=float(want), left=float(abs(c))))
                    print({z: (round(w, 6) if isinstance(w, float) else w) for z, w in rows[-1].items()}, flush=True)
    return rows


def bound():
    """two walkers with a short pull, non-relativistic inside each other's reach but with full rest masses; relative place r, total at rest
    H = 2 sqrt(m^2 + p^2) - U(r).  Everything is measured with rulers and clocks of the place: longer length -> p / g ; the pull reaches the same number of rulers -> U(g r)"""
    N, a, m = 1200, 0.05, 1.0
    r = (np.arange(N) - N // 2) * a
    p = 2 * np.pi * np.fft.fftfreq(N, a)
    F = np.fft.fft(np.eye(N), axis=0) / np.sqrt(N)
    out = []
    for depth in (0.3, 0.8, 1.2):
        U = lambda x: depth * np.exp(-((x / 1.5) ** 2))

        def level(g, n=1.0, rigid=False):
            H = (F.conj().T * (2 * np.sqrt(m * m + (p / g) ** 2))) @ F - np.diag(U(r if rigid else g * r))
            w, v = np.linalg.eigh((H + H.conj().T) / 2)
            return n * w[0], v[:, 0]

        M, v = level(1.0)
        h = 1e-3
        clock = (level(1, 1 + h / 2)[0] - level(1, 1 - h / 2)[0]) / h
        length = (level(1 + h / 2)[0] - level(1 - h / 2)[0]) / h
        motion = -float((v.conj() @ (F.conj().T @ ((2 * p**2 / np.sqrt(m * m + p**2)) * (F @ v)))).real)
        dU = (U((1 + h) * r) - U((1 - h) * r)) / (2 * h)
        pull = -float((abs(v) ** 2 * dU).sum())
        out.append(dict(depth=depth, mass=float(M), missing=float(2 * m - M), turn_by_clock=float(clock), turn_by_length=float(length), push_of_motion=motion, pull=pull))
        print(out[-1], flush=True)
    return out


if __name__ == "__main__":
    json.dump(dict(two_walkers=bound(), one_walker=single()), open("../data/toe_pass13159_probe.json", "w"), indent=1)
