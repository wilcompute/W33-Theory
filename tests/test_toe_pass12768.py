"""Pass 12768."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12768_round.json")))
Q = json.load(open(os.path.join(ROOT, "data", "explore_pass12768_eqrate.json")))
SCALAR = {"L L e^c nu^c", "L Q d^c nu^c", "L nu^c ~Q ~u^c", "Q u^c ~L ~nu^c", "~L ~L ~e^c ~nu^c", "~L ~Q ~d^c ~nu^c"}


def test_electroweak_twist_selects_scalar_operators():
    k = R["twist_origin"]["kscan"]
    for w in ("w4", "w5"):
        assert set(k[w]["allowed_contents"]) == SCALAR and k[w]["triorthogonality_violations"] == 0
    for w in ("w1", "w2", "w3"):
        assert "d^c d^c nu^c u^c" in k[w]["allowed_contents"]          # colour twist admits B violation
        assert "d^c nu^c ~e^c ~u^c" in k[w]["allowed_contents"]        # and O_duNe


def test_d_parity():
    t = R["twist_origin"]
    assert t["rule_D_parity_invariant"] and set(t["code_operator_images"].values()) == SCALAR


def test_reconstruction_robust_to_random_tiles():
    h = R["holography_tiles"]
    assert all(r["recoverable_starts"] == h["boundary"] for r in h["random"])
    import statistics
    assert statistics.mean(r["threshold_mean"] for r in h["random"]) > statistics.mean(h["perfect"]["thresholds"])


def test_portal_boundary_scale():
    rows = {(r["boundary"], r["kappa_boundary"]): r for r in R["portal_bc"]["rows"]}
    assert rows[("M_Pl", 0.0)]["shift"] > 0.017 > rows[("M_GUT", 0.0)]["shift"] > 0
    assert all(r["shift"] > 0 for r in rows.values())                  # portals only raise the floor


def test_clock_reproduces_reference_and_costs():
    c = R["clock_gate"]["cases"]
    assert abs(float(c["bare qutrit (W33 reference)"]["infidelity"]["129"]) - (1 - 0.9992295804)) < 1e-8
    assert abs(c["SM code, Q = sum n_j"]["var_delta"] - 20) < 1e-9


def test_equal_rate_energy_niche():
    sw = Q["switching_energy_per_bit"]
    assert sw["no-jump 9b8s"] < sw["PAM3 3b2s"] < sw["NRZ"]
