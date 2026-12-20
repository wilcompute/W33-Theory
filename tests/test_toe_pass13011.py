import json, math, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13011_{n}.json")))
def test_tree_limit():
    """tiny couplings and no gauge running: light matrix = x^2 v' / M"""
    import toe_pass13011_rge as R
    g = R.gauge; R.gauge = lambda L: (lambda t: 0.,) * 3
    try:
        H = R.herm(np.array([1., .02, 3e-4]), np.array([1e-3, -.01, .2])) * 1e15; r = R.Run(dict(d=1e-3), dict(d=H), 2e17); assert np.allclose(r.C["d"], 1e-6 * R.VP * np.linalg.inv(H), rtol=1e-3) and len(r.th["d"]) == 3
    finally: R.gauge = g
def test_parity_keeps_matrices_hermitian():
    import toe_pass13011_rge as R
    S = np.array([1e16, 2e13, 1e11]); H = R.herm(S + 1e13, np.array([1e13, 1e14, 2e15])); r = R.Run(dict(u=.8, d=.8), dict(u=np.diag(S), d=H), 2e17)
    for f in "ud": assert np.allclose(r.C[f], r.C[f].conj().T, rtol=1e-6, atol=1e-12 * abs(r.C[f]).max())
def test_quark_fit_prefers_small_down_coupling():
    s = {(o["xu"], o["xd"], o["L"]): o["chi2"] for o in load("scan")}; assert s[.7, .2, 2e17] < 2.5 and s[.7, 1., 2e17] > 12 and s[.7, .4, 2e17] < 4
def test_factor_three():
    b = {}
    for o in load("lepton"):
        if o["te"] == .01 and not o["tie"]: b[o["c"]] = min(b.get(o["c"], 9e9), o["chi2"])
    assert b[3] < 3 and min(b[c] for c in (2, 2.5, 3.5, 4)) > 100
def test_hypercharge_beats_b_minus_l():
    h = [o for o in load("hyper") if o["prior"] == .1]; a = min(o["chi2"] for o in h if o["r0"] == .5); b = min(o["chi2"] for o in h if o["r0"] == 1); assert a < 8 and b > 30
def test_single_coupling_fails_at_one_percent(): assert min(o["chi2"] for o in load("single") if o["te"] == .01) > 20
def test_up_sector_zero(): q = load("up")["quark"]; assert q["0.0"][0][0] < 2 and q["-0.01"][0][0] > 8 and q["0.01"][0][0] > 30 and q["-0.5"][0][0] > 1000
def test_blind_mass_ratio(): m = {o["rho"]: o["chi2"] for o in load("mu")}; assert m[.65] < 9 and min(m[r] for r in (-1., 1., 1.667, 0, -.5)) > 30
def test_top_link(): t = [o for o in load("toplink") if o["case"] != "leptons only, quarks 0.6" and o["xn_3e15"] >= .93]; assert max(o["Mt54"] for o in t) > 172.4
def test_nu_R_source_too_small():
    import toe_pass13011_delta as D
    assert D.eps_max() < 3e-9
def test_delta(): d = load("delta"); assert any(195 <= int(k) <= 198 for k in d["2e+17,0.48"])
def test_vacuum_gives_projector_and_hypercharge():
    import toe_pass13011_vacuum as V
    rng = np.random.default_rng(4); w = rng.normal(size=2) + 1j * rng.normal(size=2); e = rng.normal(size=4) + 1j * rng.normal(size=4); v, P = V.vacuum(w, e / np.linalg.norm(e)); n, Z = V.center(v); assert n == 9 and len(Z) == 1 and np.allclose(P @ P, P) and np.allclose(P @ v, 0) and np.linalg.matrix_rank(P) == 4
    q = np.linalg.eigvalsh(Z[0]); q = q / abs(q).max() * 6; q = q if q.max() > 5.9 else -q; assert np.allclose(np.sort(q), [-4, -4, -4, 0, 2, 2, 2, 6])
def test_theta_zero_branch_fits(): b = {tuple(r["sg"]): r for r in load("branch")}; assert b[1, 1]["det"] == 1 and b[1, 1]["chi2"] < 7.5 and b[1, -1]["det"] == -1
def test_control(): c = load("control"); d = [r[1][0] for r in c if r[0] < 0][0]; r = [x[1][0] for x in c if x[0] >= 0]; assert len(r) == 48 and sum(x <= d for x in r) == 2
