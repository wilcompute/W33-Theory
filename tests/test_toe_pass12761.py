"""Pass 12761."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12761_round.json")))


def test_msd_costs():
    row = R["msd"]["rows"]["0.001->1e-10"]
    assert row["qutrit_raw_per_bit"] > 1e3 * row["qubit_raw_per_bit"]


def test_encoder_verified():
    e = R["encoder"]
    assert e["valid_blocks"] == 17 and len(e["lut"]) == 16 and e["no_full_swing"]
    assert all(w[-1] == 1 for w in e["lut"])
    assert os.path.exists(os.path.join(ROOT, e["verilog"]))


def test_edge_inflation_c():
    e = R["edge_inflation"]
    assert abs(e["c"] - e["JZE_edge_dimer"]) < 2.5 * e["c_err"]


def test_golay_tiles():
    g = R["golay_tiles"]
    assert g["extended_selfdual"] and g["tile_6cut_entropies"]["min"] < 6
    assert all(v["transversal"] == 24 for v in g["chains"].values())


def test_w33_raises_floor():
    rows = R["w33_floor"]["rows"]
    assert all(r["shift"] > 0 for r in rows)
    s = sorted([r for r in rows if r["M_VL"] == 1740.0], key=lambda r: r["kappa"])
    assert all(a["shift"] < b["shift"] for a, b in zip(s, s[1:]))
