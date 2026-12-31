"""Pass 13165 A: the size of the world as clock, read from a clock that sits on the spot.

The other track showed (Life L1666, L1667) that with the size of the world as clock the
generator f(E) = 2 sqrt(M) (sqrt(M+E) - sqrt(M)) entangles two registers at any distance.
Here a third register C, an ordinary local clock, is added.  Everything is driven by f(total
energy).  We compare the entanglement of A and B (i) at given world size T, C absent,
(ii) at given world size, C ignored, (iii) given the reading of C.
"""
import json
import sys
import numpy as np


def f(E, M):
    return 2 * np.sqrt(M) * (np.sqrt(M + E) - np.sqrt(M))


def concurrence(rho):
    Y = np.array([[0, -1j], [1j, 0]])
    YY = np.kron(Y, Y)
    ev = np.linalg.eigvals(rho @ YY @ rho.conj() @ YY)
    ev = np.sort(np.sqrt(np.abs(ev.real)))[::-1]
    return float(max(0, ev[0] - ev[1:].sum()))


E = np.array([0, 1, 1, 2.0])  # energies of the four states of A and B


def bare(M, T):
    psi = 0.5 * np.exp(-1j * f(E, M) * T)
    return concurrence(np.outer(psi, psi.conj()))


def with_clock(M, T, d):
    """C has d equally spaced levels (gap 1), all used equally."""
    c = np.arange(d)
    g = np.ones(d) / np.sqrt(d)
    amp = 0.5 * g[None] * np.exp(-1j * f(E[:, None] + c[None], M) * T)
    # reading: covariant pointer states sum_c exp(-i c tau)|c>/sqrt d, tau = 2 pi k / d
    out = np.fft.ifft(amp, axis=1) * np.sqrt(d)  # out[:,k] conditional (unnormalised)
    p = (abs(out) ** 2).sum(0)
    keep = p > 1e-6 * p.max()
    con = np.array([concurrence(np.outer(v, v.conj()) / q) for v, q in zip(out.T[keep], p[keep])])
    ignored = concurrence(amp @ amp.conj().T)
    k = int(np.argmax(p))
    v = out[:, k] / np.sqrt(p[k])
    tau = 2 * np.pi * k / d
    ideal = 0.5 * np.exp(-1j * E * tau)
    return dict(levels=d, ignored=ignored, mean_given_reading=float((con * p[keep]).sum() / p[keep].sum()),
                most_likely_reading=tau, fidelity_with_free_motion=float(abs(np.vdot(ideal, v)) ** 2))


def resolve():
    """clock with energy spread w about its mean, generator E - E^2/2M (world much heavier).
    Gaussian integral: remaining phase = eta T / (1 + (2 w^2 T/M)^2)."""
    M = 4000.0
    T = 0.5 * M  # full effect phase 0.5
    c = np.arange(-1024, 1025)
    rows = []
    for w in (0.4, 0.6, 1.0, 1.5, 2, 3, 5, 10, 20, 40):
        g = np.exp(-(c**2) / (4 * w * w)); g /= np.linalg.norm(g)
        S = E[:, None] + c[None]
        amp = 0.5 * g[None] * np.exp(-1j * (S - S**2 / (2 * M)) * T)
        out = np.fft.ifft(np.fft.ifftshift(amp, axes=1), axis=1) * np.sqrt(len(c))
        p = (abs(out) ** 2).sum(0)
        con = np.array([concurrence(np.outer(v, v.conj()) / max(q, 1e-300)) if q > 1e-9 * p.max() else 0 for v, q in zip(out.T, p)])
        x = 2 * w * w * T / M
        phase = 0.5 / (1 + x * x)            # A B T / M left over
        damp = (T / M) ** 2 * w * w / (1 + x * x)      # envelope exponent per e^2
        # two-bit state with amplitudes exp((i b - r) e^2), e = 0,1,1,2 plus linear terms -> C = |ad-bc|*2/norm
        z = np.exp((1j * T / (2 * M) / (1 + x * x) - damp) * E**2)
        rows.append(dict(spread=w, x=x, measured=float((con * p).sum() / p.sum()), phase_left=phase,
                         formula_at_centre=float(2 * abs(z[0] * z[3] - z[1] * z[2]) / (abs(z) ** 2).sum())))
    return rows


def horizon():
    """second difference of f is -AB/(2M); with M the mass inside the Hubble radius of a flat
    world, H^2 = 8 pi G rho/3 gives 2 G M = R, so AB/(2M) = G A B / R exactly."""
    G, H = 1.0, 0.37
    rho = 3 * H**2 / (8 * np.pi * G)
    R = 1 / H
    M = 4 * np.pi / 3 * R**3 * rho
    A, B = 1e-4, 2e-4
    eta = f(A + B, M) - f(A, M) - f(B, M)
    return dict(eta=float(eta), newton_at_horizon=float(-G * A * B / R), ratio=float(-eta / (G * A * B / R)))


def main():
    out = dict(horizon=horizon(), bare=[], clock=[], resolve=resolve())
    for M in (8.0, 100.0):
        for T in (1.0, 8.0):
            out["bare"].append(dict(M=M, T=T, concurrence=bare(M, T)))
    # keep M+E in the regime where the clock itself is not heavier than the world: M = 64 d
    for d in (8, 32, 128, 512):
        out["clock"].append(dict(M=8.0, T=8.0, **with_clock(8.0, 8.0, d)))
    json.dump(out, open("../data/toe_pass13165_localclock.json", "w"), indent=1)
    return out


if __name__ == "__main__":
    o = main()
    print(o["horizon"]); [print(r) for k in ("bare", "clock", "resolve") for r in o[k]]
