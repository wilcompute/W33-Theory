"""Pass 12793."""
import glob, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))
J = lambda pat: [json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "data", pat))]


def best(S, U, Lsize=6):
    rs = [r for r in J("explore_pass12793_jastrow_*.json") if r["S"] == S and abs(r["U"] - U) < 1e-6 and r["L"] == Lsize and r["V"] == 0]
    return min(rs, key=lambda r: r["E0_per_plaq"])


def test_jastrow_beats_local_guide_and_photon_is_free():
    loc = L("explore_pass12792_guidescan.json")["best_by_energy"]
    for S in (1, 2, 4):
        r = best(S, 0.5)
        assert r["E0_per_plaq"] < loc[str(S)]["E0"]
        g = r["g2_by_q"]; assert max(g) - min(g) < 0.15 * (sum(g) / len(g)) + 0.05      # flat in q: free photon
    assert abs(best(1, 0.5)["shape"][0] - 0.5) < 0.05


def test_coupling_versus_spin():
    g = {S: best(S, 0.5)["g2"] for S in (1, 2, 3, 4, 8)}
    assert 1.6 < g[1] < 2.0 and 0.9 < g[2] < 1.15 and g[8] < g[4] < g[3] < g[2]
    for S in g: assert abs(g[S] - (0.16 + 1.67 / S)) < 0.12
    assert abs(best(1, 0.0)["g2"] - g[1]) < 0.2                                      # S = 1: insensitive to U


def test_rotation_and_adjoint_phases():
    R = L("explore_pass12793_rotation.json")
    assert R["max_closed_form_err"] < 1e-12
    d = {r["theta_deg"]: r["C_J"] for r in R["rows"]}
    assert abs(d[60] - d[120]) < 1e-9 and abs(d[60] - 247 / 240) < 1e-9 and abs(d[90] - 1 / 120) < 1e-9
    P = R["adjoint_QCD_R3xS1_phases"]
    assert abs(P["C reconfined (0,2pi/3,-2pi/3)"]["C_J"] - 247 / 240) < 1e-9
    assert P["B1 split (0,pi,pi)"]["C_J"] > 4.0
