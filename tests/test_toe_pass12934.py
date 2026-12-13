"""Pass 12934 (Claude track): gauged U(1)' soft-broken axion."""
import json, os, sys
from fractions import Fraction as Fr

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12934_u1prime_axion.json")))
E = json.load(open(os.path.join(ROOT, "data", "toe_pass12934_extras.json")))


def anomalies(A, B, xs, ys):  # independent re-implementation
    tot = dict(SU3=Fr(0), SU2=Fr(0), Y2=Fr(0), U2Y=Fr(0), U3=Fr(0), grav=Fr(0))
    reps = [(3, 1, Fr(-1, 3)), (1, 2, Fr(1, 2))]
    def five(qq, s):
        for c, w, Y in reps:
            n = c * w; Yc = s * Y
            tot["SU3"] += (Fr(1, 2) * w * qq if c == 3 else 0); tot["SU2"] += (Fr(1, 2) * c * qq if w == 2 else 0)
            tot["Y2"] += n * Yc * Yc * qq; tot["U2Y"] += n * Yc * qq * qq; tot["U3"] += n * qq ** 3; tot["grav"] += n * qq
    for x in xs: five(Fr(x), 1); five(Fr(-A - x), -1)
    for y in ys: five(Fr(y), 1); five(Fr(B - y), -1)
    for qq in (A, -B, B - A): tot["U3"] += Fr(qq) ** 3; tot["grav"] += Fr(qq)
    return tot


def test_solutions_anomaly_free():
    for s in D["solutions"]:
        A, B = s["k"] * s["a"], s["k"] * s["b"]
        assert all(v == 0 for v in anomalies(A, B, s["x"], s["y"]).values())


def test_viable_band():
    g = D["perturbative_quality_ok"]
    assert len(g) >= 10 and min(x["N_DW"] for x in g) >= 11
    ma = [x["m_a_ueV"] for x in g]
    assert 30 < min(ma) < 60 and 500 < max(ma) < 700


def test_extras():
    assert E["stop_mixing"]["0.5"]["M_SS_over_mu0"] > 0.6 and E["stop_mixing"]["2.0"]["M_SS_over_mu0"] < 0.05
    b = E["prescription_BF_by_dataset"]
    assert b["Planck PR4 (no DESI)"] < 1 < b["CMB-SPA (no DESI)"] < 10 < b["CMB-SPA + DESI"]
