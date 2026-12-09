r"""Pass 12803 (2): an explicit SU(3) quantum link -- SU(6) carriers in the 20 = Lambda^3(C^6) (three fermionic rishons in 6 modes, the
Brower-Chandrasekharan-Wiese SU(3) link) and their ferromagnet.
SU(6) contains SU(3)_L x SU(3)_R x U(1) (modes 0-2 = left colour, 3-5 = right colour).  Checks:
 (i)  Casimir of the n-carrier highest-weight multiplet n omega_3:  C2 = 0.75 n^2 + 4.5 n  (normalisation Tr T^a T^b = delta/2 on the 6);
 (ii) the multiplet contains a state with C2_L = C2_R = 0 and Q = 0 (a zero-flux link vacuum)  [n = 2];
 (iii) the SU(6) ferromagnet H = -J sum_<ij> T_i . T_j of 20-carriers: ground multiplet = n omega_3, gap vs J lambda2 (n = 2, 3, small graphs).
Coupling at harmonic level (same derivation as SU(2)/SO(5)):  g^2 = 4 sqrt(N / C2_link),  alpha_3 = g^2/(4 pi).
usage: py -3 analysis/explore_pass12803_su3_link.py"""
import itertools, json, os
import numpy as np
from scipy.sparse import csr_matrix, kron, identity
from scipy.sparse.linalg import eigsh
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
N6 = 6
basis = list(itertools.combinations(range(N6), 3)); idx = {b: i for i, b in enumerate(basis)}; D = len(basis)     # 20
def Eab(a, b):                       # c_a^dag c_b on Lambda^3, with fermionic signs
    M = np.zeros((D, D))
    for j, s in enumerate(basis):
        if b not in s: continue
        lst = list(s); pos_b = lst.index(b); sign = (-1) ** pos_b; lst.pop(pos_b)
        if a in lst: continue
        ins = sum(1 for x in lst if x < a); sign *= (-1) ** ins; lst.insert(ins, a)
        M[idx[tuple(lst)], j] += sign
    return M
E = {(a, b): Eab(a, b) for a in range(N6) for b in range(N6)}
# Hermitian generators of SU(6) in Tr=1/2 normalisation: T = sum_ab (t)_{ab} E_ab for t the Gell-Mann-type basis of su(6)
def su_basis(N):
    out = []
    for a in range(N):
        for b in range(a + 1, N):
            m = np.zeros((N, N), complex); m[a, b] = m[b, a] = 0.5; out.append(m)
            m = np.zeros((N, N), complex); m[a, b] = -0.5j; m[b, a] = 0.5j; out.append(m)
    for k in range(1, N):
        m = np.zeros((N, N), complex)
        for a in range(k): m[a, a] = 1
        m[k, k] = -k; m *= 1 / np.sqrt(2 * k * (k + 1)); out.append(m)
    return out
def rep(t, sub=None):
    M = np.zeros((D, D), complex)
    for a in range(N6):
        for b in range(N6):
            if abs(t[a, b]) > 0: M += t[a, b] * E[(a, b)]
    return M
T6 = [rep(t) for t in su_basis(6)]
def embed3(t3, off):
    t = np.zeros((6, 6), complex); t[off:off + 3, off:off + 3] = t3; return t
TL = [rep(embed3(t, 0)) for t in su_basis(3)]; TR = [rep(embed3(t, 3)) for t in su_basis(3)]
Qop = rep(np.diag([1, 1, 1, -1, -1, -1]) / (2 * np.sqrt(3)) * np.sqrt(1.0))        # U(1) generator, Tr Q^2 = 1/2 normalisation
C2_one = sum(t @ t for t in T6).real
print("single 20: C2 =", np.round(np.unique(np.round(np.linalg.eigvalsh(C2_one), 8)), 6), "(expect 5.25)")
def tot(ops, n):                     # sum over n carriers
    I = identity(D, format="csr"); out = []
    for O in ops:
        S = None
        for s in range(n):
            f = None
            for k in range(n):
                g = csr_matrix(O) if k == s else I
                f = g if f is None else kron(f, g, format="csr")
            S = f if S is None else S + f
        out.append(S)
    return out
res = {}
for n in (2,):
    T = tot(T6, n); C2 = sum(t @ t for t in T); ev, V = np.linalg.eigh(C2.toarray().real if np.allclose(C2.toarray().imag, 0) else C2.toarray())
    top = ev.max(); P = V[:, np.abs(ev - top) < 1e-8]
    L2 = sum(t @ t for t in tot(TL, n)); R2 = sum(t @ t for t in tot(TR, n)); Q = tot([Qop], n)[0]
    F = (L2 + R2 + Q @ Q).toarray(); Fp = P.conj().T @ F @ P; fe = np.linalg.eigvalsh((Fp + Fp.conj().T) / 2)
    res[n] = dict(top_C2=float(top), C2_pred=0.75 * n * n + 4.5 * n, dim=int(P.shape[1]), min_flux_casimir=float(fe.min()))
    print("n=%d: top C2 %.4f (pred %.4f), dim %d, min(C2_L+C2_R+Q^2) in multiplet = %.2e" % (n, top, 0.75 * n * n + 4.5 * n, P.shape[1], fe.min()))
# ferromagnet
fer = []
for n, edges, nm in ((2, [(0, 1)], "pair"), (3, [(0, 1), (1, 2)], "path"), (3, [(0, 1), (1, 2), (2, 0)], "triangle")):
    T = tot(T6, n); H = None
    for (i, j) in edges:
        Ti = [None] * len(T6)
        # T_i . T_j = sum_a T_a^(i) T_a^(j)
        I = identity(D, format="csr")
        for O in T6:
            fi = None
            for k in range(n):
                g = csr_matrix(O) if k in (i, j) else I
                fi = g if fi is None else kron(fi, g, format="csr")
            H = -fi if H is None else H - fi
    Hd = H.toarray(); ev = np.sort(np.linalg.eigvalsh((Hd + Hd.conj().T) / 2))
    e0 = ev[0]; deg = int(np.sum(np.abs(ev - e0) < 1e-7)); gap = ev[deg] - e0
    Lap = np.zeros((n, n))
    for (i, j) in edges: Lap[i, i] += 1; Lap[j, j] += 1; Lap[i, j] -= 1; Lap[j, i] -= 1
    lam2 = np.sort(np.linalg.eigvalsh(Lap))[1]
    fer.append(dict(n=n, graph=nm, ground_deg=deg, gap=float(gap), lambda2=float(lam2), ratio=float(gap / lam2)))
    print("ferromagnet n=%d %-8s ground deg %d  gap %.4f  lambda2 %.4f  gap/lambda2 %.4f" % (n, nm, deg, gap, lam2, gap / lam2))
def g2_su3(n): return 4 * np.sqrt(3 / (0.75 * n * n + 4.5 * n))
from scipy.optimize import brentq
tl = json.load(open(os.path.join(ROOT, "data", "explore_pass12802_twoloop.json")))["mu_star"]["2loop"]
n_req = brentq(lambda n: 4 * np.pi / g2_su3(n) - tl["inv_a3"], 1, 200)
coup = {n: float(4 * np.pi / g2_su3(n)) for n in (13, 20, 25, 26, 27, 36, 40)}
out = dict(casimir_single=5.25, multiplets={str(k): v for k, v in res.items()}, ferromagnet=fer, inv_alpha3_by_n=coup, n_required_for_SM_alpha3_at_mu_star=float(n_req))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12803_su3_link.json"), "w"), indent=1)
print("1/alpha_3 by n:", {k: round(v, 2) for k, v in coup.items()}, " n required for SM alpha_3(mu*) = %.2f" % n_req)
