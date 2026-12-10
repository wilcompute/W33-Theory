r"""Pass 12816 -- general Z_N heterotic orbifold spectrum engine (no Wilson lines), validated on Z3 and Z6-II.

Factorisable lattice; twist v = (0, v1, v2, v3) (first entry spacetime).  For each sector k = 0..N-1 we enumerate left movers
P = p + kV (p in E8 x E8) and right-moving fermionic weights r_sh = r + kv (r in the SO(8) spinor class, entries in Z+1/2 with
even sum of (r - 1/2)) with
     P^2 = 2(1 - dc_k),   r_sh^2 = 1 - 2 dc_k,   dc_k = 1/2 sum_i eta_i (1 - eta_i),  eta_i = frac(k v_i),
spacetime chirality r^0 = +1/2 (left-handed Weyl fermions; CPT partners sit in sector N-k with r^0 = -1/2).
Multiplicity (twisted sectors, no oscillators):  D = (1/N) sum_l chi(k,l) Delta^l,
     Delta = exp 2 pi i [ P.V - r_sh.v - k/2 (V^2 - v^2) ],
chi(k,l) = number of points fixed by both theta^k and theta^l (fixed planes count 1).  Untwisted: chi = 1.
Fixed-point numbers per plane for the order of theta^g acting on it are supplied per lattice.
Benchmarks: Z3 standard embedding -> 36 net 27s; Z6-II (G2 x SU3 x SO4) standard embedding -> h11 - h21 = 35 - 11 = 24.
"""
import itertools, json, os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from explore_pass12813_z3orbifold import E8, ROOTS16, components, isint, TOL

def spinors(maxn=12.0):
    out = []
    for v in itertools.product([x + 0.5 for x in range(-3, 3)], repeat=4):
        v = np.array(v)
        if round(sum(v - 0.5)) % 2 == 0 and v @ v <= maxn + TOL: out.append(v)
    return np.array(out)
SP = spinors()

def left_solutions(Vk, target):
    A, B = Vk[:8], Vk[8:]
    nA = np.einsum("ij,ij->i", E8 + A, E8 + A); nB = np.einsum("ij,ij->i", E8 + B, E8 + B)
    ia = np.where(nA <= target + TOL)[0]; ib = np.where(nB <= target + TOL)[0]
    sols = []
    for i in ia:
        for j in ib[np.abs(nB[ib] - (target - nA[i])) < TOL]:
            sols.append(np.hstack([E8[i] + A, E8[j] + B]))
    return np.array(sols).reshape(-1, 16)

def frac(x): return x - math.floor(x + 1e-9)

class Orbifold:
    def __init__(self, v, N, fixed):
        """v: 3 twist entries (multiples of 1/N); fixed(i, g) -> fixed points in plane i of theta^g (only called if nontrivial)."""
        self.v3 = np.array(v, float); self.v = np.hstack([[0.0], self.v3]); self.N = N; self.fixed = fixed
    def dc(self, k):
        return 0.5 * sum(e * (1 - e) for e in (frac(k * x) for x in self.v3))
    def chi(self, k, l):
        if k % self.N == 0: return 1
        g = math.gcd(math.gcd(k % self.N, l % self.N), self.N)
        out = 1
        for i, x in enumerate(self.v3):
            # only planes rotated by theta^k carry fixed points; count those also fixed by theta^l (= fixed by theta^g)
            if abs(frac(k * x)) > 1e-9 and abs(frac(k * x) - 1) > 1e-9: out *= self.fixed(i, g)
        return out
    def sector(self, V, k):
        dc = self.dc(k)
        Ps = left_solutions(k * V, 2 * (1 - dc))
        rs = SP + k * self.v
        rs = rs[(np.abs(np.einsum("ij,ij->i", rs, rs) - (1 - 2 * dc)) < TOL) & (np.abs(SP[:, 0] - 0.5) < TOL)]
        states = []
        for P in Ps:
            for r in rs:
                ph = P @ V - r @ self.v - k / 2 * (V @ V - self.v @ self.v)
                D = sum(self.chi(k, l) * np.exp(2j * np.pi * l * ph) for l in range(self.N)) / self.N
                Dm = int(round(D.real))
                if abs(D - Dm) > 1e-6: raise ValueError(f"non-integer multiplicity {D} in sector {k}")
                if Dm: states.append((P, r, Dm))
        return states
    def gauge(self, V):
        return ROOTS16[isint(ROOTS16 @ V)]

def count_e6(states, e6roots):
    """net number of E6 27 minus 27b among weights: a 27 weight has (w.alpha) in {0,+-1} and |proj|^2 = 4/3."""
    Q = np.linalg.svd(e6roots, full_matrices=False)[2][:6].T
    tot = 0
    for P, r, D in states:
        pr = Q @ (Q.T @ P)
        if abs(pr @ pr - 4 / 3) < 1e-6:
            tot += D
    return tot

def net27(orb, V, e6roots, ref):
    """count weights in the 27 (orientation fixed by ref highest-weight-like vector) minus the 27b."""
    Q = np.linalg.svd(e6roots, full_matrices=False)[2][:6].T
    w27 = []
    # E6 27 weights: projections of norm 4/3 whose inner product with ref has the sign pattern of the 27
    total = 0; per = {}
    for k in range(orb.N):
        n = 0
        for P, r, D in orb.sector(V, k):
            pr = Q @ (Q.T @ P)
            if abs(pr @ pr - 4 / 3) > 1e-6: continue
            # 27 vs 27b: the 27 weights have pr.ref in a fixed residue class mod 1 (triality)
            t = round(3 * (pr @ ref)) % 3
            n += D if t == 1 else -D
        per[k] = n / 27; total += n
    return total / 27, per

if __name__ == "__main__":
    res = {}
    # ---- Z3 benchmark
    z3 = Orbifold([1 / 3, 1 / 3, -2 / 3], 3, lambda i, g: 3)
    V3 = np.zeros(16); V3[:3] = [1 / 3, 1 / 3, -2 / 3]
    g3 = z3.gauge(V3); e6 = [c for c in components(g3) if len(c) == 72][0]
    # reference: a weight of the 27 from the untwisted sector
    ref = None
    Q = np.linalg.svd(e6, full_matrices=False)[2][:6].T
    for P, r, D in z3.sector(V3, 1):
        pr = Q @ (Q.T @ P)
        if abs(pr @ pr - 4 / 3) < 1e-6: ref = pr; break
    ref27 = None
    for P, r, D in z3.sector(V3, 1):
        pr = Q @ (Q.T @ P)
        if abs(pr @ pr - 4 / 3) < 1e-6: ref27 = pr; break
    # triality via fundamental coweight: use a weight w0 of the 27; w.w0 in {4/3, 1/3, -2/3} for w in 27, negatives for 27b
    def tri_net(orb, V):
        tot = 0; per = {}
        for k in range(orb.N):
            n = 0
            for P, r, D in orb.sector(V, k):
                pr = Q @ (Q.T @ P)
                if abs(pr @ pr - 4 / 3) > 1e-6: continue
                x = pr @ ref27
                t = round(3 * x) % 3            # 27: 3x in {4,1,-2} = 1 mod 3 ; 27b: {-4,-1,2} = 2 mod 3
                n += D if t == 1 else -D
            per[k] = n / 27; tot += n
        return tot / 27, per
    n3, per3 = tri_net(z3, V3)
    res["Z3_standard"] = dict(net27=n3, per_sector=per3, gauge_components=sorted(len(c) for c in components(g3)))
    print("Z3 standard:", res["Z3_standard"])
    # ---- Z6-II benchmark on G2 x SU3 x SO4
    def fix6(i, g):
        if i == 0: return {1: 1, 2: 3, 3: 4, 4: 3, 5: 1}[g]
        if i == 1: return 3
        return 4
    z6 = Orbifold([1 / 6, 1 / 3, -1 / 2], 6, fix6)
    V6 = np.zeros(16); V6[:3] = [1 / 6, 1 / 3, -1 / 2]
    g6 = z6.gauge(V6); comps6 = components(g6)
    e6b = [c for c in comps6 if len(c) == 72][0]
    Q = np.linalg.svd(e6b, full_matrices=False)[2][:6].T
    ref27 = None
    for k in range(6):
        for P, r, D in z6.sector(V6, k):
            pr = Q @ (Q.T @ P)
            if abs(pr @ pr - 4 / 3) < 1e-6: ref27 = pr; break
        if ref27 is not None: break
    n6, per6 = tri_net(z6, V6)
    res["Z6II_standard"] = dict(net27=n6, per_sector=per6, gauge_components=sorted(len(c) for c in comps6),
                                fixed_point_numbers={k: z6.chi(k, 0) for k in range(1, 6)}, target=24)
    print("Z6-II standard:", res["Z6II_standard"])
    json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12816_zn_engine.json"), "w"), indent=1, default=float)
