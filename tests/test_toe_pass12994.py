"""Pass 12994: family rays on CP2."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass12994_rays import I, err, rays, shape  # noqa: E402
from toe_pass12994_predict import ang, quark  # noqa: E402
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass12994_{n}.json")))
def test_rays_rebuild_both_matrices_and_ckm():
    V = I.mixing(); n = 0
    for s in I.PAIRS:
        r = rays(V, s)
        if r is None: continue
        W, a, b = r; n += 1; assert err(W, a, b, V, s) < 1e-10; U = []
        for c in (a, b): e, u = np.linalg.eigh((W * c) @ W.conj().T); U.append(u[:, np.argsort(-abs(e))])
        C = U[0].conj().T @ U[1]; assert np.allclose(abs(C), abs(V), atol=1e-6); assert abs(ang(C)[1] - ang(V)[1]) < 1e-3
    assert n == 12
def test_convention_gamma_equals_delta_and_sign():
    V = I.mixing(delta=np.radians(66)); assert abs(ang(V)[1] - 66) < .2
    for d in (.5, -.5): U = I.mixing(.55, .7, .15, d); assert np.sign((U[0, 1] * U[1, 2] * U[0, 2].conj() * U[1, 1].conj()).imag) == np.sign(d)
def test_universal_coupling_is_block_diagonal():
    """x universal: partner eigenvectors diagonalise the full light-heavy matrix, so CKM is exact even for the light top partner"""
    rg = np.random.default_rng(0); H = rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3)); H = H + H.conj().T; e, u = np.linalg.eigh(H); Z = np.zeros((3, 3)); M = np.block([[Z, .3 * np.eye(3)], [.7 * np.eye(3), H]]); B = np.kron(np.eye(2), u); X = B.conj().T @ M @ B
    for k in range(3): mask = np.ones(6, bool); mask[[k, k + 3]] = False; assert abs(X[k, mask]).max() < 1e-12 and abs(X[k + 3, mask]).max() < 1e-12
def test_patterns_and_predictions():
    d = D("predict"); c = d["constrained_12"]; assert c["chi2"] < 1 and abs(c["Vus_pred"] - .222) < .002; assert min(d[f"constrained_{i}"]["chi2"] for i in (3, 4, 11)) > 2
    A = np.array(d["branch12_mc"]); assert np.percentile(A[:, 3], 95) < 3.5 and np.percentile(A[:, 1], 95) < 64; assert np.allclose(A[:, 4], 1, atol=1e-6)
