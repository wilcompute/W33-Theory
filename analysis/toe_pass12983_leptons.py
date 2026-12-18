"""Pass 12983, extra: leptons.  The one anomaly condition of the parity-commuting U(1)_F, 3 sum(q) + sum(l) = 0, can always be met by shifting all quark charges by a common constant
(invisible in the Yukawas), so it does NOT fix the lepton charge differences.  They are tested against data instead.
Test: PMNS and charged-lepton masses for all traceless-type charge patterns with differences up to 4: Y_e = x M^-1 x^dagger, neutrino mass matrix n_ij ~ eps^|l_i + l_j - s| taken in two
ways: 'neutral' Majorana insertion (allowed only for equal charges up to the flavon) with s chosen to maximise P.  eps from the quark posterior.  Windows as in Pass 12947: sin^2 12 in 0.2-0.45, sin^2 23 in 0.35-0.65,
sin^2 13 within a factor 2 of 0.022, m_2/m_3 = 0.17 within 0.3 dex; charged-lepton ratios within 0.5 dex (reported separately)."""
import itertools, json, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rng = np.random.default_rng(3); n = 400000; Z = np.load(os.path.join(ROOT, "data", "toe_pass12983_models.npz"))["H"]; res = {}
C = lambda: np.exp(rng.normal(0, .5, (n, 3, 3))) * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, 3, 3)))
def P(l):
    l = np.array(l, float); e = 10 ** Z[rng.integers(len(Z), size=n), 0][:, None, None]; D = np.abs(l[:, None] - l[None]); st = np.cumsum(rng.uniform(0, 4, (n, 3)), 1)[:, ::-1]; st = st - st[:, 2:]
    x = C() * e ** D; Y = np.einsum("nia,na,nja->nij", x, 10 ** -st * rng.choice([-1., 1.], (n, 3)), x.conj()); U, s, _ = np.linalg.svd(Y); m = (np.abs(np.log10(s[:, 1] / s[:, 0] * 16.8)) < .5) & (np.abs(np.log10(s[:, 2] / s[:, 1] * 207)) < .5); best = (0., 0.)
    for sh in sorted({l[i] + l[j] for i in range(3) for j in range(3)}):
        c = C(); N = (c + c.transpose(0, 2, 1)) / 2 * e ** np.abs(l[:, None] + l[None] - sh); V, t, _ = np.linalg.svd(N); u = np.abs(np.einsum("nji,njk->nik", U.conj(), V)) ** 2                    # rows: e = lightest = index 2
        s13 = u[:, 2, 0]; s12 = u[:, 2, 1] / (1 - s13); s23 = u[:, 1, 0] / (1 - s13); a = (s12 > .2) & (s12 < .45) & (s23 > .35) & (s23 < .65) & (s13 > .011) & (s13 < .044) & (np.abs(np.log10(t[:, 1] / t[:, 0] / .17)) < .3)
        best = max(best, (float(a.mean()), float(sh)))
    return dict(P_masses=float(m.mean()), P_mixing=best[0], spurion_shift=best[1], mass_hits=int(m.sum()))
for l in ((0, 0, 0), (1, 0, 0), (1, 1, 0), (2, 1, 0), (3, 2, 0), (1, 0, 1)): res[str(l)] = P(l); print(l, res[str(l)])
res["best_over_quark_like"] = max(v["P_mixing"] for v in res.values()) / res["(3, 2, 0)"]["P_mixing"]; print("best lepton pattern over quark-like:", res["best_over_quark_like"])
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12983_leptons.json"), "w"), indent=1)
