"""Pass 12762."""
import json, math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12762_round.json")))


def test_two_sided_monotone():
    t = R["two_sided"]["rows"]["1740.0"]["table"]
    ks = [r["kappa_central"] for r in t if not math.isnan(r["kappa_central"])]
    assert all(a <= b for a, b in zip(ks, ks[1:])) and t[0]["kappa_central"] == 0.0


def test_qutrit_pipeline_beats_qubit():
    rows = {(r["delta0"], r["target"]): r for r in R["distillation_pipelines"]["rows"]}
    assert rows[(0.3, 1e-10)]["qutrit"] is not None and rows[(0.3, 1e-10)]["qubit"] is None
    assert rows[(0.03, 1e-10)]["qutrit_cost_per_bit"] < rows[(0.03, 1e-10)]["qubit_cost_per_bit"] / 10
    assert rows[(0.001, 1e-10)]["qutrit_cost_per_bit"] < rows[(0.001, 1e-10)]["qubit_cost_per_bit"]


def test_anomaly_identity():
    a = R["anomaly_code"]
    assert a["n_weights"] == 16 and a["max_abs_cubic_sum_16"] == 0 and a["cubic_sums_15"] == [-1]


def test_synthesis_counts():
    s = R["synthesis"]["rows"]
    assert s["nojump_pam3_enc"]["cells"] and s["nojump_pam3_enc"]["cells"] < 60 and s["nojump_pam3_enc9"]["cells"] > s["nojump_pam3_enc"]["cells"]


def test_frontier():
    f = R["frontier12"]
    assert f["golay"]["transversal"] == 24 and f["golay"]["perfect_frac"] > f["best_random_perfect_frac"]
    assert set(f["random_transversal_hist"]) == {"2"}
