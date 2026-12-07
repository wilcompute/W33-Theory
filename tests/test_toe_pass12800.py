"""Pass 12800."""
import json, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
L = lambda n: json.load(open(os.path.join(ROOT, "data", n)))


def test_su2_quantum_link_defect_and_induced_coupling():
    for r in L("explore_pass12800_su2.json")["rows"]:
        n = r["n"]
        assert r["dim"] == r["dim_formula"] and r["C2_SO5"] == [float(n * (n + 3))]
        assert np.allclose(r["defect"], r["defect_pred"])
        assert abs(r["alpha_s"] - 2 / (np.pi * np.sqrt(n * (n + 3)))) < 1e-12


def test_hilltop_dark_energy_thawing_line():
    rows = [r for r in L("explore_pass12800_hilltop_de.json")["rows"] if "w0" in r and r["w0"] > -0.99 and r["m_over_H0"] < 10]   # exclude overshooting/oscillating fields
    assert len(rows) >= 6
    for r in rows: assert r["wa"] < 0 and -2.2 < r["wa"] / (1 + r["w0"]) < -1.3                 # thawing line wa ~ -(1.5-2)(1 + w0)
    assert min(r["chi2_desi"] for r in rows) > 5                                            # cannot reach DESI central (phantom crossing)
    assert all(abs(r["ln_Mp4_over_L4"] - 277.2) < 1.0 for r in rows if r["m_over_H0"] < 10)
