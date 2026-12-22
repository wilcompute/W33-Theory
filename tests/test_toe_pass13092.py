import json, math, os, pathlib, sys
FC = pathlib.Path(__file__).resolve().parents[1] / "research/flavour_check"


def test_equal_steps_fit():
    R = {r["xu"]: r for r in json.load(open(FC / "shape_scan.json"))}
    r = R[0.485]
    assert abs(r["step2"] / r["step1"] - 1) < 0.005 and r["chi2"] < 3
    assert abs(math.exp(R[0.55]["lnI"]) - 1.189) < 0.005
    sys.path.insert(0, str(FC)); old = os.getcwd(); os.chdir(FC)
    try:
        import independent as I
        assert abs(float((I.residuals(r["p"], 0.485, 1) ** 2).sum()) - r["chi2"]) < 0.02
    finally:
        os.chdir(old)
