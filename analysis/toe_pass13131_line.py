"""Pass 13131c: why do records not grow with size on a line?  Guess of 13130: waves much longer than the region.  Test against an exact calculation: chain of masses (infinite, tiny mass mu that plays the part of the finite world: it stops the waves that are too long), records of n sites.
mu is not fitted: it is read from the quiet state of the random orders themselves (average of W + ln(du dv)/4pi in the middle)."""
import json, numpy as np
from toe_pass13125_capacity import entropy
from toe_pass13127_confirm import events, height, comm


def infrared(N=800, seeds=6):
    z = []
    for s in range(seeds):
        X = events(2, N, np.random.default_rng([s, 77])); w, V = np.linalg.eigh(comm(X, 2, 2 * N)); p = w > 0; W = ((V[:, p] * w[p]) @ V[:, p].conj().T).real; i = np.nonzero(height(X) < .3)[0]; D = X[i][:, None] - X[i][None]; s2 = abs(D[..., 0]**2 - D[..., 1]**2); m = s2 > .004; z.append(float((W[np.ix_(i, i)] + np.log(np.maximum(s2, 1e-12)) / (4 * np.pi))[m].mean()))
    c = np.mean(z); return float(2 * np.exp(-np.euler_gamma) * np.exp(-2 * np.pi * c)), float(np.std(z) / seeds**.5 * 2 * np.pi)      # K0(mu r)/2pi = -(ln(mu r/2)+gamma)/2pi


def chain(n, mu, M=100000):
    k = (np.arange(M) + .5) * np.pi / M; w = np.sqrt(4 * np.sin(k / 2)**2 + mu * mu); j = np.arange(n); u = np.unique(np.concatenate([[0], j])); c = np.array([[(np.cos(k * d) / (2 * w)).mean(), (np.cos(k * d) * w / 2).mean()] for d in u]); T = abs(j[:, None] - j[None]); return float(entropy(c[T, 0], c[T, 1]))


if __name__ == "__main__":
    mu, err = infrared(); L = 120; LS = (.2, .3, .4, .5); S = [chain(round(l * L), mu / L) for l in LS]; free = [chain(round(l * L), 1e-9 / L) for l in LS]; sl = lambda y: float(np.polyfit(np.log(LS), y, 1)[0])
    R = json.load(open("data/toe_pass13130_size2.json")); m = {N: np.mean([[x["tick"] for x in r["rows"][:4]] for r in R if r["N"] == N], 0).tolist() for N in (400, 1600, 3000)}
    out = dict(mu=mu, log_error=err, l=LS, exact=S, slope_exact=sl(S), slope_without_long_wave_limit=sl(free), worlds=m, slope_worlds={N: sl(y) for N, y in m.items()}, offset_after_shift={N: (np.array(y) - S - np.mean(np.array(y) - S)).tolist() for N, y in m.items()}); json.dump(out, open("data/toe_pass13131_line.json", "w"), indent=1); print(json.dumps(out, indent=1))
