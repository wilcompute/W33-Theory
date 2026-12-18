"""Pass 12985, part 1: strong breaking of the parity-allowed family group SO(3).
 Partners X_a and families Q_i are SO(3) vectors.  The only SO(3)-invariant Yukawa coupling is x Q_i Xbar_i H: x is UNIVERSAL.  All flavour sits in the partner mass matrix M (hermitian by parity):
     Y = x M^-1 x^dagger (seesaw limit), so the LIGHTEST quark goes with the LARGEST partner mass.
 Flavon triplets phi_A, each odd under its own Z2 (real, commutes with P), give  M_q = sum_A c_A^q phi_A phi_A^dagger.  Hierarchical c_A.
 Models (9 quark observables, prior-averaged, same estimator and windows as Passes 12982-84):
   S  shared directions:     M_u and M_d use the SAME three directions, independent sizes
   D  different directions:  M_u and M_d have unrelated directions (control: should fail, large mixing)
   X  no Z2:                 M_q = Phi D c^q D Phi^dagger with full hermitian c^q (control)
   P  shared + one hierarchy: sizes of M_u = (sizes of M_d)^p, p free
 x is diagonalised into the partner mass basis; light states are exact (core of Pass 12978)."""
import io, contextlib, json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
src = open(os.path.join(ROOT, "analysis", "toe_pass12983_selection.py"), encoding="utf-8").read().split("out = {}; lc, hc")[0]; G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
est, obs, core, dev, rng = (G[k] for k in ("estimate", "obs", "core", "dev", "rng")); C = G["C"]; P10 = lambda a: 10. ** a; null = json.load(open(os.path.join(ROOT, "data", "toe_pass12983_selection.json")))["flavour"]["null"][0]
def herm(Phi, c): return np.einsum("nia,na,nja->nij", Phi, c, Phi.conj())
def finish(Mu, Md, xu, xd):
    o = []
    for M, x in ((Mu, xu), (Md, xd)):
        w, U = np.linalg.eigh(M); k = np.argsort(-np.abs(w), 1); o.append((x[:, None, None] * np.take_along_axis(U, k[:, None, :], 2), np.take_along_axis(w, k, 1)))
    return o[0][0], o[1][0], o[0][1], o[1][1]
sz = lambda h: P10(np.stack([h[:, 0] + h[:, 1] + h[:, 2], h[:, 0] + h[:, 1], h[:, 0]], 1))          # smallest mass, step, step
osc = lambda n: np.exp(rng.normal(0, .5, (n, 3))) * rng.choice([-1., 1.], (n, 3)); xo = lambda n: np.exp(rng.normal(0, .3, n))
def S(h): n = len(h); F = C(n); return finish(herm(F, sz(h[:, :3]) * osc(n)), herm(F, sz(h[:, 3:6]) * osc(n)), xo(n), xo(n))
def Dm(h): n = len(h); return finish(herm(C(n), sz(h[:, :3]) * osc(n)), herm(C(n), sz(h[:, 3:6]) * osc(n)), xo(n), xo(n))
def hc(n): c = C(n); return (c + c.conj().transpose(0, 2, 1)) / 2
def X(h):
    n = len(h); F = C(n); o = []
    for a in (h[:, :3], h[:, 3:6]): s = np.sqrt(sz(a)); o.append(np.einsum("nia,na,nab,nb,njb->nij", F, s, hc(n), s, F.conj()))
    return finish(o[0], o[1], xo(n), xo(n))
def Pm(h): d = sz(np.stack([0 * h[:, 0], h[:, 1], h[:, 2]], 1)); n = len(h); F = C(n); return finish(herm(F, d ** h[:, 4:5] * P10(h[:, 3:4]) * osc(n)), herm(F, d * P10(h[:, 0:1]) * osc(n)), xo(n), xo(n))
lo = np.array([-1, 0, 0, -1, 0, 0], float); hi = np.array([2.5, 4, 4, 2.5, 4, 4], float); out = {}
for k, (m, l, u, sd) in dict(S=(S, lo, hi, [.1, 2.4, 2.8, 2., 1.7, 1.3]), D=(Dm, lo, hi, [.1, 2.4, 2.8, 2., 1.7, 1.3]), X=(X, lo, hi, [.1, 2.4, 2.8, 2., 1.7, 1.3]), P=(Pm, np.array([-1, 0, 0, -1, .5]), np.array([2.5, 4, 4, 2.5, 3.]), [2., 1.6, 1.3, .1, 1.7])).items():
    r = est(m, l, u, {"S": "shared directions", "D": "unrelated directions", "X": "no Z2", "P": "shared, one hierarchy"}[k], N=800000, seed=sd); out[k] = r; res[k] = dict(P=r[0], err=r[1], accepted=len(r[2]), relative_to_null=r[0] / null)
print("relative to no parity:", {k: f"{v['relative_to_null']:.2e}" for k, v in res.items()})
rg = np.random.default_rng(4)
for k in ("S", "P"):
    if not len(out[k][2]): continue
    W = out[k][3] / out[k][3].sum(); H = out[k][2][rg.choice(len(W), 300000, p=W)]; res[k]["hyper_median"] = np.median(H, 0).tolist(); s = dict(S=S, P=Pm)[k](H); Yu, Yd = core(*s); o, V = obs(Yu, Yd); z = dev(o) <= 1; s = [x[z] for x in s]; V = V[z]; o = o[z]
    r = np.abs(V[:, 2, 0]) / np.abs(V[:, 2, 1] * V[:, 1, 0]); J = np.abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag) / np.abs(V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0] * V[:, 1, 1])
    res[k].update(models=int(z.sum()), Vub_over_VusVcb=np.percentile(r, [16, 50, 84]).tolist(), sin_delta=np.percentile(J, [16, 50, 84]).tolist(), medians=dict(zip("ct uc sb ds Vus Vcb Vub yt yb".split(), np.median(o, 0).tolist())))
    # theta: published three-loop structure and W_R-gluon estimate
    if "th3" not in globals():
        t = open(os.path.join(ROOT, "analysis", "toe_pass12984_edm_tests.py"), encoding="utf-8").read(); exec("def th3(" + t.split("def th3(")[1].split("# control")[0]); g2 = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}; q = open(os.path.join(ROOT, "analysis", "toe_pass12983_edm_rival.py"), encoding="utf-8").read().split("Z = np.load(")[0]
        with contextlib.redirect_stdout(io.StringIO()): exec(q, g2)
    for nm, f in (("published_structure", lambda: th3(*s)), ("WR_gluon", lambda: g2["theta"](*s, "two-loop"))): d = 1.5e-16 * np.abs(f()); res[k]["dn_" + nm] = np.percentile(d, [16, 50, 84]).tolist()
    print(k, {a: (np.round(b, 4).tolist() if isinstance(b, list) and max(map(abs, b)) > 1e-5 else b) for a, b in res[k].items()})
    np.savez_compressed(os.path.join(ROOT, "data", f"toe_pass12985_{k}.npz"), H=H[:40000].astype(np.float32))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12985_so3_breaking.json"), "w"), indent=1, default=float)
