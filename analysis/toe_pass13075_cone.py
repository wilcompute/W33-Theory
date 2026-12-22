"""Pass 13075: K4-crystal (srs) wave speed versus the walk's own light cone, in one set of units.

Steps from CRYSTAL_GRAVITY.md: vertices V = cube corners with coordinate product +1;
for each even permutation (i,j,k,l) the arc l -> k carries (V_j - V_i)/2.
D(k) = A^dag S A on vertices; two-shift walk on the propagating plane: cos(theta) = (3x^2 - 1)/2.
Light cone of any walk on a periodic graph = max cycle mean of u.v over closed walks of the quotient
(attained on simple cycles), so c(u) = max over simple directed cycles of K4 of u.(sum v)/length.
"""
import itertools, json
import numpy as np

V = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)


def even(p):
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b])
    return inv % 2 == 0


arc = {}
for p in itertools.permutations(range(4)):
    if even(p):
        i, j, k, l = p
        arc[(l, k)] = (V[j] - V[i]) / 2
assert len(arc) == 12
for a in range(4):
    assert np.allclose(sum(v for (s, t), v in arc.items() if s == a), 0)
antisym = all(np.allclose(arc[(s, t)], -arc[(t, s)]) for (s, t) in arc)
print("reverse arc = minus vector:", antisym)


def D(q):
    M = np.zeros((4, 4), complex)
    for (s, t), v in arc.items():
        M[t, s] += np.exp(1j * q @ v) / 3
    return M


# hermiticity + acoustic band
q0 = np.array([0.013, 0.007, -0.004])
assert np.allclose(D(q0), D(q0).conj().T)
res = {}
for name, u in [("100", (1, 0, 0)), ("110", (1, 1, 0)), ("111", (1, 1, 1)), ("rand", (0.3, -0.8, 0.52))]:
    u = np.array(u, float); u /= np.linalg.norm(u)
    ks = [1e-3, 2e-3]
    th = []
    for kk in ks:
        x = np.linalg.eigvalsh(D(kk * u)).max()
        th.append(np.arccos(np.clip((3 * x * x - 1) / 2, -1, 1)))
    v_ac = (th[1] - th[0]) / (ks[1] - ks[0]) / 2  # per single shift
    x1 = np.linalg.eigvalsh(D(1e-3 * u)).max()
    coef = (1 - x1) / 1e-6
    # geometric cone in direction u: max cycle mean over simple directed cycles
    best = 0.0
    for L in (2, 3, 4):
        for cyc in itertools.permutations(range(4), L):
            if cyc[0] != min(cyc):
                continue
            disp = sum(arc[(cyc[m], cyc[(m + 1) % L])] for m in range(L))
            best = max(best, u @ disp / L)
    res[name] = dict(acoustic_per_shift=v_ac, x_coef=coef, cone_per_shift=best, ratio=v_ac / best)
    print(name, "x = 1 - %.4f k^2" % coef, " acoustic/shift %.5f" % v_ac, " cone/shift %.5f" % best, " ratio %.4f" % (v_ac / best))

# maximum group velocity over all bands and the Brillouin zone (per single shift)
rng = np.random.default_rng(1)
vmax = 0
for _ in range(4000):
    q = rng.uniform(-np.pi, np.pi, 3)
    d = rng.normal(size=3); d /= np.linalg.norm(d)
    h = 1e-5
    x0 = np.sort(np.linalg.eigvalsh(D(q))); x1 = np.sort(np.linalg.eigvalsh(D(q + h * d)))
    t0 = np.arccos(np.clip((3 * x0 ** 2 - 1) / 2, -1, 1)); t1 = np.arccos(np.clip((3 * x1 ** 2 - 1) / 2, -1, 1))
    vmax = max(vmax, np.max(np.abs(t1 - t0)) / h / 2)
cones = [r["cone_per_shift"] for r in res.values()]
print("max group velocity per shift (all bands, sampled): %.4f" % vmax)
print("edge length:", np.linalg.norm(list(arc.values())[0]))
json.dump(dict(directions=res, max_group_velocity_per_shift=vmax,
               edge_length=float(np.linalg.norm(list(arc.values())[0]))),
          open("data/toe_pass13075_cone.json", "w"), indent=1)

# global minimum of the geometric cone over directions (fine sphere sampling)
cyc_disp = []
for L in (3, 4):
    for cyc in itertools.permutations(range(4), L):
        if cyc[0] == min(cyc):
            cyc_disp.append(sum(arc[(cyc[m], cyc[(m + 1) % L])] for m in range(L)) / L)
cyc_disp = np.array(cyc_disp)
U = rng.normal(size=(200000, 3)); U /= np.linalg.norm(U, axis=1)[:, None]
c = (U @ cyc_disp.T).max(axis=1)
print("cone per shift: min %.5f  max %.5f ; acoustic 0.70711 ; min ratio-to-cone %.4f" % (c.min(), c.max(), 0.70710678 / c.min()))
