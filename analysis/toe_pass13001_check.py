"""Pass 13001, part 4.  Checks of the threshold fits. (a) m_bb from the mass matrix itself (the first output used singular vectors without Majorana phases: wrong); (b) step-size convergence; (c) independent integrator: scipy solve_ivp between thresholds; (d) what the neutrino running does: loops on the neutrino legs switched off; (e) can one octet Phi with three given zeros choose the angle?"""
import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12997_loops as L
from toe_pass13000_reopen import center
out = {}
def mats(u, sg, ls, t, j):
    W = L.points(u, u[15]); Wc = center(W, j).conj(); M = {f: (W * c) @ W.conj().T * 1e11 for f, c in (("u", sg[0] * np.exp(u[3:6])), ("d", sg[1] * np.exp(u[6:9])), ("e", ls * np.exp(u[11:14])))}; M["n"] = (Wc * (np.exp(u[14]) * 1e14 * np.array([1, t[0] * np.exp(u[9]), t[1] * np.exp(u[10])]))) @ Wc.T; return M
def ivp(M, x0, lam):
    """independent: full 3x3 running with projectors, no rotation of partner fields, thresholds located by events"""
    F = "uden"; X = {f: x0 * np.eye(3, dtype=complex) for f in F}; Ms = {f: M[f] / 1e14 for f in F}; K = {f: np.zeros((3, 3), complex) for f in F}; t, t1 = math.log(lam), math.log(L.VP); c = H.c0
    pack = lambda: np.concatenate([np.r_[X[f].ravel(), Ms[f].ravel(), K[f].ravel()] for f in F]); dims = lambda: {f: X[f].shape[1] for f in F}
    def unpack(y, D):
        o = {}, {}, {}; p = 0
        for f in F:
            k = D[f]
            for q, sh in zip(o, ((3, k), (k, k), (3, 3))): n = sh[0] * sh[1]; q[f] = y[p:p + n].reshape(sh); p += n
        return o
    while True:
        D = dims()
        def rhs(s, y):
            X_, M_, K_ = unpack(y, D); g = {f: X_[f] @ X_[f].conj().T for f in F}; w = (s - t1) / (math.log(6e16) - t1); g3, g2 = .5 - .19 * w, .33 - .02 * w; Tr = np.trace(3 * g["u"] + 3 * g["d"] + g["e"] + g["n"]).real; r = []
            for f, o in zip(F, "dune"):
                q = 8 * g3 if f in "ud" else 0; h = X_[f].conj().T @ X_[f]; G = .5 * g[f] - 1.5 * g[o]; maj = f == "n"
                r += [(1.5 * (g[f] - g[o]) @ X_[f] + (Tr - q - 2.25 * g2) * X_[f]).ravel(), (M_[f] @ h + (h.T if maj else h) @ M_[f] - q * M_[f]).ravel(), (G @ K_[f] + K_[f] @ (G.T if maj else G) + (2 * Tr - q - 4.5 * g2) * K_[f]).ravel()]
            return c * np.concatenate(r)
        def ev(s, y): M_ = unpack(y, D)[1]; return min([math.exp(s) / 1e14 - np.linalg.svd(M_[f], compute_uv=False).max() for f in F if D[f]] or [1.])
        ev.terminal = True; ev.direction = -1
        s = solve_ivp(rhs, (t, t1), pack().astype(complex), rtol=1e-9, atol=1e-12, events=ev); X, Ms, K = unpack(s.y[:, -1].copy(), D); t = s.t[-1]
        if not len(s.t_events[0]): break
        top = max((f for f in F if D[f]), key=lambda f: np.linalg.svd(Ms[f], compute_uv=False).max()); f = top
        if f == "n": U, e, Vh = np.linalg.svd(Ms[f]); Q = Vh.conj().T; Q = Q * np.exp(-.5j * np.angle(np.diag(Q.T @ Ms[f] @ Q))); Y = X[f] @ Q; K[f] = K[f] + np.outer(Y[:, 0], Y[:, 0]) / e[0]; X[f] = Y[:, 1:]; Ms[f] = np.diag(e[1:]).astype(complex)
        else: e, U = np.linalg.eigh(Ms[f]); o = np.argsort(-abs(e)); e, U = e[o], U[:, o]; Y = X[f] @ U; K[f] = K[f] + np.outer(Y[:, 0], Y[:, 0].conj()) / e[0]; X[f] = Y[:, 1:]; Ms[f] = np.diag(e[1:]).astype(complex)
        t -= 1e-9
    for f in "ude":
        if X[f].shape[1]: K[f] = K[f] + X[f] @ np.linalg.inv(Ms[f]) @ X[f].conj().T
    return {f: v / 1e14 for f, v in K.items()}
def nums(K): Ue = L.eig(K["e"] * L.VP)[1]; Uu, Ud = L.eig(K["u"])[1], L.eig(K["d"])[1]; R, m, _ = np.linalg.svd(K["n"] * H.VEW ** 2 * 1e9); R, m = R[:, ::-1], m[::-1]; a = abs(Ue.conj().T @ R) ** 2; V = abs(Uu.conj().T @ Ud); mee = 1e3 * abs((Ue.conj().T @ K["n"] @ Ue.conj())[0, 0]) * H.VEW ** 2 * 1e9; return np.array([a[0, 1] / (1 - a[0, 2]), a[0, 2], a[1, 2] / (1 - a[0, 2]), (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2), V[0, 1], V[1, 2], V[0, 2], mee, 1e3 * m.sum()])
if __name__ == "__main__":
    np.set_printoptions(suppress=True, linewidth=200)
    for i in (12, 3):
        d = json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.6.json"))); z0, a = H.start(i)
        for k in ("split_c2_free", "split_c2_flux", "split_c1_free"):
            z = np.array(d[k]["x"]); j = 1 if "c2" in k else 0; M = mats(z, *a, j); A = nums(H.run(M, .6, 6e16)); out[f"{i}_{k}_mbb"] = float(A[7]); print(i, k, "m_bb = %.2f meV, sum %.2f" % (A[7], A[8]))
        z = np.array(d["split_c2_flux"]["x"]); M = mats(z, *a, 1); A, B, C = nums(H.run(M, .6, 6e16)), nums(H.run(M, .6, 6e16, nstep=640)), nums(ivp(M, .6, 6e16)); out[f"{i}_independent"] = [A.tolist(), B.tolist(), C.tolist()]
        print("   s12 s13 s23 r Vus Vcb Vub mbb sum"); print("   80 steps    ", A.round(5)); print("   640 steps   ", B.round(5)); print("   solve_ivp   ", C.round(5)); print("   shift/sigma (80 steps - exact)", ((A - C)[:4] / L.E7).round(2))
        N0 = np.linalg.inv(M["n"]) * .36; Kt = H.run(M, .6, 6e16); Kt = dict(Kt); Kt["n"] = N0; T0 = nums(Kt); out[f"{i}_tree_nu"] = T0.tolist(); print("   neutrino matrix without running", T0.round(5), "shift/sigma", ((C - T0)[:4] / L.E7).round(2))
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13001_check.json"), "w"), indent=1)
