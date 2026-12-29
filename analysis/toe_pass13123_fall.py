"""Pass 13123b: something that moves along the longest chain, and what slows its clock.
 1) A quantum walker on a line that turns by a small angle at each event (Feynman's checkerboard: an event is a corner).  Mass = events per step.  Event rate g(x)=e^{ax}: predicted
    fall -a t^2/2 from rest, the same for every mass (metric g^2(dt^2-dx^2)).  2) the same with single random events.  3) in the event record of a living soup with a spent half.
 4) Blank pages that wander in space and are eaten by a body: their density obeys the diffusion equation, so in three dimensions it dips as 1/r."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


def packet(M, x0, w, mass):
    x = np.arange(M); k = 2 * np.pi * np.fft.fftfreq(M); f = np.fft.fft(np.exp(-(x - x0)**2 / (4 * w * w))); E = np.sqrt(k * k + mass * mass); a = np.fft.ifft(f * np.sqrt((1 + k / E) / 2)); b = np.fft.ifft(f * np.sqrt((1 - k / E) / 2)); n = np.sqrt((abs(a)**2 + abs(b)**2).sum()); return a / n, b / n


def walk(psi, theta, T):
    """theta(t): array over places or None; returns mean position at each step"""
    a, b = psi; x = np.arange(len(a)); out = []
    for t in range(T):
        q = theta(t); c, s = np.cos(q), np.sin(q); a, b = c * a - 1j * s * b, c * b - 1j * s * a; a, b = np.roll(a, 1), np.roll(b, -1); p = abs(a)**2 + abs(b)**2; out.append((p @ x) / p.sum())
    return np.array(out)


def smooth(j):
    mu, a = j; M = 4096; x = np.arange(M) - M // 2; m = walk(packet(M, M // 2, 60, mu), lambda t: mu * np.exp(a * x.clip(-1500, 1500)), 600) - M // 2; return dict(mass=mu, slope=a, fall=float(m[-1]), T=600, predicted=-float(np.log(np.cosh(a * 600)) / a))


def noisy(j):
    """mass = eps p; scattering out of the packet grows as mass^2 T (1-p)/p, so single events must be many per turn of the inner clock"""
    p, a, mu, s = j; r = np.random.default_rng(s); M = 4096; x = np.arange(M) - M // 2; eps = mu / p; g = p * np.exp(a * x.clip(-1200, 1200)); m = walk(packet(M, M // 2, 60, mu), lambda t: eps * (r.random(M) < g), 600) - M // 2; return dict(rate=p, slope=a, mass=mu, noise=mu * mu * 600 * (1 - p) / p, seed=s, fall=float(m[-1]))


def activity(s):
    from toe_pass13122_time import line
    ev, left = line(1200, 1200, 10**6, 5, .05, s); return ev[700:].mean(0)


def soupwalk(A):
    """walker in the average activity of the soups (single events are far too sparse there): mass .05 on the living side"""
    A = np.convolve(np.pad(np.array(A), 40, mode="edge"), np.ones(81) / 81, "valid"); M = len(A); g = .05 * A / A[:500].mean(); return {n: float(walk(packet(M, x0, 40, .05), lambda t: g, 200)[-1] - x0) for n, x0 in (("alive", 300), ("border", 600))}


@njit(cache=True)
def eat(n, T, D, Q, bg):
    b = np.ones((n, n, n)); c = n // 2; z = b.copy()
    for t in range(T):
        for i in range(1, n - 1):
            for j in range(1, n - 1):
                for k in range(1, n - 1): z[i, j, k] = b[i, j, k] + D * (b[i - 1, j, k] + b[i + 1, j, k] + b[i, j - 1, k] + b[i, j + 1, k] + b[i, j, k - 1] + b[i, j, k + 1] - 6 * b[i, j, k]) - bg * (b[i, j, k] - 1)
        z[c, c, c] -= Q; b, z = z, b
    return b[c, c]


def field(bg):
    n, T, D, Q = 121, 2400, .15, .1; b = 1 - eat(n, T, D, Q, bg); c = n // 2; r = np.arange(3, 21); return dict(background=bg, r=r.tolist(), dip=b[c + r].tolist(), one_over_r=(Q / (4 * np.pi * D * r)).tolist())


def go(j): return j[0](j[1])


if __name__ == "__main__":
    J = [(smooth, (mu, a)) for mu in (.02, .05, .1, .2, .4) for a in (2e-4, 4e-4)] + [(noisy, (p, a, mu, s)) for p, mu in ((.5, .1), (.5, .02), (.9, .02)) for a in (0., 4e-4) for s in range(4)] + [(activity, s) for s in range(1, 13)] + [(field, 0.), (field, .003)]
    with Pool(4) as P: R = P.map(go, J, chunksize=1)
    A, B, F = R[:10], R[10:34], R[46:]; C = soupwalk(np.mean(R[34:46], 0)); json.dump(dict(smooth=A, noisy=B, soup=C, field=F), open("data/toe_pass13123_fall.json", "w"), indent=1)
    for r in A: print("mass", r["mass"], "slope", r["slope"], "fall", round(r["fall"], 2), "predicted", round(r["predicted"], 2))
    for p, mu in ((.5, .1), (.5, .02), (.9, .02)):
        for a in (0., 4e-4): q = [r["fall"] for r in B if r["rate"] == p and r["mass"] == mu and r["slope"] == a]; print("random events", p, "mass", mu, "slope", a, "fall", round(np.mean(q), 1), "+-", round(np.std(q) / 3**.5, 1), "noise", round(mu * mu * 600 * (1 - p) / p, 2))
    print("soup, average activity:", C)
    for f in F: d, o = np.array(f["dip"]), np.array(f["one_over_r"]); print("eaten", f["background"], "dip/(Q/4piDr)", np.round(d / o, 3)[::3], "power", round(np.polyfit(np.log(f["r"][:10]), np.log(d[:10]), 1)[0], 3))
