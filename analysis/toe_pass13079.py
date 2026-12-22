"""Pass 13079: (1) Abbott-type relaxation of the vacuum energy by the model's axions; (2) Bousso-Polchinski count
on a Calabi-Yau threefold; (3) tan beta = 1 at the matching points: window from the corpus's SM running, and Higgs
Parity as the reason; (4) magic cost of Fibonacci braiding: T-count per generator and stabiliser Renyi entropy of the
golden-chain ground state; (5) numbers for the experiment proposal."""
import os, json, math, runpy
import numpy as np
from math import gamma, pi, log, log10
from scipy.integrate import solve_ivp
from fractions import Fraction as F

out = {}
MP = 2.435e18
LamObs = 2.5e-47  # GeV^4

# ---------------- (1) relaxation ----------------
# V(phi) = V0 - g phi + L^4 cos(phi/f): stops when the slope can no longer overcome the barrier (L^4/f > g); final
# vacuum energy lands within one step dV = 2 pi f g of zero only if dV <= Lambda_obs.
rows = []
for name, f, V0 in [("Delta-partner ALP", 5e8, (1e10 * MP) ** 2), ("F4 axion", MP / (2 * pi * 20), (1e10 * MP) ** 2),
                    ("F4 axion, low-scale point", MP / (2 * pi * 47), (2.2e3 * MP) ** 2)]:
    g = LamObs / (2 * pi * f)
    dphi = V0 / g
    windings = dphi / (2 * pi * f)
    # rolling must be classical: per Hubble time dphi_cl = g/(3H^2) * H... at the end H -> H_obs; quantum kick H/2pi
    H_end = math.sqrt(LamObs / 3) / MP
    cl_over_q = (g / (3 * H_end ** 2)) * H_end / (H_end / (2 * pi))
    rows.append(dict(field=name, f=f, V0=V0, g_GeV3=g, excursion_GeV=dphi, excursion_over_MP=dphi / MP, windings=windings, classical_over_quantum_at_end=cl_over_q))
    print("(1) %-26s f=%.1e  V0=%.1e GeV^4  slope g=%.1e GeV^3  excursion %.1e M_P  windings %.1e  classical/quantum at end %.1e" % (name, f, V0, g, dphi / MP, windings, cl_over_q))
print("(1) Abbott's empty-universe problem: the roll ends in a de Sitter phase with nothing reheated; plus excursions >> M_P")
out["relaxation"] = rows

# ---------------- (2) Bousso-Polchinski on a CY3 ----------------
from math import lgamma
def logN_ball(K, L):
    return (K / 2) * log(pi) - lgamma(K / 2 + 1) + (K / 2) * log(L)


def exact_count_upto(K, Lmax):
    """theta-series power: number of integer K-vectors with sum n^2 <= L, for all L <= Lmax (big integers)."""
    th = [0] * (Lmax + 1); th[0] = 1
    n = 1
    while n * n <= Lmax:
        th[n * n] += 2; n += 1
    res = [1] + [0] * Lmax
    base, e = th, K
    while e:
        if e & 1:
            res = [sum(res[i] * base[j - i] for i in range(j + 1)) for j in range(Lmax + 1)]
        e >>= 1
        if e:
            base = [sum(base[i] * base[j - i] for i in range(j + 1)) for j in range(Lmax + 1)]
    cum, out_ = 0, []
    for c in res:
        cum += c; out_.append(cum)
    return out_


rows2 = []
for h21 in (1, 20, 101, 149, 272):
    K = 2 * (h21 + 1)
    if K >= 100:
        cnt = exact_count_upto(K, 400)
        Lneed = next((L for L, c in enumerate(cnt) if c >= 10 ** 120), None)
        method = "exact"
    else:
        Lneed = math.exp((120 * log(10) - (K / 2) * log(pi) + lgamma(K / 2 + 1)) * 2 / K)
        method = "ball"
    rows2.append(dict(h21=h21, K=K, L_needed=Lneed, method=method))
    print("(2) h21 = %3d: %3d flux integers; sum n^2 <= %.3g gives 1e120 vacua (%s)" % (h21, K, Lneed, method))
# F-theory dual of heterotic K3 x T2 is F-theory on K3 x K3: G4 in H2(K3) x H2(K3), lattice signature (3,19) x (3,19);
# self-dual G4 lives in the positive part, dimension 3*3 + 19*19 = 370; tadpole N_D3 + G.G/2 = chi/24 = 24 -> G.G <= 48
cntF = exact_count_upto(370, 48)
log10F = log10(cntF[48]) if cntF[48] > 0 else float("-inf")
print("(2) F-theory dual on K3 x K3: 370 self-dual flux directions, G.G <= 48: %.3g = 10^%.1f flux vectors (need 10^120)" % (cntF[48], log10F))
# by tadpole level
for Lk in (8, 16, 24, 32, 48):
    print("     G.G <= %2d: 10^%.1f" % (Lk, log10(cntF[Lk])))
out["bp"] = rows2
out["bp_Ftheory_K3xK3"] = dict(dims=370, GG_max=48, log10_count=log10F, by_L={Lk: log10(cntF[Lk]) for Lk in (8, 16, 24, 32, 48)})

# ---------------- (3) tan beta window ----------------
src = open("analysis/toe_pass12703_round.py", encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G = {"__file__": os.path.abspath("analysis/toe_pass12703_round.py")}
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
ini, beta, mu0f = G["initial"], G["beta_sm"], G["mu0"]
Mt = 172.57
y0 = ini(Mt, a3=0.1181)
mu0 = mu0f(Mt, a3=0.1181)
sol = solve_ivp(lambda t, y: beta(*y), [0, log(mu0 / Mt)], y0, rtol=1e-10, atol=1e-12)
gY, g2, g3, yt, lam = sol.y[:, -1]
blam = beta(gY, g2, g3, yt, lam)[4]
print("(3) at mu0 = %.3e GeV: lambda = %.1e, gY = %.3f, g2 = %.3f, yt = %.3f, beta_lambda = %.2e per e-fold" % (mu0, lam, gY, g2, yt, blam))
tree = (g2 ** 2 + gY ** 2) / 8  # corpus normalisation: lambda(Mt) = 0.126, m_h^2 = 2 lambda v^2 -> MSSM tree lambda = (g^2 + g'^2) cos^2(2 beta) / 8
win = []
for factor in (3, 10):
    dl = abs(blam) * log(factor)
    c2 = dl / tree
    cb = math.sqrt(c2)
    tb_lo = math.tan((math.acos(cb)) / 2); tb_hi = 1 / tb_lo
    win.append(dict(factor=factor, dlambda=dl, cos2b_max=cb, tanb=[tb_lo, tb_hi]))
    print("(3) M_S within x%d of mu0 needs |lambda(M_S)| < %.1e -> |cos 2beta| < %.3f -> tan beta in [%.3f, %.3f]" % (factor, dl, cb, tb_lo, tb_hi))
out["tanb"] = dict(mu0=mu0, beta_lambda=blam, couplings=dict(gY=gY, g2=g2, yt=yt), windows=win)

# ---------------- (4) magic of Fibonacci braiding ----------------
g13077 = runpy.run_path("analysis/toe_pass13077.py", run_name="p13077") if False else None
phi = (1 + 5 ** 0.5) / 2
Fm = np.array([[1 / phi, phi ** -0.5], [phi ** -0.5, -1 / phi]])
R = np.diag([np.exp(-4j * pi / 5), np.exp(3j * pi / 5)])
U = Fm @ R @ Fm
# Clifford test for one qubit: U P U^dag must be a Pauli (up to phase) for P = X, Z
X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); Y = 1j * X @ Z
paulis = [np.eye(2), X, Y, Z]
def is_clifford(U):
    for P in (X, Z):
        Q = U @ P @ U.conj().T
        if not any(abs(abs(np.trace(Q @ Pp.conj().T)) / 2 - 1) < 1e-9 for Pp in paulis[1:]):
            return False
    return True
print("(4) F R F (the nontrivial braid block) is Clifford: %s; R relative phase = 7 pi/5 (not a multiple of pi/4)" % is_clifford(U))
# T-count estimate per braid generator at precision eps: CC-U on (neighbour, neighbour, label) = 2 Toffolis (7 T each, exact)
# + single-qubit U by Z-Y-Z Euler (3 rotations), each ~ 3 log2(1/eps) T (Ross-Selinger) + controlled phases (2 rotations)
tc = []
for eps in (1e-3, 1e-6, 1e-10):
    t = 2 * 7 + 5 * math.ceil(3 * math.log2(1 / eps))
    tc.append(dict(eps=eps, T_count=t))
    print("(4) T-count per braid generator at eps = %.0e: ~%d" % (eps, t))


def golden_chain_state(n):
    """ground state of H = -sum e_i (Temperley-Lieb projectors) on n strands at the Fibonacci point, embedded in qubits."""
    def qint(m, A):
        return (-1) ** (m - 1) * (A ** (2 * m) - A ** (-2 * m)) / (A ** 2 - A ** (-2))
    A = np.exp(2j * pi / 5)
    P = [[F(0)]]
    for _ in range(n):
        P = [p + [p[-1] + d] for p in P for d in (F(1, 2), F(-1, 2)) if 0 <= p[-1] + d <= F(3, 2)]
    idx = {tuple(p): k for k, p in enumerate(P)}
    H = np.zeros((len(P), len(P)))
    for i in range(1, n):
        for p in P:
            if p[i - 1] != p[i + 1]:
                continue
            for q in P:
                if q[:i] == p[:i] and q[i + 1:] == p[i + 1:]:
                    H[idx[tuple(q)], idx[tuple(p)]] -= np.sqrt((qint(int(2 * p[i] + 1), A) * qint(int(2 * q[i] + 1), A)).real) / qint(int(2 * p[i - 1] + 1), A).real
    w, v = np.linalg.eigh(H)
    psi_paths = v[:, 0]
    bits = lambda p: [int(x) if x.denominator == 1 else int(x - F(1, 2)) for x in p[1:]]
    psi = np.zeros(2 ** n)
    for k, p in enumerate(P):
        b = bits(p); psi[int("".join(map(str, b)), 2)] = psi_paths[k]
    return psi / np.linalg.norm(psi), len(P)


def fwht(a):
    a = a.copy(); h = 1
    while h < len(a):
        for i in range(0, len(a), 2 * h):
            x = a[i:i + h].copy(); y = a[i + h:i + 2 * h].copy()
            a[i:i + h] = x + y; a[i + h:i + 2 * h] = x - y
        h *= 2
    return a


def M2(psi):
    """stabiliser Renyi entropy M2 = -log2( sum_P <P>^4 / 2^n ) (Leone-Oliviero-Hamma)."""
    n = int(round(log(len(psi), 2))); N = len(psi); s = 0.0
    xs = np.arange(N)
    for a in range(N):
        v = np.conj(psi) * psi[xs ^ a]  # <x| psi*  psi(x xor a): expectation of X^a Z^b = sum_x (-1)^{b.x} psi*(x) psi(x^a)
        e = fwht(v)
        s += np.sum(np.abs(e) ** 4)
    return -log(s / N, 2)


mag = []
rng = np.random.default_rng(3)
for n in (6, 8, 10, 12):
    psi, dim = golden_chain_state(n)
    m = M2(psi)
    r = rng.normal(size=2 ** n) + 1j * rng.normal(size=2 ** n); r /= np.linalg.norm(r)
    mr = M2(r)
    mag.append(dict(n=n, dim=dim, M2=m, M2_per_qubit=m / n, haar_M2=mr, haar_per_qubit=mr / n))
    print("(4) golden chain n=%2d (dim %4d): M2 = %.3f (%.3f per qubit); Haar random %.3f per qubit; stabiliser states 0" % (n, dim, m, m / n, mr / n))
# control: a stabiliser state must give M2 = 0
ctrl = np.zeros(2 ** 6); ctrl[[0, 63]] = 1 / np.sqrt(2)
assert abs(M2(ctrl)) < 1e-9
out["magic"] = dict(FRF_clifford=is_clifford(U), Tcount=tc, golden=mag)

# ---------------- (5) proposal numbers (from 13077/13078 data) ----------------
d78 = json.load(open("data/toe_pass13078.json"))
out["proposal"] = dict(layout=d78["photon_layout"]["layout"], budget=d78["photon_layout"]["budget"])
json.dump(out, open("data/toe_pass13079.json", "w"), indent=1, default=float)
