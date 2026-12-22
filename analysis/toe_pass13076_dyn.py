"""Pass 13076: (1) dilaton + radion of the T2/Z6 de Sitter branch; (3) all bands of the K4-crystal walk
(do several modes share the acoustic speed?); (4) Hawking-Moss decay exponent of the radion window."""
import itertools, json
import numpy as np
from scipy.optimize import minimize

out = {}
# ---------------- (1) two moduli: s = e^{-2 phi_6}, R ----------------
# 4D Einstein frame V = sum_i c_i s^{-p_i} R^{-q_i}; string-frame origin of each term:
TERMS = {  # name: (p, q, allowed signs)
    "Lambda_1loop": (2, 2, (+1, -1)),   # one-loop vacuum energy, no dilaton in string frame
    "Lambda_2loop": (3, 2, (+1, -1)),   # two-loop
    "curvature-branes": (1, 4, (+1, -1)),  # -(2 pi chi) s + tensions: chi = 2 makes it negative unless branes dominate
    "gauge_flux": (1, 6, (+1,)),       # heterotic gauge flux, tree level
    "RR_flux": (2, 6, (+1,)),          # flux without dilaton factor (type I dual / RR)
}


from scipy.linalg import null_space
rng = np.random.default_rng(7)
found = {}
names = list(TERMS)
# exact criterion: at a stationary point t_i = c_i e^{-alpha_i.z} satisfies sum t_i alpha_i = 0, so t lies in the
# null space of the 2 x k exponent matrix; magnitudes of c are free, so a dS minimum exists for SOME coefficients iff
# some t in that null space has the allowed signs, sum t > 0 and sum t_i alpha_i alpha_i^T positive definite.
for subset_size in (3, 4, 5):
    for subset in itertools.combinations(names, subset_size):
        al = np.array([TERMS[n][:2] for n in subset], float)
        N = null_space(al.T)
        if N.shape[1] == 0:
            continue
        for signs in itertools.product(*[TERMS[n][2] for n in subset]):
            sg = np.array(signs)
            ok = 0
            for _ in range(3000 if N.shape[1] > 1 else 2):
                t = N @ (rng.normal(size=N.shape[1]) if N.shape[1] > 1 else np.array([1.0 if _ == 0 else -1.0]))
                if not np.all(np.sign(t) == sg):
                    continue
                Hm = sum(ti * np.outer(a, a) for ti, a in zip(t, al))
                if t.sum() > 0 and np.all(np.linalg.eigvalsh(Hm) > 0):
                    ok += 1
            if ok:
                found[" ".join(f"{n}{'+' if x > 0 else '-'}" for n, x in zip(subset, signs))] = ok
print("(1) term sets admitting a dS minimum in (s, R):")
for k_, v_ in sorted(found.items(), key=lambda kv: -kv[1]):
    print("   ", v_, k_)
print("(1) number of dS-admitting sets:", len(found))
# analytic statement for the perturbative heterotic set {1-loop +, curvature -, gauge flux +}
# at fixed R, V(s) = A/s^2 + B/s -> extremum only if B < 0 and then V = -B^2/(4A) < 0
out["dilaton"] = dict(dS_sets=found)

# ---------------- (3) all bands of the walk ----------------
V0 = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
arc = {}
for p in itertools.permutations(range(4)):
    if sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b]) % 2 == 0:
        i, j, k, l = p
        arc[(l, k)] = (V0[j] - V0[i]) / 2
arcs = sorted(arc)
idx = {a: n for n, a in enumerate(arcs)}
w = np.exp(2j * np.pi / 3)
A = np.zeros((12, 4))
for (s, t) in arcs:
    A[idx[(s, t)], s] = 1 / np.sqrt(3)
P = A @ A.T
C = np.eye(12) + (w - 1) * P


def S(q):
    M = np.zeros((12, 12), complex)
    for (s, t), v in arc.items():
        M[idx[(t, s)], idx[(s, t)]] = np.exp(1j * q @ v)
    return M


def U(q):
    Sq = S(q)
    return Sq @ C.conj().T @ Sq @ C


def phases(q):
    return np.sort(np.angle(np.linalg.eigvals(U(q))))


ph0 = phases(np.zeros(3))
print("(3) two-step eigenphases at k=0:", np.round(ph0, 4))
res3 = {}
for name, u in [("100", (1, 0, 0)), ("111", (1, 1, 1)), ("rand", (0.3, -0.8, 0.52))]:
    u = np.array(u, float) / np.linalg.norm(u)
    h = 1e-4
    e0 = np.angle(np.linalg.eigvals(U(np.zeros(3)))); e1 = np.angle(np.linalg.eigvals(U(h * u)))
    # match by nearest
    sl = []
    for x in e1:
        d = np.angle(np.exp(1j * (x - e0)))
        sl.append(abs(d[np.argmin(abs(d))]) / h / 2)  # per shift
    near0 = [s for x, s in zip(e1, sl) if abs(x) < 0.01]
    res3[name] = dict(slopes_near_phase0=sorted(np.round(near0, 5).tolist()), all_slopes=sorted(np.round(sl, 4).tolist()))
    print("(3)", name, "modes near phase 0, speed/shift:", res3[name]["slopes_near_phase0"], "| all:", res3[name]["all_slopes"])
qq = 1e-3 * np.array([0.3, -0.8, 0.52]) / np.linalg.norm([0.3, -0.8, 0.52])
ev = np.angle(np.linalg.eigvals(U(qq)))
moving = sorted(x for x in ev if 1e-6 < abs(x) < 0.01)
print("(3) signed acoustic phases at |k| = 1e-3:", np.round(moving, 7), "-> one mode at +theta and -theta" if len(moving) == 2 and moving[0] * moving[1] < 0 else "")
res3["acoustic_signed"] = [float(x) for x in moving]
out["walk_bands"] = res3

# ---------------- (4) Hawking-Moss exponent for the radion window ----------------
# V = a x - b x^2 + c x^3 = a^{3/2} c^{-1/2} f(y), x = sqrt(a/c) y, f = y - beta y^2 + y^3, beta^2 = b^2/(ac)
rows = []
for beta2 in (3.05, 3.2, 3.5, 3.8, 3.95, 3.99, 3.999):
    be = np.sqrt(beta2)
    ymin = (be + np.sqrt(be * be - 3)) / 3; ymax = (be - np.sqrt(be * be - 3)) / 3
    f = lambda y: y - be * y * y + y ** 3
    rows.append(dict(beta2=beta2, f_min=f(ymin), f_max=f(ymax), B_HM_coeff=24 * np.pi ** 2 * (1 / f(ymin) - 1 / f(ymax))))
    print("(4) b^2/ac=%.3f  f_min=%.3e f_max=%.3e  B_HM = %.3e x sqrt(c)/a^{3/2} (Planck units)" % (beta2, f(ymin), f(ymax), rows[-1]["B_HM_coeff"]))
# today's Lambda: V_min ~ 1e-120 M_P^4 -> B ~ 24 pi^2 / V_min ~ 2.4e122: stable for all practical purposes against HM
print("(4) at V_min = 1e-120: B_HM ~ %.1e" % (24 * np.pi ** 2 / 1e-120))
out["decay"] = rows
json.dump(out, open("data/toe_pass13076_dyn.json", "w"), indent=1, default=float)

# ---------- controls for the exact criterion (known positives must be found) ----------
def admits(al, sg, n=4000):
    al = np.array(al, float); N = null_space(al.T)
    for _ in range(n):
        t = N @ rng.normal(size=N.shape[1])
        for tt in (t, -t):
            if np.all(np.sign(tt) == sg):
                Hm = sum(ti * np.outer(a, a) for ti, a in zip(tt, al))
                if tt.sum() > 0 and np.all(np.linalg.eigvalsh(np.atleast_2d(Hm)) > 0):
                    return True
    return False
c1 = admits([[2], [4], [6]], np.array([1, -1, 1]))
c2 = admits([[1, 0], [2, 0], [3, 0], [0, 1], [0, 2], [0, 3]], np.array([1, -1, 1, 1, -1, 1]))
c3 = admits([[2], [4], [6]], np.array([1, 1, 1]))
print("(1) controls: radion window found:", c1, "| decoupled 2D windows found:", c2, "| all-positive (must fail):", c3)
assert c1 and c2 and not c3
# direct numeric spot check of the null for the real exponent set: random coefficients, Newton on the gradient
from scipy.optimize import root
alr = np.array([TERMS[n][:2] for n in names], float)
spot = 0
for _ in range(3000):
    sg = np.array([rng.choice(TERMS[n][2]) for n in names]); cmag = 10 ** rng.uniform(-3, 3, len(names))
    cf = sg * cmag
    gfun = lambda z: [(cf * np.exp(-alr @ z) * -alr[:, j]).sum() for j in range(2)]
    r = root(gfun, rng.uniform(-3, 3, 2))
    if r.success and abs(r.x).max() < 40:
        t = cf * np.exp(-alr @ r.x)
        Hm = sum(ti * np.outer(a, a) for ti, a in zip(t, alr))
        if t.sum() > 0 and np.all(np.linalg.eigvalsh(Hm) > 0):
            spot += 1
print("(1) direct spot check, 3000 random coefficient sets over all five terms: dS minima found =", spot)
out["dilaton"]["controls"] = dict(radion=c1, decoupled=c2, all_positive=c3, direct_spot_dS=spot)
json.dump(out, open("data/toe_pass13076_dyn.json", "w"), indent=1, default=float)
