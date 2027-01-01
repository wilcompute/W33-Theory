"""Pass 13199 F: light families from loops, in full for one generation scale.  tree tables have rank one (third family).  partners of left and right fermions have random masses and mixings of strength eta; the strong loop (quarks) and the hypercharge loop (leptons) carry the heavy mass to the light ones.
 dm_ij = K sum_kl U_ik U*_3k (m3 X) V_3l V*_jl  m_g I(m_k^2, m_l^2, m_g^2),  K = 2 alpha_s / 3 pi  or  alpha_Y / 4 pi ;  X_up = A_t,  X_down, X_lepton = mu tan beta.  only ratios of partner masses enter.  same U for up and down (one doublet).
 question: how often do ten light numbers come out right, and how hierarchic is the first family?"""
import json, sys
import numpy as np
M3 = dict(up=130., down=2.3, lepton=1.75); DATA = dict(c=.50, u=.0010, s=.045, d=.0023, mu=.103, e=.00049, Vus=.225, Vcb=.042, Vub=.0037, Vtd=.0086); KEY = list(DATA); AS, AY = .07, .0105
def I(a, b, c):
    """int d^4k of three propagators, positive, symmetric: -(ab ln a/b + bc ln b/c + ca ln c/a)/((a-b)(b-c)(a-c))"""
    a, b, c = a * (1 + 1e-5), b * (1 - 1.3e-5), c * (1 + 3.1e-5); return (a * b * np.log(a / b) + b * c * np.log(b / c) + c * a * np.log(c / a)) / ((a - b) * (b - c) * (a - c))
def herm(r, n): H = r.normal(size=(n, 3, 3)) + 1j * r.normal(size=(n, 3, 3)); return (H + H.conj().transpose(0, 2, 1)) / 2
def partners(r, n, eta, spread): L, W = np.linalg.eigh(herm(r, n)); return np.einsum("nik,nk,njk->nij", W, np.exp(1j * eta * L), W.conj()), np.exp(spread * r.normal(size=(n, 3)))
def sample(r, n, eta, spread=.5, tanb=50., at=1.5, gen=0.):
    """gen: size of a general trilinear matrix, not tied to the tree table, in units of partner mass (it also connects the light families directly)"""
    P = {k: partners(r, n, eta, spread) for k in "QudLe"}; mg, mb, mu = (np.exp(.5 * r.normal(size=n)) for _ in range(3)); A = at * r.uniform(-1, 1, n); O = {}; E = np.zeros((n, 3, 3), complex); E[:, 2, 2] = 1
    for nm, x, y, K, g, X in (("up", "Q", "u", 2 * AS / 3 / np.pi, mg, A), ("down", "Q", "d", 2 * AS / 3 / np.pi, mg, mu * tanb), ("lepton", "L", "e", AY / 4 / np.pi, mb, mu * tanb)):
        (U, a), (V, b) = P[x], P[y]; f = (g * X)[:, None, None] * I(a[:, :, None], b[:, None, :], (g ** 2)[:, None, None]); D = K * np.einsum("nik,nk,nkl,nl,njl->nij", U, U[:, 2].conj(), f, V[:, 2], V.conj())
        if gen: T = gen * (r.normal(size=(n, 3, 3)) + 1j * r.normal(size=(n, 3, 3))) / 2 ** .5; D = D + K * np.einsum("nik,nmk,nmp,npl,nkl,njl->nij", U, U.conj(), T, V, g[:, None, None] * I(a[:, :, None], b[:, None, :], (g ** 2)[:, None, None]), V.conj(), optimize=True)
        u, s, v = np.linalg.svd(E + D); O[nm] = (u, s[:, ::-1] / s[:, :1] * M3[nm], D)
    C = np.abs(np.einsum("nia,nib->nab", O["up"][0].conj(), O["down"][0]))[:, ::-1, ::-1]; z = np.stack([O["up"][1][:, 1], O["up"][1][:, 0], O["down"][1][:, 1], O["down"][1][:, 0], O["lepton"][1][:, 1], O["lepton"][1][:, 0], C[:, 0, 1], C[:, 1, 2], C[:, 0, 2], C[:, 2, 0]], 1); return z
def chi(z): return np.abs(np.log10(z / np.array(list(DATA.values()))))
if __name__ == "__main__":
    o = dict(data=DATA, scans=[]); assert abs(I(np.array(1.), np.array(1.), np.array(1.)) - .5) < .02
    for eta, spread, gen in ((.3, .5, 0), (.8, .5, 0), (.8, 1.5, 0), (.8, 2.5, 0), (.3, .5, .3), (.8, .5, .3), (.8, .5, 1), (.8, 1.5, 1)):
        z = np.concatenate([sample(np.random.default_rng(s), 30000, eta, spread, gen=gen) for s in range(4)]); d = chi(z); qk = d[:, [0, 1, 2, 3, 6, 7, 8, 9]].max(1); q = dict(eta=eta, spread=spread, gen=gen, median=dict(zip(KEY, np.median(z, 0))), below=dict(zip(KEY, (z < np.array(list(DATA.values()))).mean(0))), all_within_3=float((d.max(1) < np.log10(3)).mean()), all_within_10=float((d.max(1) < 1).mean()), quarks_within_3=float((qk < np.log10(3)).mean()), best=float(10 ** d.max(1).min()), best_quarks=float(10 ** qk.min()), best_case=dict(zip(KEY, z[qk.argmin()]))); o["scans"].append(q); print(eta, spread, gen, {k: float("%.2g" % v) for k, v in q["median"].items()}, "| below", [round(float(v), 2) for v in q["below"].values()], "|", q["all_within_10"], q["quarks_within_3"], round(q["best"], 2), round(q["best_quarks"], 2), flush=True)
    json.dump(json.loads(json.dumps(o, default=float)), open("../data/toe_pass13199_loops.json", "w"), indent=1)
