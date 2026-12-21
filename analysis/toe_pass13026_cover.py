"""Pass 13026, part 1.  The twelve-flux hexagonal torus is the fourfold cover of the three-flux torus under z -> 2z (deck group = E[2]).
Pull back the three-flux modes with boundary phases (a1, at) in {0, 1/2}^2 (Pass 13024 conventions) and expand them in the twelve-flux
modes (Pass 13025).  Expectation: each phase choice lands in one eigenspace of the parallel operator K = u + v + uv (3ddf83d59);
(1/2, 1/2) -- the rotation-covariant families of Pass 13024 -- gives K = +3, the other three give K = -1 (a flat Z2 twist).
So K = 4P - 1 with P the projector onto modes pulled back from the (1/2,1/2) torus: the factor 3 is a sum over the three nonzero
half-period images with characters (+1,+1,+1) versus (+1,-1,-1), equal weights forced by the hexagonal isometry (Pass 13025)."""
import itertools, json, math, os
import numpy as np
def theta_modes(p, tau, a1, at, N, K=7):
    x, y = p; out = []
    for a in range(N):
        s = 0
        for k in range(-K, K + 1):
            m = k + (a + a1) / N; s += np.exp(1j * math.pi * N * tau * (m + y) ** 2 + 2j * math.pi * N * (m + y / 2) * x - 2j * math.pi * m * at)
        out.append(s)
    return np.array(out)
def vec2(p, tau, a1, at): return theta_modes(p, tau, a1, at, 3)
class F: pass
F.vec = staticmethod(lambda p, tau, a1, at: theta_modes(p, tau, a1, at, 12))
_X = np.roll(np.eye(12), 1, axis=0); _Z = np.diag(np.exp(2j * np.pi * np.arange(12) / 12)); _u = -np.linalg.matrix_power(_X, 6); _v = -np.linalg.matrix_power(_Z, 6)
F.K = _u + _v + _u @ _v
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
tau = np.exp(2j * np.pi / 3); rng = np.random.default_rng(3); pts = rng.random((80, 2))
B12 = np.array([F.vec(p, tau, 0, 0) for p in pts])          # 80 x 12
O = {}
for a1, at in itertools.product((0, .5), repeat=2):
    rows = []
    for a in range(3):
        y = np.array([vec2(2 * p, tau, a1, at)[a] for p in pts])   # three-flux mode a at 2z
        c, res, *_ = np.linalg.lstsq(B12, y, rcond=None); fit = float(np.linalg.norm(B12 @ c - y) / np.linalg.norm(y))
        c = c / np.linalg.norm(c); Kexp = float(np.real(c.conj() @ F.K @ c)); Kvar = float(np.linalg.norm(F.K @ c - Kexp * c))
        rows.append(dict(fit_residual=fit, K=Kexp, K_eigen_residual=Kvar, support=[int(i) for i in np.nonzero(abs(c) > 1e-6)[0]]))
    O[f"a1={a1} at={at}"] = rows; print(f"(a1,at)=({a1},{at}):", [(round(r['K'], 6), r['support'], f"{r['fit_residual']:.1e}") for r in rows])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13026_cover.json"), "w"), indent=1)
