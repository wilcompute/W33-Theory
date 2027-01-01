"""Pass 13179 D: absolute neutrino masses from the two heights.  Each 27 has TWO neutral partners: nc (height h2 gives it mass) and S (height h1).  masses of the six: h_a h_b/M_Planck x random x depth factor.  Light ones: the same three combinations of six place-type sets as in 13176/13178.  Dirac table: nc with the first kind, S with the second kind.
 scale: largest up mass at high energy 85 GeV.  h1 = 1.2e16, h2 = h1/16 from 13178.  nothing fitted."""
import json
import numpy as np
import toe_pass13176_depth as d
def draw(T, seed, q=1 / 16, h1=1.2e16, ratio=16., lam=1., planck=2.435e18):
    r = np.random.default_rng(seed); g = lambda *z: (r.normal(size=(T,) + z) + 1j * r.normal(size=(T,) + z)) / np.sqrt(2); v = q ** np.array([2., 1, 0]); D = v[:, None] * v[None]; sy = lambda a: (a + a.transpose(0, 2, 1)) / np.sqrt(2); up = sy(g(3, 3)) * D; tp = np.linalg.svd(up, compute_uv=False)[:, 0]; vev = 85. / np.median(tp)
    h = np.concatenate([g(3, 3) * D / ratio, g(3, 3) * D], 2); NL = np.linalg.qr(h.conj().transpose(0, 2, 1), "complete")[0][:, :, 3:]                      # 5_i (5bar16 h2 + 5bar10 h1)
    lep = (np.concatenate([g(3, 3) * D, g(3, 3) * D], 2) / 2 ** .5 @ NL).transpose(0, 2, 1); Di = np.zeros((T, 6, 6), complex); Di[:, :3, :3] = g(3, 3) * D; Di[:, 3:, 3:] = g(3, 3) * D; di = vev * (Di @ NL).transpose(0, 2, 1)
    vv = np.concatenate([v / ratio, v]) * h1; s = g(6, 6); M = lam * (s + s.transpose(0, 2, 1)) / 2 ** .5 * vv[:, None] * vv[None] / planck
    sc = 1 / np.sqrt(np.abs(vv)); S = sc[:, None] * sc[None]; mn = di * sc @ np.linalg.solve(M * S, (di * sc).transpose(0, 2, 1)); mn = (mn + mn.transpose(0, 2, 1)) / 2; en, Un = np.linalg.eigh(mn @ mn.conj().transpose(0, 2, 1)); m = np.sqrt(np.maximum(en, 0)) * 1e9; el, Ul = np.linalg.eigh(lep @ lep.conj().transpose(0, 2, 1)); P = np.abs(Ul.conj().transpose(0, 2, 1) @ Un) ** 2; bb = np.abs(np.einsum("tij,ti,tj->t", mn, Ul[:, :, 0].conj(), Ul[:, :, 0].conj())) * 1e9; MR = np.linalg.svd(M, compute_uv=False)
    return m, bb, P, MR
def q3(x): return [float(z) for z in np.percentile(x, [5, 50, 95])]
CASES = {"heights 1:16": dict(h1=1.2e16), "heights 1:8": dict(ratio=8., h1=1.2e16), "heights 1:16, lower h1": dict(h1=6e15), "equal heights": dict(ratio=1.)}
def job(a): return draw(50000, a[1], **CASES[a[0]])
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    from scipy.stats import chi2
    out = {}; J = [(c, s) for c in CASES for s in range(12)]
    with ProcessPoolExecutor(4) as ex: A = list(ex.map(job, J))
    for c in CASES:
        m, bb, P, MR = (np.concatenate(z) for z in zip(*[a for a, j in zip(A, J) if j[0] == c])); atm = np.sqrt(m[:, 2] ** 2 - m[:, 0] ** 2); gap = (m[:, 1] ** 2 - m[:, 0] ** 2) / atm ** 2
        L = np.log(np.array([P[:, 0, 1] / P[:, 0, 0], P[:, 1, 2] / P[:, 2, 2], P[:, 0, 2], gap, atm])).T; Y = np.append(d.Y[11:], np.log(.0501)); D = Y - np.median(L, 0); D4 = D[:4]; ch5 = float(D @ np.linalg.solve(np.cov(L.T), D)); ch4 = float(D4 @ np.linalg.solve(np.cov(L[:, :4].T), D4))
        W = np.exp(-.5 * (((L - Y)[:, :4] / .4) ** 2).sum(1)); z = .0501 / atm; i = np.random.default_rng(1).choice(len(W), 40000, p=W / W.sum()); t = dict(splitting_eV=q3(atm), measured_position=float((atm < .0501).mean()), chi2_angles_gap=ch4, p4=float(chi2.sf(ch4, 4)), chi2_with_scale=ch5, p5=float(chi2.sf(ch5, 5)), heavy_GeV=[q3(MR[:, k]) for k in (5, 4, 3, 2, 1, 0)], scale_off=float(np.median(atm) / .0501), effective_draws=float(W.sum() ** 2 / (W ** 2).sum()), given_data=dict(lightest_meV=q3(1e3 * (m[:, 0] * z)[i]), sum_meV=q3(1e3 * (m.sum(1) * z)[i]), bb_meV=q3(1e3 * (bb * z)[i]), splitting_before_rescale=q3(atm[i]))); out[c] = t; print(c, json.dumps(t, default=float), flush=True)
    json.dump(out, open("../data/toe_pass13179_neutrino.json", "w"), indent=1)
