"""Pass 13193 C: the curved three family space of the parallel track (quintic / Z5, rank three bundle, E6; their chiral.py and flavor.py).
 (1) all turns of order five in E6: what force group is left, and what together with two heights?
 (2) the full set of 15 modes on the covering space = functions on the 15 special points?  (their proof covers the 3 modes without clock charge.)  find points, evaluate, solve for the one residue functional that kills all multiples of the quintic.
 (3) so every cubic, also between pieces with different clock charge, is diagonal in three orbits."""
import itertools, json
import numpy as np
import toe_pass13186_full as F
import toe_pass13189_label as B
AM = np.array([[7, 7, 1, 5, 9, 8], [7, 5, 8, 6, 4, 9], [3, 5, 3, 2, 5, 9]], float); b = (0, 1, 2, 3, 4, 0); c = (0, 1, 4); IX = np.array([[(c[i] - b[j]) % 5 for j in range(6)] for i in range(3)])
f = lambda z: AM * z[IX]
def turns():
    r = np.random.default_rng(0); s = 2 / (F.ROOT[0] @ F.ROOT[0]); S = {}; 
    for _ in range(12):
        L = (r.integers(-3, 4, (60000, 72)).astype(np.int8)[:, :6].astype(float)) @ SIM * s; p = np.round(5 * (L / 5) @ F.ROOT.T).astype(int) % 5; un = p == 0; both = (un & B.HH).sum(1); tot = un.sum(1)
        for k in set(zip(tot.tolist(), both.tolist())):
            i = np.where((tot == k[0]) & (both == k[1]))[0]
            for j in i[:40]:
                e = B.index(un[j] & B.HH) if k[1] == 8 else None; S[(6 + k[0], 4 + k[1], e is not None)] = S.get((6 + k[0], 4 + k[1], e is not None), 0) + 1
    return S
def simple():
    g = np.random.default_rng(1).normal(size=6); P = [x for x in F.ROOT if x @ g > 0]; return np.array([p for p in P if not any(abs(p - a - q).max() < 1e-9 for i, a in enumerate(P) for q in P[:i])])
SIM = simple()
def points():
    r = np.random.default_rng(2); S = []
    for _ in range(4000):
        v = r.normal(size=8) + 1j * r.normal(size=8); v[:5] *= np.exp(r.normal(size=5) * 1.5); u = r.normal(size=(2, 8)) + 1j * r.normal(size=(2, 8)); u[0, 5:] = 0; u[1, :5] = 0; ok = False
        for _ in range(80):
            z, y = v[:5], v[5:]; R = np.r_[y @ f(z), u[0] @ v - 1, u[1] @ v - 1]; J = np.zeros((8, 8), complex)
            for i in range(3):
                for j in range(6): J[j, IX[i, j]] += y[i] * AM[i, j]; J[j, 5 + i] += AM[i, j] * z[IX[i, j]]
            J[6], J[7] = u; d = np.linalg.solve(J, R); n = np.linalg.norm(d); v = v - d * min(1, 2 / n)
            if n < 1e-12: ok = True; break
            if n > 1e8: break
        if not ok: continue
        z = v[:5] / v[np.argmax(abs(v[:5]))]; y = v[5:] / v[5 + np.argmax(abs(v[5:]))]
        if all(abs(np.vdot(z, q[0])) / np.linalg.norm(z) / np.linalg.norm(q[0]) < 1 - 1e-9 for q in S): S.append((z, y))
        if len(S) == 15: break
    return S
MO = lambda d, n: [m for m in itertools.product(range(d + 1), repeat=n) if sum(m) == d]
if __name__ == "__main__":
    T = turns(); print("order five turns (forces alone, with heights, is it ours):"); [print("  ", k, v) for k, v in sorted(T.items())]; S = points(); print("points", len(S), "quintic there", min(abs((z ** 5).sum()) for z, y in S))
    q2 = MO(2, 5); ev = np.array([[y[i] * np.prod(z ** np.array(m)) for z, y in S] for i in range(3) for m in q2]); ch = np.array([(sum(k * e for k, e in enumerate(m)) - c[i]) % 5 for i in range(3) for m in q2]); ranks = [int(np.linalg.matrix_rank(ev[ch == k], 1e-8)) for k in range(5)]; print("modes seen on the points", np.linalg.matrix_rank(ev, 1e-8), "by clock charge", ranks)
    y3 = MO(3, 3); R = np.array([[(z ** 5).sum() * z[k] * np.prod(y ** np.array(m)) for z, y in S] for k in range(5) for m in y3]); s = np.linalg.svd(R / abs(R).max(0)); nl = int((s[1] < 1e-9 * s[1][0]).sum()); rp = s[2][-1].conj() / abs(R).max(0); print("residue functionals", nl, "last values", s[1][-3:], "smallest weight", abs(rp).min() / abs(rp).max())
    orb = []; 
    for z, y in S: t = z[3] ** 5 / z[4] ** 5; orb.append(t)
    o = np.array(orb); n = [int((abs(o - x) < 1e-6 * abs(x)).sum()) for x in o]; print("orbit sizes", sorted(n)); json.dump(dict(turns=[[*k, v] for k, v in T.items()], points=len(S), ranks=ranks, residues=nl, orbit_sizes=n, t=[[x.real, x.imag] for x in o]), open("../data/toe_pass13193_curved.json", "w"), indent=1)
