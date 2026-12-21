"""Pass 13036: half periods are the unique rotation-invariant order-4 group; Pauli twirl K on the flux-2 qubit; orbit sum rule."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_pass13036():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass13036.json")))
    inv = d["invariant_subgroups"]
    assert inv["4"]["rotation_invariant"] == 1 and inv["2"]["rotation_invariant"] == 0 and inv["7"]["rotation_invariant"] == 2
    f = d["flux2"]
    assert f["anticommutator"] < 1e-10 and max(f["rotation_cycles"].values()) < 1e-10
    assert [round(x) for x in f["K_spectrum"]] == [-1, -1, -1, 3] and abs(f["K_Bell_eigen"] - 3) < 1e-9 and f["K_commutes_with_rotation"] < 1e-10
    assert sorted(round(x) for x in f["rotation_on_triplet_phases_in_units_2pi_over_3"]) == [-1, 0, 1]
    assert all(abs(r + 15 / 16) < 1e-6 for r in d["three_character_orbit"]["ratio_to_periodic"])
    assert d["kk_first_level"]["count"] == 6 and sorted(d["kk_first_level"]["classes_mod2"].values()) == [2, 2, 2]
    assert d["pauli_pair_su2"]["doublet_commutator"].startswith("(-1")
    snap = json.load(open(os.path.join(ROOT, "data", "toe_pass13036_control_snapshot.json")))
    b = [v["best"][0][0] for v in snap.values()]
    assert len(b) == 784 and sum(x < 0.9758319546964834 for x in b) == 53
