"""Pass 12986.  (1) renormalisable potential of three SO(3) family vectors: what directions and sizes does it give, and do the quarks follow?
 (2) neutrinos with their own vectors; (3) size of the next order of theta; (4) how large may the universal partner mass be; (5) sphere with monopole flux: three families as one SO(3) vector; perturbativity.
 Potential (phi_A -> -phi_A separately, A = 1..3, complex SO(3) vectors; G_AB = phi_A^dagger phi_B, S_AB = phi_A . phi_B):
   V = -sum m_A G_AA + sum l_AB G_AA G_BB + sum_{A<B} (a |G_AB|^2 + b |S_AB|^2) + sum d |S_AA|^2 + sum_{A<B} Re(e S_AA S_BB^* + f G_AB^2).   O(1) random couplings, m_A lognormal."""
import io, contextlib, json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}; D = os.path.join(ROOT, "data")
def load(fn, cut, env=None):
    G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}; s = open(os.path.join(ROOT, "analysis", fn), encoding="utf-8").read()
    with contextlib.redirect_stdout(io.StringIO()): exec(s.split(cut)[0] if cut else s, G)
    return G
G = load("toe_pass12985_so3_breaking.py", "lo = np.array([-1"); est, obs, core, dev, C, osc, xo, herm, sz, finish, null = (G[k] for k in ("est", "obs", "core", "dev", "C", "osc", "xo", "herm", "sz", "finish", "null")); rng = G["rng"]; rg = np.random.default_rng(6); P10 = lambda a: 10. ** a
# ---------- (1) potential
PA = [(0, 1), (0, 2), (1, 2)]
def minima(n, steps=5000, spread=.5):
    m = np.exp(rg.normal(0, spread, (n, 3))); l = np.zeros((n, 3, 3)); 
    for A in range(3): l[:, A, A] = np.exp(rg.normal(0, .5, n))
    for A, B in PA: l[:, A, B] = l[:, B, A] = rg.uniform(-.3, .3, n)
    a, b, f, e = rg.uniform(-.5, .5, (n, 3)), rg.uniform(-.5, .5, (n, 3)), *[rg.uniform(0, .3, (n, 3)) * np.exp(2j * np.pi * rg.random((n, 3))) for _ in range(2)]; d = rg.uniform(-.4, .4, (n, 3)); p = (rg.normal(size=(n, 3, 3)) + 1j * rg.normal(size=(n, 3, 3))) * .5; mom = np.zeros_like(p); good = np.ones(n, bool)
    def grad(p):
        g = np.einsum("nia,nib->nab", p.conj(), p); s = np.einsum("nia,nib->nab", p, p); dg = np.einsum("naa->na", g).real; r = p * (-m + 2 * np.einsum("nab,nb->na", l, dg))[:, None, :]; c = p.conj(); r = r + 2 * c * (d * np.einsum("naa->na", s))[:, None, :]
        for k, (A, B) in enumerate(PA):
            ga, gb = g[:, A, B][:, None], s[:, A, B][:, None]; r[:, :, A] += a[:, k, None] * p[:, :, B] * ga.conj() + b[:, k, None] * c[:, :, B] * gb + (e[:, k].conj() * s[:, B, B])[:, None] * c[:, :, A] + f[:, k, None] * ga * p[:, :, B]
            r[:, :, B] += a[:, k, None] * p[:, :, A] * ga + b[:, k, None] * c[:, :, A] * gb + (e[:, k] * s[:, A, A])[:, None] * c[:, :, B] + f[:, k, None].conj() * ga.conj() * p[:, :, A]
        return r
    for t in range(steps): q = grad(p); mom = .9 * mom + .1 * q; p = p - .08 * mom; big = np.abs(p).max((1, 2)) > 30; p[big] = 0; good &= ~big
    g0 = np.abs(grad(p)).max((1, 2)); good &= g0 < 1e-4; return p[good], float(good.mean())
pool, frac = minima(8000); nz = np.sqrt(np.einsum("nia,nia->na", pool.conj(), pool).real); full = nz.min(1) > 1e-2; pool = pool[full]; nz = nz[full]; N = len(pool); ov = np.stack([np.abs(np.einsum("ni,ni->n", pool[:, :, A].conj(), pool[:, :, B])) / (nz[:, A] * nz[:, B]) for A, B in PA], 1); dt = np.abs(np.linalg.det(pool / nz[:, None, :]))
out["potential"] = dict(converged_and_bounded=frac, all_three_nonzero=float(full.mean()), overlaps_16_50_84=np.percentile(ov, [16, 50, 84]).tolist(), orthogonal_pairs=float((ov < 1e-2).mean()), parallel_pairs=float((ov > .99).mean()), all_three_orthogonal=float((ov < 1e-2).all(1).mean()), linearly_independent=float((dt > 1e-2).mean()), generic_mixed=float(((ov > .05) & (ov < .99)).all(1).mean())); print("(1) potential minima:", N, out["potential"])
# quarks: no hierarchy parameters.  Down mass operator phi phi^dagger (|phi|^2)^(k-1), up the same with 2k: sizes v^(2k), v^(4k), v = random vevs; only the two overall scales are free
def model(k, dirs):
    def f(h):
        n = len(h)
        if dirs == "potential": p = pool[rng.integers(N, size=n)]
        else: p = C(n); p = p / np.linalg.norm(p, axis=1)[:, None, :] * np.exp(rng.normal(0, .5, (n, 3)))[:, None, :]
        v = np.linalg.norm(p, axis=1); s = np.sort(v, 1)[:, :1]; w = v / s; u = p / v[:, None, :]; return finish(herm(u, w ** (4 * k) * P10(h[:, :1]) * osc(n)), herm(u, w ** (2 * k) * P10(h[:, 1:2]) * osc(n)), xo(n), xo(n))
    return f
def simple(mod, lo, hi, n=2000000, B=50000):
    c = 0; lo, hi = np.array(lo, float), np.array(hi, float)
    for _ in range(n // B): c += int((dev(obs(*core(*mod(rng.uniform(lo, hi, (B, len(lo))))))[0]) <= 1).sum())
    return c / n, c
out["powers"] = {}
for dirs in ("random", "potential"):
    for k in ((1, 2, 3, 4) if dirs == "random" else (2, 3, 4)): p_, c_ = simple(model(k, dirs), (-1, -1), (2.5, 2.5)); out["powers"][f"{dirs} directions, k={k}"] = dict(P=p_, hits=c_, relative_to_null=p_ / null); print("(1)", dirs, "directions, k =", k, f"P = {p_:.1e} ({c_} hits), relative {p_ / null:.2f}", flush=True)
# ---------- (2) neutrinos with their own vectors
def pm(U_l, U_n, m, me_ok):
    u = np.abs(np.einsum("nji,njk->nik", U_l.conj(), U_n)) ** 2; h = 0; S, B = [], []; res_ = np.zeros(len(m), bool); X = np.einsum("nji,njk->nik", U_l.conj(), U_n)
    for a1, a2, a3 in ((0, 1, 2), (1, 2, 0)):
        d21 = m[:, a2] ** 2 - m[:, a1] ** 2; d31 = np.abs(m[:, a3] ** 2 - m[:, a1] ** 2); r = d21 / np.maximum(d31, 1e-30); e3 = u[:, 0, a3]; e2 = u[:, 0, a2] / (1 - e3); m3 = u[:, 1, a3] / (1 - e3); ok = me_ok & (e2 > .2) & (e2 < .45) & (m3 > .35) & (m3 < .65) & (e3 > .011) & (e3 < .044) & (r > .015) & (r < .06); res_ |= ok; kk = np.sqrt(2.5e-3 / d31[ok]); S += (m[ok].sum(1) * kk).tolist()
        B += (np.abs(np.einsum("na,na->n", X[ok][:, 0] ** 2, m[ok])) * kk).tolist()                                                    # |sum U_ea^2 m_a| (Takagi phases kept in U_n)
    return res_, S, B
def takagi(Nm): V, m, Wh = np.linalg.svd(Nm); ph = np.einsum("nia,nia->na", V.conj(), Wh.conj().transpose(0, 2, 1).conj()); U = V * np.sqrt(ph / np.abs(ph))[:, None, :]; return U[:, :, ::-1], m[:, ::-1]
def neut(kind, dirs, reps=24, n=50000):
    hits = 0; S, B = [], []
    for _ in range(reps):
        q, _r = np.linalg.qr(rg.normal(size=(n, 3, 3)) + (1j * rg.normal(size=(n, 3, 3)) if kind != "real" else 0)); p = pool[rg.integers(N, size=n)] if dirs == "potential" else C(n); R_, _r = np.linalg.qr(rg.normal(size=(n, 3, 3))); f = np.einsum("nij,nja->nia", R_, p)                # relative SO(3) orientation free
        c = osc(n) * np.exp(1j * rg.uniform(0, 2 * np.pi, (n, 3)));
        if kind == "rank2": c[np.arange(n), np.argmin(np.linalg.norm(f, axis=1), 1)] = 0
        Un, m = takagi(np.einsum("nia,na,nja->nij", f, c, f)); ok, s, b = pm(q, Un, m, np.ones(n, bool)); hits += ok.sum(); S += s; B += b
    return dict(P=hits / (reps * n), hits=int(hits), sum_mnu_eV=np.percentile(S, [16, 50, 84]).tolist() if S else None, mee_eV=np.percentile(B, [16, 50, 84]).tolist() if B else None)
out["neutrinos"] = {}
for nm, kw in (("own random vectors, rank 3", dict(kind="c", dirs="random")), ("own random vectors, rank 2", dict(kind="rank2", dirs="random")), ("own vectors from the potential, rank 3", dict(kind="c", dirs="potential")), ("own vectors from the potential, rank 2", dict(kind="rank2", dirs="potential"))): out["neutrinos"][nm] = neut(**kw); print("(2)", nm, {a: (np.round(b, 4).tolist() if isinstance(b, list) else b) for a, b in out["neutrinos"][nm].items()}, flush=True)
# ---------- (3) next order of theta
H = np.load(os.path.join(D, "toe_pass12985_S.npz"))["H"].astype(float); J = lambda V: np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1]); K = []
for r in range(30):
    h = H[rg.integers(len(H), size=40000)]; n = len(h); F = C(n); cu, cd = sz(h[:, :3]) * osc(n), sz(h[:, 3:6]) * osc(n); z = [xo(n), xo(n)]; s = finish(herm(F, cu), herm(F, cd), *z); o, V = obs(*core(*s)); ok = (dev(o) <= 1) & (J(V) > .5); K.append([a[ok] for a in (s[0] / z[0][:, None, None], s[1] / z[1][:, None, None], s[2], s[3], z[0], F, cu, cd, z[1])])
Wu, Wd, Mu, Md, xu, F, cu, cd, xd = (np.concatenate(a) for a in zip(*K)); V = np.einsum("nia,nib->nab", Wu.conj(), Wd); L = lambda M: np.log1p(M * M); R = lambda M: 1 / (1 + M * M)
def nxt(M, U, Mp):                                                      # Im Tr[Y^-1 Q_c Y Q_d] L_c R_d, Y = W diag(1/M) W^dagger, Q_c projectors of the other sector; U_ac = <a|c>
    t = np.einsum("na,nb,nac,nbc,nbd,nad,nc,nd->n", M, 1 / M, U.conj(), U, U.conj(), U, L(Mp), R(Mp)); return t.imag
g2CF = 4 * math.pi / 30 * 4 / 3; pre = g2CF / (16 * math.pi ** 2) ** 3; td = pre * xu ** 4 * nxt(Md, V.conj().transpose(0, 2, 1), Mu); tu1 = pre * nxt(Mu, V, Md); rec = lambda t: dict(theta=np.percentile(np.abs(t), [16, 50, 84]).tolist(), dn=np.percentile(1.5e-16 * np.abs(t), [16, 50, 84]).tolist(), allowed=float((np.abs(t) < 1.2e-10).mean()))
out["next_order"] = dict(n=len(td), down_from_up_partners=rec(td), up_from_down_partners_per_xd4=rec(tu1), **{f"total, x_d = {x}": rec(td + x ** 4 * tu1) for x in (1., .3, .08)}); print("(3)", {k: ({a: (["%.1e" % x for x in b] if isinstance(b, list) else round(b, 3)) for a, b in v.items()} if isinstance(v, dict) else v) for k, v in out["next_order"].items()})
# ---------- (4) universal partner mass, relative size r of the LARGEST flavon mass: M_q -> M_q + r |c_1| |phi_1|^2
out["universal_mass"] = {}
def Um(r_u, r_d):
    def f(h): n = len(h); F = C(n); a, b = sz(h[:, :3]) * osc(n), sz(h[:, 3:6]) * osc(n); E = np.eye(3)[None]; return finish(herm(F, a) + (r_u * np.abs(a).max(1) * osc(n)[:, 0])[:, None, None] * E, herm(F, b) + (r_d * np.abs(b).max(1) * osc(n)[:, 0])[:, None, None] * E, xo(n), xo(n))
    return f
lo = np.array([-1, 0, 0, -1, 0, 0], float); hi = np.array([2.5, 4, 4, 2.5, 4, 4], float); SV = [.1, 2.4, 2.8, 2., 1.7, 1.3]
for ru, rd in ((1e-6, 1e-3), (1e-5, 1e-2), (1e-4, 1e-2), (6e-3, 6e-3)): r = est(Um(ru, rd), lo, hi, f"universal mass, r_u = {ru:g}, r_d = {rd:g}", N=320000, seed=SV); out["universal_mass"][f"r_u={ru:g}, r_d={rd:g}"] = dict(P=r[0], relative_to_null=r[0] / null)
# ---------- (5) sphere: Dirac operator on S^2 with flux n: eigenvalues^2 = l(l + |n|), degeneracy 2l + |n| (each sign), zero modes |n| of one chirality, spin (|n| - 1)/2
sph = {n: dict(zero_modes=n, spin=(n - 1) / 2, real=n % 2 == 1) for n in (1, 2, 3, 4, 5)}; out["sphere"] = {str(k): v for k, v in sph.items()}
T = load("toe_pass12985_tests.py", "hyp = np.median(np.abs(c_), 0)") if False else None
json.dump(out, open(os.path.join(D, "toe_pass12986_round.json"), "w"), indent=1, default=float)
