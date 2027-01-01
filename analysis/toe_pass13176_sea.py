"""Pass 13176 C: why does the left-right law break?  Empty-space energy with carriers AND matter, all directions of the three heights free (54 real numbers, total size fixed), no arrangement presupposed.
 heights H_p (3x3, left x right), p = family.  V = 1/2 [ 3 sum_carriers F(m^2) - 2 sum_matter F(m^2) ],  F = integral k^2 (sqrt(k^2+m^2) - k), k<1.
 matter: quarks Q_i q_j Y_ijp H_p (3 colours, two kinds) and third kind H_i H_j Y_ijp h_p (from det H), same strength (cubic form of E6).
 family rule Y_ijp:  own (i=j=p) | locked (own + all different, = the six phases) | blind (all ones / 3).   usage: sea.py  -> all"""
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy.optimize import minimize
from toe_pass13176_gens import T, NAME
x_, w_ = np.polynomial.legendre.leggauss(40); x_, w_ = (x_ + 1) / 2, w_ / 2; w_ = w_ * 2 * x_; x_ = x_ ** 2
F = lambda m2: (w_ * x_ ** 2 * (np.sqrt(x_ ** 2 + m2[:, None]) - x_)).sum(1); dF = lambda m2: (w_ * x_ ** 2 / 2 / np.sqrt(x_ ** 2 + m2[:, None] + 1e-16)).sum(1)
def lc():
    e = np.zeros((3, 3, 3)); e[0, 1, 2] = e[1, 2, 0] = e[2, 0, 1] = 1; e[0, 2, 1] = e[2, 1, 0] = e[1, 0, 2] = -1; return e
E3 = lc(); I = np.eye(3); own = np.einsum("ij,jk->ijk", I, I); locked = own + np.abs(E3); blind = np.ones((3, 3, 3)) / 3; TEX = dict(own=own, locked=locked, blind=blind)
Tg = np.array(T)
def maps(Y):
    Lg = np.zeros((16, 54 * 2, 3, 3, 3), complex); k = 0
    def quark(H): return np.einsum("ijp,pab->iajb", Y, H).reshape(9, 9)
    def third(H): return np.einsum("ijp,ace,bdf,pef->iabjcd", Y, E3, E3, H).reshape(27, 27)
    def car(H): return np.concatenate([np.einsum("aij,pjk->apik", Tg, H).reshape(8, 27), -np.einsum("pij,ajk->apik", H, Tg).reshape(8, 27)])
    def quark_(G): return np.einsum("ijp,iajb->pab", Y, G.reshape(3, 3, 3, 3))
    def third_(G): return np.einsum("ijp,ace,bdf,iabjcd->pef", Y, E3, E3, G.reshape((3,) * 6))
    def car_(G): A, B = G[:8].reshape(8, 3, 3, 3), G[8:].reshape(8, 3, 3, 3); return np.einsum("aji,apjk->pik", Tg.conj(), A) - np.einsum("apik,ajk->pij", B, Tg.conj())
    return quark, third, car, quark_, third_, car_
def value(v, mp, R, y):
    X = (v[:27] + 1j * v[27:]).reshape(3, 3, 3); n = np.linalg.norm(X); H = X * R / n; q, t, c, q_, t_, c_ = mp; V = 0.; G = np.zeros((3, 3, 3), complex)
    M = c(H); Mr = np.concatenate([M.real, M.imag], 1); U, s, W = np.linalg.svd(Mr, full_matrices=False); V += 1.5 * F(s * s).sum(); g = (U * (1.5 * 2 * s * dF(s * s))) @ W; G += c_(g[:, :27] + 1j * g[:, 27:])
    if y:
        for m, m_, w in ((q, q_, 6.), (t, t_, 1.)): U, s, W = np.linalg.svd(y * m(H)); V -= w * F(s * s).sum(); G -= y * m_((U * (w * 2 * s * dF(s * s))) @ W)
    G = G * R / n; Xn = X / n; G = G - Xn * np.vdot(Xn, G).real; return V, np.concatenate([G.real.ravel(), G.imag.ravel()])
def left(H): M = car_np(H); s = np.linalg.svd(M, compute_uv=False); return int((s < 2e-3 * s[0]).sum()) + 8
def car_np(H): M = maps(own)[2](H); return np.concatenate([M.real, M.imag], 1)
def job(a):
    tex, y, R, seed = a; r = np.random.default_rng(seed); Y = TEX[tex]; mp = maps(Y); best = []
    for s in range(14):
        v = r.normal(size=54); o = minimize(value, v, args=(mp, R, y), jac=True, method="L-BFGS-B", options=dict(maxiter=1500, ftol=1e-15, gtol=1e-9)); X = (o.x[:27] + 1j * o.x[27:]).reshape(3, 3, 3); X /= np.linalg.norm(X); best.append((o.fun, left(X), X))
    b = min(best, key=lambda z: z[0]); qs = np.linalg.svd(mp[0](b[2]), compute_uv=False); return dict(texture=tex, y=y, size=R, energy=float(b[0]), left=b[1], name=NAME.get(b[1], str(b[1])), hits=sum(z[0] < b[0] + 1e-7 for z in best), others=sorted({(round(z[0] - b[0], 5), z[1]) for z in best})[:5], family_sizes=sorted(np.linalg.norm(b[2], axis=(1, 2)).round(3).tolist()), gram=np.linalg.eigvalsh(np.einsum("pab,qab->pq", b[2].conj(), b[2])).round(4).tolist(), singular=[np.linalg.svd(h, compute_uv=False).round(3).tolist() for h in b[2]], quarks=qs.round(3).tolist())
if __name__ == "__main__":
    r = np.random.default_rng(1); v = r.normal(size=54); mp = maps(locked); g = value(v, mp, 1., .7)[1]; e = 1e-5; d = np.array([(value(v + e * z, mp, 1., .7)[0] - value(v - e * z, mp, 1., .7)[0]) / 2 / e for z in np.eye(54)]); print("gradient check", abs(g - d).max(), abs(g).max())
    J = [(t, y, R, 3) for t in TEX for R in (1., .3) for y in ((0, .2, .4, .6, .8, 1., 1.5))]
    with ProcessPoolExecutor(3) as ex: out = list(ex.map(job, J))
    for o in out: print(o["texture"], o["y"], o["size"], o["left"], o["name"], "hits", o["hits"], "gram", o["gram"], "sing", o["singular"], "quarks", o["quarks"], o["others"])
    json.dump(json.loads(json.dumps(out, default=float)), open("../data/toe_pass13176_sea.json", "w"), indent=1)
