import json, math, os, sys
import numpy as np, pytest
R = os.path.join(os.path.dirname(__file__), ".."); FC = os.path.join(R, "research", "flavour_check"); sys.path[:0] = [os.path.join(R, "analysis"), os.path.join(R, "papers", "toe"), FC]
import toe_pass13105_ideas as I
def test_solver():
    """running reaches v' and does not depend on the tolerance"""
    import u_only as U
    o = min(json.load(open(os.path.join(FC, "u_only.json"))), key=lambda q: q[0])[1]; solve, seen = U.solve_ivp, []
    def tight(f, t, y, **k): k.update(rtol=1e-9, atol=k["atol"] * 1e-2); s = solve(f, t, y, **k); seen.append((s.success, s.t[-1] == t[1])); return s
    r = U.residuals(np.array(o["p"]), o["xu"], o["sp"]); U.solve_ivp = tight
    try: q = U.residuals(np.array(o["p"]), o["xu"], o["sp"])
    finally: U.solve_ivp = solve
    assert np.abs(r - q).max() < .01 and all(a and b for a, b in seen)
def test_failure_raises():
    import types, u_only as U
    with pytest.raises(RuntimeError): U.ok(types.SimpleNamespace(success=False, message="x"))
def test_powers(): assert all(set(map(str, I.powers(n))) <= {"0", "1/2"} for n in range(2, 10))
def test_anomalies(): assert all(v == 0 for g in I.anomalies().values() for v in g.values())
def test_separation(): e = I.entries(); assert e["U12"][0] < 1e-6 and e["U33"][1] == "S3" and "phi*phi" in e["D11"][1]
def test_relations(): assert I.relations(n=200)["hits"] == 0
def test_ledger():
    import build; assert build.check() == []
