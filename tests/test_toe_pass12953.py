"""Pass 12953 (Claude track)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12953_round.json")))


def test_rank2_half_hierarchy():
    assert all(v["P_all7"] == 0 and v["median_r_ct"] > 0.1 for v in D["magnetic_rank2"].values())
    assert 0 < D["magnetic_rank2_plus_block_hierarchy"]["P"] < 0.05


def test_h27_robust_failure():
    assert D["H27_fit_hard"]["starts"] == 600 and D["H27_fit_hard"]["max_abs_log10_residual"] > 0.5


def test_joint_status_file():
    assert os.path.exists(os.path.join(ROOT, "analysis", "CROSS_TRACK_JOINT_STATUS.md"))
