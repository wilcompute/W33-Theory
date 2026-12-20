"""Pass 13013, part 1.  Explicit SO(10): psi(16), X(10), Xt(45), phi(16) with only H_L, H_R light (Carrasco-Martinez, Hall, Harigaya, Langhoff 2506.20708).
 (a) Light down and lepton matrices from n tens per family with arbitrary SO(10)-singlet masses, and with 45 (B-L) and 54 vacua.  Test of the claim of Pass 13012 that a pair of 10s carries a singlet family vector.
 (b) One-loop anomalous dimensions with COMPLETE multiplets: doublet legs and vertices (general formula 1/2 Y2 + 2 Y^b Y^a+ Y^b)."""
import itertools, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = [np.eye(2, dtype=complex), np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
kr = lambda *a: __import__("functools").reduce(np.kron, a)
G = []
for k in range(5):
    for p in (1, 2): G.append(kr(*([s[3]] * k + [s[p]] + [s[0]] * (4 - k))))
CH = (-1j)**5 * __import__("functools").reduce(np.matmul, G); CH = CH * np.sign(CH[0, 0].real); C = G[0] @ G[2] @ G[4] @ G[6] @ G[8]   # C Gamma C^-1 = +- Gamma^T
w = np.array(list(itertools.product([1, -1], repeat=5))) / 2.; ch = np.round(np.diag(CH).real).astype(int); I16 = np.where(ch == ch[0])[0]; W = w[I16]
# first three weights: colour (B-L)/2 = -(sum)/3 ; last two: T3L = (w4+w5)/2, T3R = (w4-w5)/2
X_ = W[:, :3].sum(1) / 3; T3L = (W[:, 3] + W[:, 4]) / 2; T3R = (W[:, 3] - W[:, 4]) / 2
lab = [("l" if abs(abs(x) - .5) < 1e-9 else "q") + ("L" if abs(l) > 0 else "R") for x, l in zip(X_, T3L)]
def y10(f):   # psi_a phi_f X_A
    return np.array([[(C @ G[A])[I16[a], I16[f]] for A in range(10)] for a in range(16)])
AB = list(itertools.combinations(range(10), 2)); SAB = [(1j / 2) * (G[a] @ G[b] - G[b] @ G[a]) / 2 for a, b in AB]
def y45(f): return np.array([[S[I16[f], I16[a]] for S in SAB] for a in range(16)])   # phi_f^* Sigma_AB psi_a Xt_AB
H = [i for i, l in enumerate(lab) if l[0] == "l"]   # colour-singlet components of phi: H_L, H_R
def norm10(): return math.sqrt(sum(abs(y10(H[0])[a])**2 for a in range(16))[0:].sum() / 1)
def light(tens, mass, kind):
    """mass: function family/copy -> matrix on (copy n, family 3, vector 10); couplings tens[n] (3x3) ; returns light matrix element <psi_i psi_j> for phi phi = H_L H_R, for quark (d) or lepton"""
    n = len(tens); HL = [h for h in H if lab[h] == "lL"]; HR = [h for h in H if lab[h] == "lR"]; Mi = np.linalg.inv(mass); best = None
    L = [a for a in range(16) if lab[a] == kind + "L"]; R = [a for a in range(16) if lab[a] == kind + "R"]
    for a, b, h, k in itertools.product(L, R, HL, HR):
        va, vb = y10(h)[a], y10(k)[b]; va2, vb2 = y10(k)[a], y10(h)[b]
        def el(u, v): return np.array([[np.kron(np.concatenate([np.kron(t[i], np.ones(1)) for t in tens]), u) @ Mi @ np.kron(np.concatenate([np.kron(t[j], np.ones(1)) for t in tens]), v) for j in range(3)] for i in range(3)])
        m = el(va, vb) + el(va2, vb2)
        if np.abs(m).max() > 1e-9: return m
def AX(a): return np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0.]])
def dirs():
    S45 = np.zeros((10, 10), complex)
    for k in range(3): S45[2 * k, 2 * k + 1], S45[2 * k + 1, 2 * k] = -1j, 1j
    return S45, np.diag([1.] * 6 + [-1.5] * 4)
def loops():
    """fields: 16 psi, 10 X, 45 Xt ; returns dict of coefficients"""
    n = 16 + 10 + 45; Nx = math.sqrt(sum(abs(y10(H[0])[a]).max()**0 * 0 for a in range(1)) + 1)
    def Y(x, xt):
        out = []
        for f in H:
            M = np.zeros((n, n), complex); M[:16, 16:26] = x * y10(f) / math.sqrt(2) ; M += M.T; N = np.zeros((n, n), complex); N[:16, 26:] = xt * y45(f) / math.sqrt(2); N += N.T
            # x, xt normalised below; phi_f in M, phi_f^* in N
            out += [(M + N) / math.sqrt(2), (1j * M - 1j * N) / math.sqrt(2)]
        return out
    q = lab.index("qL"); l = lab.index("lL"); qc = lab.index("qR"); R = {}
    base = {}
    for nm, (x, xt) in dict(ten=(1., 0.), ff=(0., 1.), both=(1., 1.)).items():
        Ys = Y(x, xt); Y2 = sum(y.conj().T @ y for y in Ys); leg = {k: (Y2[i, i].real / 2) for k, i in (("q", q), ("l", l))}; V = [2 * sum(b @ a.conj().T @ b for b in Ys) for a in Ys]; base[nm] = (Ys, V, leg)
    Ys, V, leg = base["both"]; _, V10, leg10 = base["ten"]; _, V45, leg45 = base["ff"]
    def vert(row, cols, which):   # ratio vertex / tree on the block psi row -> partner block, averaged over scalars that couple
        num = den = 0
        for a in range(len(Ys)):
            t = Ys[a][row, cols]; v = which[a][row, cols]; num += np.vdot(t, v); den += np.vdot(t, t)
        return (num / den).real
    ten, ff = slice(16, 26), slice(26, 71)
    HLs = [k for k, f in enumerate(H) for _ in (0, 1) if lab[f] == "lL"]
    # physical normalisation: |coupling|^2 of q_L H_L D and q_L H_L U
    yd = sum(abs(y10(h)[q])**2 for h in H if lab[h] == "lL").sum() / 2; yu = sum(abs(y45(h)[q])**2 for h in H if lab[h] == "lL").sum() / 2; yQ = sum(abs(y45(h)[q])**2 for h in H if lab[h] == "lR").sum()
    R = dict(norm_D=yd, norm_U=yu, norm_Q=yQ, leg10=leg10, leg45=leg45, vertex_qD_total=vert(q, ten, V) - 0, vertex_lDelta_total=vert(l, ten, V), vertex_q45_total=vert(q, ff, V), vertex_l45_total=vert(l, ff, V), vertex_qD_10only=vert(q, ten, V10), vertex_lDelta_10only=vert(l, ten, V10), vertex_q45_45only=vert(q, ff, V45), vertex_l45_45only=vert(l, ff, V45)); return R
if __name__ == "__main__":
    from collections import Counter
    print("content of 16:", Counter(lab)); rng = np.random.default_rng(1); r3 = lambda: rng.normal(size=(3, 3)); S45, S54 = dirs(); O = {}; one = np.eye(10)
    sym = lambda m: m + m.T
    for nm in ("one 10, singlet masses", "pair of 10s, singlet masses incl. arrow", "one 10, with 45 and 54", "pair, with 45 and 54"):
        n = 1 if nm.startswith("one") else 2; F = rng.normal(size=(3 * n, 3 * n)); M = np.kron(sym(F), one)
        if n == 2: A = np.zeros((6, 6)); A[:3, 3:] = AX([1, -.7, .4]); M = M + 2 * np.kron(A + A.T, one).astype(complex) * 1j   # imaginary arrow between the two copies
        if "45" in nm: M = M + np.kron(F - F.T, S45) + np.kron(sym(rng.normal(size=(3 * n, 3 * n))), S54)
        assert np.allclose(M, M.T); t = [r3() for _ in range(n)]
        for k, name in (("q", "down"), ("l", "lepton")): m = light(t, M, k); a = np.linalg.norm(m - m.T) / np.linalg.norm(m); O[f"{nm}: {name}"] = float(a); print(f"{nm}: {name} light matrix, antisymmetric part {a:.1e}")
    L = loops(); O["loops"] = L; [print(k, v) for k, v in L.items()]; json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13013_so10.json"), "w"), indent=1, default=float)
