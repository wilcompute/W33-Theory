"""Pass 12963 (Claude track): flag-manifold flux index constraint and schedule file."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_flag_flux_index():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12963_flag_flux.json")))
    assert d["cyclic_root_indices"] == [-1, -1, -1]
    assert d["y_coefficients"][1:3] == ["0", "0"]
    assert len(d["solutions_at_SM_hypercharges"]) == 3

def test_root_orthogonal_lines_by_hand():
    # (lam, beta) with Cartan matrix [[2,-1],[-1,2]]; flux lines must be orthogonal to a positive root
    ip = lambda a, b: 2 * a[0] * b[0] - a[0] * b[1] - a[1] * b[0] + 2 * a[1] * b[1]
    roots = [(1, 0), (0, 1), (1, 1)]
    for mu in [(-1, 1), (1, 2), (2, 1)]:
        assert any(ip(mu, b) == 0 for b in roots)

def test_schedule_exists():
    assert os.path.exists(os.path.join(ROOT, "analysis", "LEDGER_DECISION_SCHEDULE.md"))
