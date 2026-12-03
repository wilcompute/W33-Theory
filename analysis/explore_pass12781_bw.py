r"""Pass 12781 (2): fast exact solver for the simultaneous matter + hopping link model -- Brillouin-Wigner / Loewdin effective Hamiltonian.
P = the 27 code states (zero penalty), Q = the rest.  H_eff(E) = H_PP - H_PQ (H_QQ - E)^-1 H_QP is exact at a self-consistent E; H_QQ - E is
gapped (>= ~0.5) so block conjugate gradients with 27 right-hand sides converge in tens of iterations.  g_m and J are then READ OFF as matrix
elements of H_eff: onsite-logical shifts on block A / B (g_m) and link-logical shifts (|J|, rms over the 54 elements), with no spectral fit.
Model and phases as explore_pass12780_simultaneous.py (qutrit Shor, 1,594,323 states); optional weighted hopping checks for the
leading-order-only cage (explore_pass12781_leadingcage.py).
usage: py -3 analysis/explore_pass12781_bw.py <label> <g> <h> <cage: none|z3|lead> [w0]"""
import json, os, sys, time, itertools
import numpy as np
import scipy.sparse as sps
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12780_simultaneous.py"), encoding="utf-8").read().split('if __name__ == "__main__":')[0]
G = {"__file__": os.path.join(HERE, "explore_pass12780_simultaneous.py"), "__name__": "s"}
exec(src, G)
SA, SB, cR, eR, de, dc, n = G["SA"], G["SB"], G["cR"], G["eR"], G["de"], G["dc"], G["n"]
ered, cred = G["ered"], G["cred"]


def set_weights(wA):
    viol_c_w = (((cR @ SA.T) % 3 != 0) * np.asarray(wA)[None, :]).sum(1)
    G["diag"][:] = (G["viol_e"][:, None, None] + G["viol_e"][None, :, None] + 2 * viol_c_w[None, None, :]).reshape(-1)


def wamp(rep, checks, w):
    sup = list(np.nonzero(rep)[0]); tot = 0.0
    for order in itertools.permutations(sup):
        e = np.zeros(len(rep), dtype=np.int64); den = 1.0
        for k in range(len(sup) - 1):
            e[order[k]] = rep[order[k]]; den *= float(w[((checks @ e) % 3 != 0)].sum())
        tot += 1 / den
    return tot


def code_labels():
    """Logical labels (lA, lB, m) of the 27 code states via the logical vectors: onsite logical vB, hopping logical vA."""
    vB = np.array([1, 0, 0, 1, 0, 0, 1, 0, 0])       # weight-3 onsite logical (one site per block) -- checked against S_B below
    vA = np.array([1, 1, 1, 0, 0, 0, 0, 0, 0])       # block phase: a hopping-class representative
    assert not ((SB @ vB) % 3).any() and not ((SA @ vA) % 3).any()
    e_idx = [int(ered((k * vB % 3)[None, :])[0][0]) for k in range(3)]
    c_idx = [int(cred((k * vA % 3)[None, :])[0][0]) for k in range(3)]
    lab = {}
    for a, b, m in itertools.product(range(3), repeat=3):
        lab[(e_idx[a] * de + e_idx[b]) * dc + c_idx[m]] = (a, b, m)
    return lab


def heff(H, P, E, tol=1e-10, maxit=600):
    DIM = H.shape[0]; isP = np.zeros(DIM, bool); isP[P] = True
    Bm = H[:, P].toarray(); Bm[isP] = 0                                     # H_QP
    def A(Y):
        Y = Y.copy(); Y[isP] = 0; Z = H @ Y; Z[isP] = 0; return Z - E * Y
    X = np.zeros_like(Bm); R = Bm.copy(); Pd = R.copy(); rr = np.einsum("ij,ij->j", R.conj(), R).real
    for it in range(maxit):
        AP = A(Pd); al = rr / np.einsum("ij,ij->j", Pd.conj(), AP).real
        X += al * Pd; R -= al * AP; rn = np.einsum("ij,ij->j", R.conj(), R).real
        if np.sqrt(rn.max()) < tol: break
        Pd = R + (rn / rr) * Pd; rr = rn
    HPP = H[P][:, P].toarray()
    return HPP - Bm.conj().T @ X, it


def solve(g, h, theta, wA=None):
    if wA is not None: set_weights(wA)
    t0 = time.time(); H = G["build_csr"](g, h, theta)
    P = np.where(G["diag"] == 0)[0]; lab = code_labels(); assert len(P) == 27 and set(P) == set(lab)
    # E must be the true ground energy (BW is exact there and H_QQ - E is positive definite only below the Q spectrum): get it from a
    # single-vector LOBPCG started on the uniform code-space state, then ONE BW evaluation at that E (consistency: lambda_min(H_eff) - E)
    from scipy.sparse.linalg import lobpcg
    x0 = np.zeros((H.shape[0], 1), complex); x0[P, 0] = 1 / np.sqrt(27)
    d = G["diag"]; Minv = sps.diags(1.0 / (d + 0.5))
    ev, _ = lobpcg(H, x0 + 1e-4 * np.random.default_rng(0).normal(size=x0.shape), M=Minv, largest=False, tol=1e-10, maxiter=400)
    E = float(ev[0])
    He, it = heff(H, P, E); He = (He + He.conj().T) / 2
    consistency = float(np.linalg.eigvalsh(He)[0] - E)
    L = [lab[p] for p in P]
    gmA, gmB, J = [], [], []
    for i, (a, b, m) in enumerate(L):
        for j, (a2, b2, m2) in enumerate(L):
            if (a2 - a) % 3 in (1, 2) and b2 == b and m2 == m: gmA.append(abs(He[j, i]))
            if (b2 - b) % 3 in (1, 2) and a2 == a and m2 == m: gmB.append(abs(He[j, i]))
            if (m2 - m) % 3 in (1, 2) and a2 == a and b2 == b: J.append(abs(He[j, i]))
    rms = lambda v: float(np.sqrt(np.mean(np.square(v))))
    return dict(g=g, h=h, E=E, bw_consistency=consistency, g_m_A=rms(gmA), g_m_B=rms(gmB), J=rms(J), J_spread=float(np.std(J)), cg_iters=int(it), seconds=time.time() - t0)


if __name__ == "__main__":
    label, g, h, cage = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
    w0 = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
    wA = np.array([w0, w0, 1, 1, 1, 1], float)
    theta = np.zeros(n)
    if cage == "z3":
        theta[3] = 2 * np.pi / 3; theta[6] = 4 * np.pi / 3
    elif cage == "lead":
        reps = [np.array([1, 1, 1, 0, 0, 0, 0, 0, 0]), np.array([0, 0, 0, 1, 1, 1, 0, 0, 0]), np.array([0, 0, 0, 0, 0, 0, 1, 1, 1])]
        a = [wamp(v, SA, 2 * wA) for v in reps]; phi = float(np.arccos(-a[0] / (2 * a[1]))); theta[3] = phi; theta[6] = -phi
    r = solve(g, h, theta, wA)
    r.update(label=label, cage=cage, w0=w0)
    print(json.dumps(r), flush=True)
    path = os.path.join(ROOT, "data", "explore_pass12781_bw.json")
    D = json.load(open(path)) if os.path.exists(path) else []
    D = [x for x in D if not (x["label"] == label and x["g"] == g and x["h"] == h and x["cage"] == cage and x["w0"] == w0)] + [r]
    json.dump(D, open(path, "w"), indent=1)
