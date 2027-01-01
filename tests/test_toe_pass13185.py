"""Pass 13185: the quark nine wins above the no-merging threshold; one ten-state field; growth from the circle; axion window."""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13181_force as F
import toe_pass13185_grow as G
import toe_pass13185_ten as T
import toe_pass13185_win as W
J = lambda n: json.loads((R / "data" / f"toe_pass13185_{n}.json").read_text())
def test_exchange_of_two_carriers():
    _, H = F.W_matrix(); r = np.random.default_rng(3); u = lambda: (lambda v: v / np.linalg.norm(v))(r.normal(size=27) + 1j * r.normal(size=27)); x, y = u(), u(); e = sum((x.conj() @ h @ x).real * (y.conj() @ h @ y).real for h in H); j = (abs(np.einsum("ijk,i,j->k", W.L.d, x, y)) ** 2).sum(); assert abs(e - (1 / 6 + abs(np.vdot(x, y)) ** 2 / 2 - j / 2)) < 1e-12
def test_threshold():
    s = J("win")["scan"]; assert all(s[k]["cheapest"] == "quarks" for k in ("0.55", "0.75", "1.0", "2.0", "5.0")) and all("unstable" in s[k]["cheapest"] for k in ("0.0", "0.25", "0.45")); e = s["0.5"]["energy"]; assert abs(e["quarks"] - e["antiquarks"]) < 1e-12 < e["leptons"]; assert set(J("win")["other_strengths"].values()) == {"quarks"}
def test_anomaly(): # cubic index from weights
    for p, q in ((3, 0), (2, 0), (1, 1), (2, 1)): assert T.anomaly(p, q) == -T.anomaly(q, p)
    w = np.array([1, 1, -2]); t3 = sum((w[a] + w[b] + w[c]) ** 3 for a in range(3) for b in range(a, 3) for c in range(b, 3)); assert t3 / (w ** 3).sum() == 27 == T.anomaly(3, 0)
def test_ten(): o = J("ten"); assert o["smallest_complete"]["reps"] == [[0, 3]] and o["ten_rank"] == 7 and o["ten_rank_two_family_fields"] == 10 and o["leftover_charges"] == dict(without=4, with_family_force=6) and o["extra_neutrino_kinds_if_hot"] > 3
def test_growth():
    o = J("grow"); assert abs(G.v(0)) < 1e-12 and abs(G.dv(0)) < 1e-12 < G.d2(0) and abs(G.dv(G.top)) < 1e-9 and G.d2(G.top) < 0; h = 1e-5; assert abs((G.dv(1 + h) - G.dv(1 - h)) / 2 / h / G.d2(1.) - 1) < 1e-6; r = [z["folds_of_growth"] for z in o["runs"]]; assert r == sorted(r) and r[2] < o["folds_needed_for_magnetic_charges"] < 21 and o["H_GeV"] > o["H_allowed_GeV"] and o["eta"] < -1
    assert abs((G.folds(1e-7)["folds_of_growth"] - G.folds(1e-6)["folds_of_growth"]) * o["growth_rate_of_shift"] / np.log(10) - 1) < .02
def test_axion(): assert all(r["H_max_GeV"] < 1e9 for r in J("axion")["rows"])
