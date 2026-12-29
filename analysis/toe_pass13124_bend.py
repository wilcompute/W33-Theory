"""Pass 13124a: does the traffic rule (events per volume x speed of light = constant, Pass 13123) arise by itself?
Carriers fly at the local speed c(x) and now and then pick a new random direction (run and tumble).  Their steady density is n ~ 1/c(x) in any dimension.  An event is a meeting of two:
rate n^2 (cross section) c ~ 1/c.  So (events) x c = constant.  Comparison: carriers that refract at the border (Snell) as well as tumble have n ~ 1/c^d.
With events ~ c^-s: ruler A=c^-((s+1)/(d+1)), clock N=c^((d-s)/(d+1)), gamma=(s+1)/(d-s).  s=1, d=3: gamma=1.
Box, periodic; middle slab has c=1/2.  Also longest chains (clock) inside the slow and the fast part for d=2."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool


@njit(cache=True)
def gas(d, n, r, tumble, slow, steps, dt, seed, refract, cap):
    np.random.seed(seed); X = np.random.random((n, d)); V = np.zeros((n, d)); m = int(1 / (2 * r)); m = min(m, 400 if d == 2 else 60)
    dens = np.zeros(2); meet = np.zeros(2); E = np.zeros((cap, d + 1)); ne = 0; head = np.full(m**d, -1); nxt = np.full(n, -1)
    for i in range(n):
        s = 0.
        for k in range(d): V[i, k] = np.random.normal(); s += V[i, k]**2
        for k in range(d): V[i, k] /= s**.5
    for t in range(steps):
        for i in range(n):
            a = abs(X[i, 0] - .5) < .25; c = slow if a else 1.
            for k in range(d): X[i, k] += V[i, k] * c * dt
            b = abs(X[i, 0] % 1. - .5) < .25
            if refract and a != b:                                    # Snell: transverse k/|k| scales with c'/c; total reflection if impossible
                c2 = slow if b else 1.; q = c2 / c; s = 0.
                for k in range(1, d): s += (V[i, k] * q)**2
                if s >= 1: X[i, 0] -= V[i, 0] * c * dt; V[i, 0] = -V[i, 0]
                else:
                    for k in range(1, d): V[i, k] *= q
                    V[i, 0] = np.sign(V[i, 0]) * (1 - s)**.5
            for k in range(d): X[i, k] %= 1.
            if np.random.random() < tumble * c * dt:
                s = 0.
                for k in range(d): V[i, k] = np.random.normal(); s += V[i, k]**2
                for k in range(d): V[i, k] /= s**.5
        if t < steps // 3: continue
        for i in range(n): dens[1 if abs(X[i, 0] - .5) < .25 else 0] += 1
        head[:] = -1
        for i in range(n):
            q = 0
            for k in range(d): q = q * m + min(m - 1, int(X[i, k] * m))
            nxt[i] = head[q]; head[q] = i
        for i in range(n):                                            # pairs whose closest approach during the next step is inside r (same or neighbouring cell)
            a = abs(X[i, 0] - .5) < .25; c = slow if a else 1.
            q0 = int(X[i, 0] * m); q1 = int(X[i, 1] * m); q2 = int(X[i, 2] * m) if d == 3 else 0
            for e0 in range(-1, 2):
                for e1 in range(-1, 2):
                    for e2 in range(-1, 2) if d == 3 else range(1):
                        q = ((q0 + e0) % m) * m + (q1 + e1) % m
                        if d == 3: q = q * m + (q2 + e2) % m
                        j = head[q]
                        while j >= 0:
                            if j < i and (abs(X[j, 0] - .5) < .25) == a:
                                w = 0.; g = 0.; D = 0.
                                for k in range(d):
                                    u = X[i, k] - X[j, k]; u -= np.round(u); v = (V[i, k] - V[j, k]) * c; w += v * v; g += u * v; D += u * u
                                if w > 0:
                                    ts = -g / w
                                    if 0 <= ts < dt and D - g * g / w < r * r:
                                        meet[1 if a else 0] += 1
                                        if ne < cap:
                                            E[ne, 0] = (t - steps // 3) * dt + ts
                                            for k in range(d): E[ne, k + 1] = X[i, k]
                                            ne += 1
                            j = nxt[j]
    return dens, meet, E[:ne]


def one(j):
    d, slow, ref, s = j; n, r, dt = (3000, .0012, .002) if d == 2 else (6000, .008, .004); T = 3000 if d == 2 else 3000
    D, M, E = gas(d, n, r, 6., slow, T, dt, s, ref, 400000); out = dict(d=d, slow=slow, refract=ref, seed=s, density=float(D[1] / D[0]), meetings=float(M[1] / M[0]), count=int(M.sum()))
    if d == 2 and not ref:
        from toe_pass13123_space import chain
        L = {}; T0 = .44
        for name, c, x0 in (("fast", 1., 0.), ("slow", slow, .5)):                   # rest intervals of equal coordinate duration, inside one region
            q = []
            for t0 in np.arange(0, E[:, 0].max() - T0, T0):
                for y0 in (0., .5):
                    F = E.copy(); F[:, 1] = (F[:, 1] - x0 + .5) % 1 - .5; F[:, 2] = (F[:, 2] - y0 + .5) % 1 - .5; F[:, 0] -= t0; R = np.hypot(F[:, 1], F[:, 2]) / c; f = (R <= F[:, 0]) & (R <= T0 - F[:, 0]); Y = F[f]; Y[:, 1:] /= c; q.append(int(chain(Y[np.argsort(Y[:, 0])], False)))
            L[name] = float(np.mean(q))
        out["chains"] = L
    return out


if __name__ == "__main__":
    J = [(d, s, ref, k) for d in (2, 3) for s in (.7, .5) for ref in (False, True) for k in (1, 2, 3)]
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13124_bend.json", "w"), indent=1)
    for d in (2, 3):
        for s in (.7, .5):
            for ref in (False, True):
                q = [r for r in R if r["d"] == d and r["slow"] == s and r["refract"] == ref]; a, b = np.mean([r["density"] for r in q]), np.mean([r["meetings"] for r in q]); S = -np.log(b) / np.log(s); print("d", d, "c", s, "refract" if ref else "tumble ", "density", round(a, 3), "meetings", round(b, 3), "meetings x c", round(b * s, 3), "s", round(S, 2), "gamma", round((S + 1) / (d - S), 2), "chains slow/fast", round(np.mean([r["chains"]["slow"] / r["chains"]["fast"] for r in q]), 3) if "chains" in q[0] else "", "predicted", round(s**((d - 1) / (d + 1)), 3), q[0]["count"])
