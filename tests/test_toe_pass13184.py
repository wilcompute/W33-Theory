"""Pass 13184: families at a point, which nine stays light, tension, typical start."""
import json, pathlib, sys
import numpy as np
R = pathlib.Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "analysis"))
import toe_pass13184_scalar as S
import toe_pass13184_tension as C
import toe_pass13184_tie as T
J = lambda n: json.loads((R / "data" / f"toe_pass13184_{n}.json").read_text())
def test_propagator(): assert J("tie")["propagator_error"] < 1e-4 and J("tie")["ranks"] == [[4, 0, 0], [0, 0, 3], [0, 3, 0]]
def test_labels(): assert S.who() == dict(left_index=[2], right_index=[1])
def test_cost_matrix_is_cubic():
    r = np.random.default_rng(1); x, y = (r.normal(size=27) + 1j * r.normal(size=27) for _ in range(2)); D = np.einsum("ijk,k->ij", S.L.d, y); assert abs((x.conj() @ D.conj().T @ D @ x).real / (abs(np.einsum("ijk,i,j->k", S.L.d, x, y)) ** 2).sum() - 1) < 1e-12
def test_fermions_prefer_leptons(): assert all(e["leptons"] < 0 < e["quarks"] and abs(e["quarks"] / e["antiquarks"] - 1) < 1e-6 for e in J("tie")["energy"].values())
def test_scalars_prefer_quarks():
    o = J("scalar"); assert all(min(e, key=e.get) == "quarks" and e["leptons"] > 0 for e in o["two heights, left state"]["energy"].values()); assert all(min(e, key=e.get) == "antiquarks" for e in o["two heights, mirror state"]["energy"].values()); assert all(abs(e["quarks"] - e["antiquarks"]) < 1e-12 for e in o["one height"]["energy"].values())
def test_grid():
    e = S.costs([((2, 2), .7), ((2, 1), .3)]); a = S.energy(e, 1, 3.); p = T.P; T.P = np.linspace(1e-5, 9, 20001); b = S.energy(e, 1, 3.); T.P = p; assert abs(a / b - 1) < 1e-3
def test_space(): o = J("space"); assert o["anomaly_families"] == [0, 0, 0, 27] and o["anomaly_with_neutral"] == [0] * 4 and o["meets"]["quarks"]["smallest_mismatch"] < .1 and min(o["meets"][k]["smallest_mismatch"] for k in ("leptons", "antiquarks")) > 7
def test_tension():
    c = C.C(12, 8, 32); assert c > 0 > C.C(12, 8, 28); rho, t = 2 * c / np.pi, -5 * c; V = lambda r: c / r ** 4 + 2 * np.pi * r * rho + t; assert abs(V(1.)) < 1e-15 and abs(V(1.001) - V(.999)) / .002 < 1e-5 * c * 1e3 and V(1.01) > 0 < V(.99)
def test_typical(): o = J("typical"); assert o["lowest_of_4000"] > o["lowest"] + 1 and 1e15 < o["temperature_GeV"] < o["height_GeV"]
