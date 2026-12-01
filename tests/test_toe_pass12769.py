"""Pass 12769."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12769_round.json")))


def test_sm_vertex_K_over_J_is_pure_number():
    g = R["sm_vertex_gauge"]
    assert g["K_over_J_values"] == [3.375, 4.083333, 5.28125]
    assert len(g["models"]) == 25


def test_octahedron_crossover_vs_transition():
    o = R["sm_vertex_gauge"]["octahedron"]
    assert o["SM code"]["chi_F_peak"] < o["Golay g/D=0.2"]["chi_F_peak"] < o["Golay g/D=0.1"]["chi_F_peak"]
    assert o["SM code"]["rows"][-1]["link"] > 10 * o["Golay g/D=0.1"]["rows"][-1]["link"]      # Higgs-like link order survives strong field


def test_e6_overlaps_and_window():
    e = R["e6_portal"]
    ov = {}
    for k, v in e["overlap_78_channel"].items():
        ov[round(float(k), 3)] = ov.get(round(float(k), 3), 0) + v
    assert set(ov) == {-0.833, 1.167} and sum(ov.values()) == 18
    assert e["window"]["one_sigma_kappa_GUT"] == [0.0, 0.04]


def test_flipped_embedding_selects_smeft_scalars():
    f = R["embeddings"]["results"]["flipped SU(5) x U(1)"]
    assert f["logical_label"] == "e^c"
    for w in ("w4", "w5"):
        assert set(f["kscan"][w]) == {"L L e^c nu^c", "~L ~L ~e^c ~nu^c", "Q d^c ~L ~e^c", "L e^c ~Q ~d^c", "~L ~Q ~e^c ~u^c", "L Q e^c u^c"}
    for w in ("w1", "w2", "w3"):
        assert "d^c e^c u^c u^c" in f["kscan"][w]                                             # colour twist admits O_duu (B violating)


def test_chiplet_optimum_present():
    b = R["chiplet_optimum"]["best"]
    assert b["clean D2D @ 1e-12"] is not None


def test_reconstruction_cost_maps():
    c = R["reconstruction_cost"]
    assert c["perfect"]["NB"] == 55 and all(k.startswith("random") or k == "perfect" for k in c)
