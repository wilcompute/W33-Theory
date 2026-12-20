"""Pass 13008, part 1.  Neutrino mass matrices built from the SAME S and A as quarks and charged leptons.
 Rule: couplings real, every A comes with i (CP broken only by A).  Symmetric 3x3 building blocks: polynomials in S (or S^-1) and i[A]x, including the commutator i[S, A] that Pass 13006 and the parallel track did not try.
 m_nu or its inverse = sum of 2 or 3 blocks: 1 or 2 numbers for splitting ratio, 3 angles, delta.  Both orderings.  U_e from the three 13-number fits of Pass 13007.
 Grid over all coefficients, then polish.  Usage: scan <target seed: 0 data, >0 random mixing matrix> ; parts: data | control n"""
from toe_pass13007_joint import Ue_of, S0, herm
from toe_pass13005_common import *
from toe_pass13006_lepton import dl
from scipy.optimize import least_squares
from multiprocessing import Pool
import itertools
J = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_joint_fit.json")))["best3"][:3]
def blocks(sg, x):
    S = np.diag(S0(tuple(sg))).astype(complex); A = herm(np.zeros(3), np.array(x[1:4])); R = np.linalg.inv(S); I = np.eye(3); a = np.array(x[1:4]); P = np.outer(a, a); c = lambda X, Y: X @ Y - Y @ X
    B = {"1": I, "S": S, "R": R, "SS": S @ S, "RR": R @ R, "AA": A @ A, "[S,A]": c(S, A), "[R,A]": c(R, A), "[SS,A]": c(S @ S, A), "[RR,A]": c(R @ R, A), "ASA": A @ S @ A, "ARA": A @ R @ A, "{S,AA}": S @ A @ A + A @ A @ S, "{R,AA}": R @ A @ A + A @ A @ R, "RAAR": R @ A @ A @ R, "SAAS": S @ A @ A @ S}
    for k, M in B.items(): assert np.allclose(M, M.T, atol=1e-9 * abs(M).max()), k
    return {k: M / np.linalg.norm(M) for k, M in B.items()}
NO = dict(r=math.log(7.49e-5 / 2.513e-3), t=np.array([.3039, .0224, .48]), e=np.array([.0115, .00055, .03])); IO = dict(r=math.log(7.49e-5 / 2.484e-3), t=np.array([.3039, .0223, .52]), e=np.array([.0115, .00056, .03]))
def obs(M, Ue):   # M (n,3,3) complex symmetric; returns for both orderings ratio, angles, delta
    w, V = np.linalg.eigh(M @ M.conj().transpose(0, 2, 1)); w = np.maximum(w, 1e-300); U = np.einsum("ji,njk->nik", Ue.conj(), V); out = []
    for o, io in (([0, 1, 2], 0), ([1, 2, 0], 1)):
        u = U[:, :, o]; m2 = w[:, o]; a = abs(u)**2; c = 1 - a[:, 0, 2] + 1e-15; s12, s13, s23 = a[:, 0, 1] / c, a[:, 0, 2], a[:, 1, 2] / c; r = (m2[:, 1] - m2[:, 0]) / np.maximum(m2[:, 1] - m2[:, 2] if io else m2[:, 2] - m2[:, 0], 1e-300)
        Jc = (u[:, 0, 0] * u[:, 1, 1] * u[:, 0, 1].conj() * u[:, 1, 0].conj()).imag; k = np.sqrt(np.maximum(s12 * (1 - s12) * s23 * (1 - s23) * s13, 1e-30)); d = np.degrees(np.arctan2(Jc / (k * (1 - s13)), (s12 * s23 + (1 - s12) * (1 - s23) * s13 - a[:, 2, 0]) / (2 * k))) % 360
        out.append((np.log(np.maximum(r, 1e-30)), np.stack([s12, s13, s23], 1), d, np.sqrt(m2)))
    return out
def chi(o, D, io, T):
    r, t, d, m = o; q = np.concatenate([((r - D["r"]) / .03)[:, None], (t - (T[0] if T is not None else D["t"])) / D["e"]], 1)
    dd = d - (T[1] if T is not None else 274.); dd = (dd + 180) % 360 - 180; z = dd / 22. if (io or T is not None) else np.sqrt(np.interp(d, DX, DS)); return np.concatenate([q, z[:, None]], 1)
g = np.r_[-np.logspace(4, -4, 49), np.logspace(-4, 4, 49)]
def job(q):
    e, combo, inv, seed = q; sg, x = J[e][1], J[e][2]; B = blocks(sg, x); Ue = Ue_of(3., tuple(sg), x); Bs = [B[k] for k in combo]; T = None
    if seed: rng = np.random.default_rng(seed); z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); Q = np.linalg.qr(z)[0]; a = abs(Q)**2; c = 1 - a[0, 2]; T = (np.array([a[0, 1] / c, a[0, 2], a[1, 2] / c]), rng.uniform(0, 360))
    C = g[:, None] if len(combo) == 2 else np.stack(np.meshgrid(g, g, indexing="ij"), -1).reshape(-1, 2); M = Bs[0] + np.einsum("nk,kij->nij", C, np.array(Bs[1:]))
    def ev(C, full=False):
        M = Bs[0] + np.einsum("nk,kij->nij", C, np.array(Bs[1:])); M = np.linalg.inv(M + 1e-13 * np.eye(3)) if inv else M; O = obs(M, Ue); return O
    out = []
    try: O = ev(C)
    except np.linalg.LinAlgError: return []
    for io, D in ((0, NO), (1, IO)):
        c2 = (chi(O[io], D, io, T)**2).sum(1); best = None
        for i in np.argsort(c2)[:6]:
            s = np.sign(C[i]); f = lambda y: chi(ev((s * np.exp(y))[None])[io], D, io, T)[0]
            try: b = least_squares(f, np.log(abs(C[i])), max_nfev=60)
            except Exception: continue
            if best is None or 2 * b.cost < best[0]: o = ev((s * np.exp(b.x))[None])[io]; best = (2 * b.cost, (s * np.exp(b.x)).tolist(), o[1][0].tolist(), float(o[2][0]), (o[3][0] / o[3][0].max()).tolist())
        if best: out.append((best[0], len(combo) - 1, combo, inv, "IO" if io else "NO", e) + best[1:])
    return out
K = list(blocks(J[0][1], J[0][2]))
def allj(seed, es=(0, 1, 2)): return [(e, c, inv, seed) for e in es for n in (2, 3) for c in itertools.combinations(K, n) for inv in (0, 1)]
if __name__ == "__main__":
    with Pool(8) as P:
        if sys.argv[1] == "data":
            R = sorted(sum(P.imap_unordered(job, allj(0), chunksize=4), []), key=lambda r: r[0]); json.dump(R[:400], open(os.path.join(ROOT, "data", "toe_pass13008_nu.json"), "w"))
            for n in (1, 2): L = [r for r in R if r[1] == n]; print(n, "free: tried", len(L), "chi2 < 5, 12, 30:", [sum(r[0] < c for r in L) for c in (5, 12, 30)]); [print("  %.2f" % r[0], *r[2:6], "coef", np.round(r[6], 5), "sin2", np.round(r[7], 4), "delta %.0f" % r[8], "m", np.round(r[9], 3)) for r in L[:14]]
        else:
            O = []
            for s in range(1, int(sys.argv[2]) + 1): R = sum(P.imap_unordered(job, allj(s, (0,)), chunksize=4), []); O.append([float(min(r[0] for r in R if r[1] == n)) for n in (1, 2)] + [int(sum(r[0] < 5 for r in R if r[1] == 2))]); print(s, O[-1], flush=True)
            json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13008_nu_control.json"), "w"))
