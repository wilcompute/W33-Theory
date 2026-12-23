"""Pass 13108: why the family cubic is x^3+y^3+z^3.  The monad map F: O(1)^6 -> O(2)^3 on P^4 drops rank at 15 points (Porteous), three free C5 orbits.  At such a point psi.F(p) = 0, so q -> psi.q(p) vanishes on the image of
H^0(O(1)^6 (x) ...) and descends to the family space.  Claim (global residue): cubic(q) = const x sum over orbits of (psi_a.q(p_a))^3 / (f(p_a) j_a), j_a = Jacobian of the system psi F = 0.  Also: three independent loop ladders with the computed couplings, and Euler numbers."""
import itertools as it, json, math, os, sys
import numpy as np
import toe_pass13108_quintic as Q, toe_pass13108_scan as S
HERE = os.path.dirname(os.path.abspath(__file__)); VAR = Q.VAR
def orbits(coef, seed=0):
    """solutions (psi, x) of psi_j coef_ji x_{b_i-c_j} = 0 up to scaling and C5"""
    r = np.random.default_rng(seed); out = []; z5 = np.exp(2j * np.pi / 5); E5 = np.eye(5)[VAR]   # (3,6,5)
    B3 = coef[:, :, None] * E5
    for _ in range(4000):
        y = r.normal(size=8) + 1j * r.normal(size=8); lp, lx = (r.normal(size=n) + 1j * r.normal(size=n) for n in (3, 5))
        for _ in range(40):
            p, x = y[:3], y[3:]; f = np.r_[np.einsum("j,jik,k->i", p, B3, x), lp @ p - 1, lx @ x - 1]; J = np.zeros((8, 8), complex); J[:6, :3] = np.einsum("jik,k->ij", B3, x); J[:6, 3:] = np.einsum("j,jik->ik", p, B3); J[6, :3] = lp; J[7, 3:] = lx
            try: d = np.linalg.solve(J, f)
            except np.linalg.LinAlgError: break
            y = y - d
            if abs(d).max() < 1e-13 * abs(y).max(): break
        if not np.isfinite(y).all() or abs(np.einsum("j,jik,k->i", y[:3], B3, y[3:])).max() > 1e-9 * abs(y).max()**2: continue
        x = y[3:] / np.linalg.norm(y[3:]); p = y[:3] / np.linalg.norm(y[:3])
        if not any(max(abs(np.vdot(u, x * z5**(k * np.arange(5)))) for k in range(5)) > 1 - 1e-8 for _, u in out): out.append((p, x))
        if len(out) == 3: break
    return out
def residue(coef, f=lambda x: (x**5).sum()):
    """coefficients c_a and linear forms l_a(q) = psi_1 q(x)"""
    B3 = coef[:, :, None] * np.eye(5)[VAR]; R = []
    for p, x in orbits(coef):
        a = int(np.argmax(abs(p))); b = int(np.argmax(abs(x))); p, x = p / p[a], x / x[b]; J = np.c_[np.delete(np.einsum("jik,k->ij", B3, x), a, 1), np.delete(np.einsum("j,jik->ik", p, B3), b, 1)]; l = np.array([p[0] * np.prod(x**np.array(r)) for r in Q.REPS]); R.append(((-1)**(a + b) / (np.linalg.det(J) * f(x)), l, abs(f(x)) / np.linalg.norm(x)**5))
    return R
def compare(coef):
    x, _ = S.cubic(coef); R = residue(coef); y = np.array([sum(c * l[i] * l[j] * l[k] for c, l, _ in R) for i, j, k in it.combinations_with_replacement(range(3), 3)]); t = np.vdot(x, y) / (x @ x); return len(R), float(np.linalg.norm(y - t * x) / np.linalg.norm(y)), [float(r[2]) for r in R]
def chi(n): return (n**3 + 5 * n) / 6
if __name__ == "__main__":
    import toe_pass13107_ideas as I
    O = json.load(open(os.path.join(HERE, "..", "data", "toe_pass13108_scan.json"))); P = []
    for o in O: n, e, f = compare(np.array(o["coef"])); P.append(dict(k=o["k"], orbits=n, error=e, f=f, smin=o["smin"], kappa=o["kappa"])); print(o["k"], n, "error %.1e" % e, "|f| at the points", np.round(sorted(f), 4), "smin %.2f" % o["smin"], "kappa/g", np.round(o["kappa"], 2))
    T = (6.27, 6.30); L = []; r = np.random.default_rng(5); g = .55
    for o in O:
        k = np.array(o["kappa"]) * g
        if k.max() > 3: continue
        m = r.uniform(.5, 1.5, (4000, 3, 3)); s = np.stack([I.logs(k[a], m[:, a]) for a in range(3)], 1); s = np.sort(s, 1); d = np.diff(s, axis=1); ok = np.isfinite(d).all(1); L.append(dict(k=o["k"], kappa=k.tolist(), finite=float(ok.mean()), median=np.median(d[ok], 0).tolist() if ok.any() else None, both=float((abs(d / T - 1) < .2).all(1).mean()))); print(L[-1])
    c = np.array([o["cos"] for o in O]); K = np.array([o["kappa"] for o in O]); print("median |cos| %.2f, below 0.1: %d of %d; median kappa/g" % (np.median(c), (c < .1).sum(), c.size), np.median(K, 0).round(2))
    E = {n: 6 * chi(n + 1) - 3 * chi(n + 2) for n in range(-3, 4)}; print("chi(V(n))", E, "chi(O(n))", {n: chi(n) for n in range(5)})
    json.dump(dict(points=P, ladders=L, chiV=E, median_cos=float(np.median(c)), median_kappa=np.median(K, 0).tolist()), open(os.path.join(HERE, "..", "data", "toe_pass13108_points.json"), "w"), indent=1)
