"""Pass 13005, part 2.  Neutrino sizes with phases.  Quark points fixed (version 12 with equal sizes and 90 deg from the quark-only fit; versions 3 and 12 of the flux rule), neutrino matrix at tree level with targets shifted by the running of Pass 13001, NuFIT 7.0 delta profile included.
 Majorana sizes n = (1, r2 e^{i a}, r3 e^{i b}).  Cases: one phase (a or b; phases measured from point 1) or both.  Profile of chi2 over delta, sum and m_bb ranges.   usage: script.py label"""
import itertools, json, math, sys
from toe_pass13005_common import *
import toe_pass12994_leptons as Lp, toe_pass12997_loops as L
from toe_pass13000_reopen import center
from toe_pass12995_real import delta
from scipy.optimize import least_squares
lab = sys.argv[1]; STEP = int(sys.argv[2]) if len(sys.argv) > 2 else 15; Lp.re = np.array([H.LEP[0] * H.LEP[1], H.LEP[1], 1.]); T = np.array([.3039 + .0053, .0224 + .0008, .480 + .003, .02964 + .00035]); E = np.array([.0055, .00055, .03, .0004])
if lab == "12pair": i, shp = 12, None
else: i = int(lab); shp = base(i)[0][:3]; sg = base(i)[1]; tn = sg * math.acos(-shp[2] * math.tan(shp[0]) * math.tan(shp[1]))
if shp is None:
    x, a = H.start(12); shp = x[:3].copy(); tn = np.sign(x[15]) * math.pi / 2   # angles of the pair fit are recomputed below
    from toe_pass13005_pair import shape; shp = shape()
W = center(L.points(np.r_[shp, np.zeros(12)], tn), 0); res = []
def obs(Ue, n): M = (W * n) @ W.T; R, d, _ = np.linalg.svd(M); m = 1 / d; U = Ue.conj().T @ R; A = abs(U) ** 2; c = 1 - A[0, 2]; o = np.array([A[0, 1] / c, A[0, 2], A[1, 2] / c, (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)]); K = np.linalg.inv(M).conj(); k = math.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)) * 1e3; return o, delta(U, o) % 360, k * m.sum(), k * abs((Ue.conj().T @ K @ Ue.conj())[0, 0])
for s in itertools.product((1, -1), (1, -1), (1,)):
    c = Lp.sizes(W, np.array(s))
    if c is None: continue
    e, U0 = np.linalg.eigh((W * c) @ W.conj().T); Ue = U0[:, np.argsort(-abs(e))]
    for a, b in itertools.product(np.radians(np.arange(0, 360, STEP)), repeat=2):
        n = lambda p: np.array([1, np.exp(p[0] + 1j * a), np.exp(p[1] + 1j * b)])
        def f(p):
            if np.max(np.abs(p)) > 9: return np.full(4, 1e3)
            r = (obs(Ue, n(p))[0] - T) / E; return r if np.all(np.isfinite(r)) else np.full(4, 1e3)
        g = sorted((float(np.sum(f((u, v)) ** 2)), u, v) for u in np.linspace(-3, 3, 7) for v in np.linspace(-3, 4, 8))[:2]
        for _, u, v in g:
            q = least_squares(f, (u, v), max_nfev=30)
            if 2 * q.cost < 40: o, d, su, mb = obs(Ue, n(q.x)); res.append([2 * q.cost, d, su, mb, math.degrees(a), math.degrees(b), *s, *q.x.tolist()])
R = np.array(res); tot = R[:, 0] + np.array([ddelta(d) for d in R[:, 1]]); out = dict(label=lab, shape=list(map(float, shp)), n=len(R)); ok = R[R[:, 0] < 6]
def line(nm, sel):
    if not sel.any(): print("  ", nm, "none below 40"); return
    k = np.argmin(np.where(sel, tot, 1e9)); out[nm] = dict(total=float(tot[k]), chi2_angles=float(R[k, 0]), delta=float(R[k, 1]), sum=float(R[k, 2]), mbb=float(R[k, 3]), phases=R[k, 4:6].tolist()); print(f"   {nm:24s} chi2 {R[k,0]:.1f} + delta {tot[k]-R[k,0]:.1f} = {tot[k]:.1f}  delta {R[k,1]:.0f} sum {R[k,2]:.1f} mbb {R[k,3]:.2f} phases {R[k,4:6]}")
print(lab, "shape", np.round(shp, 4)); rz = lambda v: np.isin(v, (0, 180)); line("real", rz(R[:, 4]) & rz(R[:, 5])); line("one phase on size 2", rz(R[:, 5])); line("one phase on size 3", rz(R[:, 4])); line("phases +-90 only", np.isin(R[:, 4], (0, 90, 180, 270)) & np.isin(R[:, 5], (0, 90, 180, 270))); line("equal phases a = b", R[:, 4] == R[:, 5]); line("two phases", np.ones(len(R), bool))
h = [int(((ok[:, 1] // 30) == k).sum()) for k in range(12)]; out["delta_hist_30deg"] = h; out["ranges"] = dict(sum=[float(ok[:, 2].min()), float(ok[:, 2].max())], mbb=[float(ok[:, 3].min()), float(ok[:, 3].max())]) if len(ok) else None; print("   solutions with chi2 < 6 by delta (30 deg bins)", h, out["ranges"]); json.dump(dict(out, rows=R.round(4).tolist()), open(os.path.join(ROOT, "data", f"toe_pass13005_nuphase_{lab}.json"), "w"))
