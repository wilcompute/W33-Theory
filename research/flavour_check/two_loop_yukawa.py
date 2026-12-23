"""Pass 13108: two-loop Yukawa and mixed gauge-Yukawa terms (Luo, Wang, Xiao hep-ph/0211440 eq. 35, two-component fermions, quartic couplings neglected) for the two-partner model, checked with the Standard Model.
Masses by the dummy-scalar method.  The terms are evaluated along the fitted solution and added as rates to rebuild_two.py; the fit is then repeated.  Also: decoupling scales varied by a factor 2 = theory error of the V_us prediction."""
import json, math, os, time
import numpy as np
from multiprocessing import Pool
import rebuild_two as B
HERE = os.path.dirname(os.path.abspath(__file__)); P = B.P
GM = np.zeros((8, 3, 3), complex)
for n, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))): GM[2 * n][i, j] = GM[2 * n][j, i] = .5; GM[2 * n + 1][i, j] = -.5j; GM[2 * n + 1][j, i] = .5j
GM[6] = np.diag([1, -1, 0]) / 2; GM[7] = np.diag([1, 1, -2]) / math.sqrt(12); PA = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]) / 2; TR = np.array([-1j * np.array(m) for m in ([[0, 0, 0], [0, 0, 1], [0, -1, 0]], [[0, 0, -1], [0, 0, 0], [1, 0, 0]], [[0, 1, 0], [-1, 0, 0], [0, 0, 0]])]); EP = np.array([[0, 1.], [-1, 0]])
class Block:
    """fermions of one family; each field (colour 1/3/-3, left spin dimension, right spin dimension, X)"""
    def __init__(s, fields):
        s.i, n = {}, 0
        for k, (c, l, r, x) in fields.items(): d = (abs(c), l, r); s.i[k] = np.arange(n, n + math.prod(d)).reshape(d); n += math.prod(d)
        s.n = n; s.t = [[np.zeros((n, n), complex) for _ in range(m)] for m in (8, 3, 3, 1)]; gen = {1: np.zeros((3, 1, 1)), 2: PA, 3: TR}
        for k, (c, l, r, x) in fields.items():
            ix = s.i[k].ravel(); I = lambda m: np.eye(m)
            for A in range(8): s.t[0][A][np.ix_(ix, ix)] = np.kron(np.kron({3: GM[A], -3: -GM[A].T, 1: np.zeros((1, 1))}[c], I(l)), I(r))
            for A in range(3): s.t[1][A][np.ix_(ix, ix)] = np.kron(np.kron(I(abs(c)), gen[l][A]), I(r)); s.t[2][A][np.ix_(ix, ix)] = np.kron(np.kron(I(abs(c)), I(l)), gen[r][A])
            s.t[3][0][ix, ix] = x
        s.C = [sum(a @ a for a in t) for t in s.t]
    def yuk(s, terms, nh):
        """terms (index1, index2, doublet, component, conjugated, value)"""
        Y = np.zeros((4 * nh, s.n, s.n), complex)
        for a, b, h, c, cj, v in terms:
            for k, z in ((0, 1.), (1, -1j if cj else 1j)): Y[4 * h + 2 * c + k, a, b] += v * z / math.sqrt(2); Y[4 * h + 2 * c + k, b, a] += v * z / math.sqrt(2)
        return Y
def sw(A, m, Z): return (A @ m @ Z).sum(0)
def two(blocks, Ys, Yt, CS, g2):
    """beta_II without g^4 for block 0; Ys: Yukawas of every block, Yt: tree tensor (m, n, n) of the coupling of block 0 (scalars m: same labels as Ys, or a dummy), CS[k]: scalar Casimirs per scalar"""
    k = .5; Y = Ys[0]; D = Y.conj().swapaxes(1, 2); N = len(Y); dummy = len(Yt) == 1; C = blocks[0].C; Y2 = np.einsum("aij,ajk->ik", D, Y); Y2d = Y2.conj().T; Yt2 = np.einsum("aij,ajk->ik", Y, D); tr = lambda e, *z: sum(np.einsum(e, *[w[i] for w in z], optimize=True) for i in range(len(Ys))); DS = [y.conj().swapaxes(1, 2) for y in Ys]; S2 = tr("aij,bji->ab", DS, Ys).real; Y2S = [np.einsum("cij,cjk->ik", y, d) for y, d in zip(Ys, DS)]; H = tr("aij,bjk,ki->ab", Ys, DS, Y2S).real; Hb = np.zeros((N, N))
    for y, d in zip(Ys, DS): Hb += np.einsum("aij,bji->ab", y, np.array([sw(d, m, d) for m in y])).real
    YF = [tr("ij,ajk,bki->ab", [b.C[q] for b in blocks], Ys, DS).real for q in range(4)]; YF = [(a + a.T) / 2 for a in YF]; out = []
    CSd = [np.diag(c) for c in CS]
    for a, T in enumerate(Yt):
        Td = T.conj().T; YTY = sw(Y, Td, Y); r = np.zeros_like(T); DT = np.einsum("bij,jk->bik", D, T)
        r += 2 * sum((Y @ DT[b] @ D @ Y[b]).sum(0) for b in range(N)) - 2 * sw(Y, (DT @ D).sum(0), Y); m = Y2 @ Td + Td @ Y2d; m = Y2 @ Td + Td @ Yt2; r -= sw(Y, m, Y)
        r -= .125 * (sw(Y, Y2, D) @ T + T @ sw(D, Yt2, Y)); W = np.einsum("bc,bij,cjk->ik", S2, Y, D, optimize=True); W2 = np.einsum("bc,cij,bjk->ik", S2, D, Y, optimize=True); r -= 1.5 * k * (W @ T + T @ W2)
        if not dummy:
            Z = np.einsum("c,cij->ij", S2[a], D); r -= 4 * k * sw(Y, Z, Y); r -= 2 * k * np.einsum("b,bij->ij", Hb[a], Y) + 3 * k * np.einsum("b,bij->ij", H[a], Y)
        for q in range(4):
            Cq, G = C[q], g2[q]; Cc = Cq.conj()     # upper index: C* acts on the left of Y (Y maps psi to conjugate psi)
            L = Cc; R = Cq; r += G * (3 * (L @ YTY + YTY @ R) + 5 * sw(Y, R @ Td + Td @ L, Y) - 1.75 * (L @ Yt2 @ T + T @ Y2 @ R) - .25 * (sw(Y, R, D) @ T + T @ sw(D, L, Y)))
            for t in blocks[0].t[q]: u = sw(D, t.conj(), Y); r += 6 * G * (t.conj() @ T @ u + sw(Y, t, D) @ T @ t)
            c = np.array(CS[q]); cy = c[:, None, None] * Y; r += G * (6 * sw(cy, Td, Y) + 4.5 * (np.einsum("bij,bjk->ik", cy, D) @ T + T @ np.einsum("bij,bjk->ik", D, cy)))
            if not dummy: r += G * (10 * k * np.einsum("b,bij->ij", YF[q][a], Y) - 12 * c[a] * YTY)
        out.append(r)
    out = np.array(out); return lambda I, J: float((np.vdot(Yt[:, I][:, :, J], out[:, I][:, :, J]) / np.vdot(Yt[:, I][:, :, J], Yt[:, I][:, :, J])).real)
def sm(yt, yb, g3=0, g2=0, gy=0):
    b = Block(dict(q=(3, 2, 1, 1/6), u=(-3, 1, 1, -2/3), d=(-3, 1, 1, 1/3))); T = []
    for a in range(3):
        for i in range(2):
            T.append((b.i["q"][a, i, 0], b.i["d"][a, 0, 0], 0, i, True, yb))
            for j in range(2):
                if EP[i, j]: T.append((b.i["q"][a, i, 0], b.i["u"][a, 0, 0], 0, j, False, yt * EP[i, j]))
    Y = b.yuk(T, 1); r = two([b], [Y], Y, [[0] * 4, [.75] * 4, [0] * 4, [.25] * 4], [g3**2, g2**2, 0, gy**2]); return r(b.i["q"].ravel(), b.i["u"].ravel())
FIELDS = dict(q=(3, 2, 1, 1/6), qc=(-3, 1, 2, -1/6), l=(1, 2, 1, -.5), lc=(1, 1, 2, .5)); PF = dict(U=dict(U=(3, 1, 1, 2/3), Uc=(-3, 1, 1, -2/3)), Q=dict(Q=(3, 2, 2, -1/3), Qc=(-3, 2, 2, 1/3)), D=dict(D=(3, 1, 1, -1/3), Dc=(-3, 1, 1, 1/3)), E=dict(E=(1, 2, 2, 0)), N=dict(S=(1, 1, 1, 0), TL=(1, 3, 1, 0), TR=(1, 1, 3, 0)))
def family(active, x):
    """active: kinds present; x: couplings of each kind.  returns block, Yukawa tensor, tree tensors of each coupling, mass tensors"""
    F = dict(FIELDS)
    for f in active: F.update(PF[f])
    b = Block(F); I = b.i; T = {f: [] for f in active}; sg = 2 * PA; s34, s12 = math.sqrt(3) / 2, 1 / math.sqrt(2)
    for side in (0, 1):
        f, g = ("q", "l") if side == 0 else ("qc", "lc"); fi = (lambda a, i: I[f][a, i, 0]) if side == 0 else (lambda a, i: I[f][a, 0, i]); gi = (lambda i: I[g][0, i, 0]) if side == 0 else (lambda i: I[g][0, 0, i]); h, o = side, 1 - side
        for i in range(2):
            for a in range(3):
                if "D" in T: T["D"].append((fi(a, i), I["Dc" if side == 0 else "D"][a, 0, 0], h, i, True, 1.))
                for j in range(2):
                    if "U" in T and EP[i, j]: T["U"].append((fi(a, i), I["Uc" if side == 0 else "U"][a, 0, 0], h, j, False, EP[i, j]))
                    if "Q" in T:       # q_i eps_ij Qc_{j r} contracted with H_o,k eps_{r k}
                        for r_ in range(2):
                            for k in range(2):
                                v = EP[i, j] * EP[r_, k]
                                if v: T["Q"].append((fi(a, i), I["Qc"][a, j, r_] if side == 0 else I["Q"][a, r_, j], o, k, False, v))
            if "E" in T:
                for j in range(2):
                    for r_ in range(2):     # l_i eps_ij E_{j r} H_o,r^* (H* transforms as a conjugate doublet)
                        if EP[i, j]: T["E"].append((gi(i), I["E"][0, j, r_] if side == 0 else I["E"][0, r_, j], o, r_, True, EP[i, j]))
            if "N" in T:
                for j in range(2):
                    if EP[i, j]: T["N"].append((gi(i), I["S"][0, 0, 0], h, j, False, s34 * EP[i, j]))
                    for A in range(3):
                        c = (sg[A].T @ EP)[i, j]
                        if abs(c) > 0: T["N"].append((gi(i), I["TL"][0, A, 0] if side == 0 else I["TR"][0, 0, A], h, j, False, s12 * c))
    tree = {f: b.yuk(T[f], 2) for f in T}; Y = sum((x[f] * tree[f] for f in T), np.zeros((8, b.n, b.n), complex)); M = {}
    for f in active:
        m = np.zeros((1, b.n, b.n), complex); pr = {"U": [("U", "Uc")], "D": [("D", "Dc")], "Q": [("Q", "Qc")]}.get(f)
        if pr:
            u, v = I[pr[0][0]], I[pr[0][1]]; e = np.kron(np.eye(3), np.kron(EP, EP)) if f == "Q" else np.eye(3); m[0][np.ix_(u.ravel(), v.ravel())] = e
        elif f == "E": u = I["E"].ravel(); m[0][np.ix_(u, u)] = np.kron(EP, EP) / 2
        else: u = np.r_[I["S"].ravel(), I["TL"].ravel(), I["TR"].ravel()]; m[0][u, u] = .5
        M[f] = m + m.transpose(0, 2, 1)
    return b, Y, tree, M
CS2 = [[0] * 8, [.75] * 4 + [0] * 4, [0] * 4 + [.75] * 4, [.25] * 8]
def invariance():
    """gauge invariance of the Yukawa tensors: t^T Y + Y t + scalar rotation = 0, tested by the size of the part not removed by a scalar rotation"""
    b, Y, tree, M = family("UQDEN", dict.fromkeys("UQDEN", 1.)); w = 0
    for f in "UQDEN":
        for ts in b.t:
            for t in ts:
                m = M[f][0]; w = max(w, abs(t.T @ m + m @ t).max()); y = tree[f].reshape(8, -1); r = np.array([(t.T @ a + a @ t).ravel() for a in tree[f]]); c = np.linalg.lstsq(y.T, r.T, rcond=None)[0]; w = max(w, abs(y.T @ c - r.T).max())
    return w
def table(o, n=25):
    """rates (d ln X, d ln M)/dt from the two-loop terms along the solution o (same for all active families)"""
    p = np.array(o["p"]); S_ = np.exp(-np.r_[0, p[1], p[1] + p[2]]); M0 = math.exp(p[0]); r = math.exp(p[7]); a = p[4:7]**3; cr = np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]]); ci = abs(cr); D = abs(np.linalg.eigvalsh(np.diag(S_) + p[3]**3 * np.eye(3) + 1j * cr)) * r * M0 * .6; E = abs(np.linalg.eigvalsh(3 * np.diag(S_) + ci)) * r * M0 * math.exp(p[8]); U = S_ * M0; mass = dict(U=np.sort(U * .6), Q=np.sort(U * .7), N=np.sort(U), D=np.sort(D), E=np.sort(E)); xx = dict(U=p[10], Q=p[10], N=p[10], D=math.exp(p[9]), E=math.exp(p[9])); ts = np.linspace(B.T0, B.T1, n); R = {f: np.zeros((n, 2)) for f in "UQDEN"}
    for i, t in enumerate(ts):
        a3, a2, ax = B.simple(t); act = ["".join(f for f in "UQDEN" if math.log(mass[f][j]) < t) for j in range(3)]; fam = [family(a_, xx) for a_ in act]
        for j in range(3):
            o_ = [fam[j]] + [fam[l] for l in range(3) if l != j]; new = [f for f in act[j] if R[f][i, 1] == 0 and R[f][i, 0] == 0]
            if not new: continue
            bl, Y, tree, M = fam[j]
            for f in new: ids = np.arange(bl.n); R[f][i] = [two([z[0] for z in o_], [z[1] for z in o_], T, CS2, [a3, a2, a2, ax])(ids, ids) / P**2 for T in (tree[f], M[f])]
    return ts, R
TAB = None; OLD = B.rates
def rates(st, t, g, two_, nf, avg):
    out = OLD(st, t, g, two_, nf, avg)
    if TAB is not None:
        for f in out: dx, dm = (np.interp(t, TAB[0], TAB[1][f][:, i]) for i in (0, 1)); out[f][0] = out[f][0] + dx * st[f][0]; out[f][1] = out[f][1] + dm * st[f][1]
    return out
def job(q):
    global TAB
    name, opt, tab = q; TAB = tab; B.rates = rates; return B.fit((name, opt))
def shift(q):
    """V_us prediction when the partners of kind f decouple at c x mass: change of the light coefficients by the one-loop running over ln c"""
    f, c, opt, tab = q; global TAB; TAB = tab; B.rates = rates; run0 = B.run
    src = open(os.path.join(HERE, "rebuild_two.py"), encoding="utf8").read(); a = "if math.log(abs(w[j])) < t: break"; assert src.count(a) == 1; src = src.replace(a, "if math.log(abs(w[j]) * SC.get(f, 1.)) < t: break"); ns = dict(__file__=os.path.join(HERE, "rebuild_two.py"), __name__="shifted", SC={f: c}); exec(compile(src, "shifted", "exec"), ns); ns["rates"] = rates; o = ns["fit"]((f"{f} x {c}", opt)); return [f, c, o["pred"][0], o["chi2"], o["step"]]
if __name__ == "__main__":
    t0 = time.time(); chk = dict(tt=sm(1, 0) / -12, tb=(sm(1, 1) - sm(1, 0) - (sm(1e-4, 1))) / -2.75, bb=sm(1e-4, 1) / -.25, g3=(sm(1, 0, 1) - sm(1, 0)) / 36, g2=(sm(1, 0, 0, 1) - sm(1, 0)) / (225 / 16), gy=(sm(1, 0, 0, 0, 1) - sm(1, 0)) / (393 / 80 * 5 / 3)); print("SM ratios to known values", {k: round(v, 5) for k, v in chk.items()}, "invariance", invariance())
    old = {o["name"]: o for o in json.load(open(os.path.join(HERE, "rebuild_two.json")))}; tab = table(old["two loops"]); print("rates at the top (dlnX, dlnM):", {f: np.round(v[-1], 6).tolist() for f, v in tab[1].items()}, round(time.time() - t0), "s"); full = dict(two=1, thr=True); nt = dict(full, drop=[9])
    with Pool(8) as Po: A = Po.map_async(job, [("two loops + Yukawa", full, tab), ("2pi", dict(full, mode="2pi"), tab), ("no theta12", nt, tab), ("no theta12, gauge only", nt, None)], chunksize=1); Z = Po.map(shift, [(f, c, nt, tab) for f in "UQDEN" for c in (.5, 2.)], chunksize=1); A = A.get()
    for o in A: print(o["name"], "chi2 %.2f step %.4f+-%.4f xu %.4f k %.4f gamma %.2f" % (o["chi2"], o["step"], o["step_err"], o["xu"], o["k"], o["gamma"]), o.get("pred", ""))
    for z in Z: print(z)
    json.dump(dict(sm=chk, tab=[tab[0].tolist(), {f: v.tolist() for f, v in tab[1].items()}], fits=A, shifts=Z), open(os.path.join(HERE, "two_loop_yukawa.json"), "w"), indent=1, default=float); print(round(time.time() - t0), "s")
