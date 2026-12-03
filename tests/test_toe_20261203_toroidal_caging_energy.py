import importlib.util
from pathlib import Path

p = Path(__file__).resolve().parents[1] / "analysis" / "toe_20261203_toroidal_caging_energy.py"
spec = importlib.util.spec_from_file_location("caging", p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def test_exact_small_defects():
    assert m.scan(3, [3,4,5,6]) == {3:0,4:3,5:3,6:0}
    assert m.scan(4, [3,4,5,6]) == {3:3,4:6,5:5,6:6}

def test_flat_gauge_sector():
    assert m.brute_flux(3,3) == m.flux_zero_counts(3,3)
    assert m.brute_flux(3,4) == m.flux_zero_counts(3,4)
    assert m.flux_zero_counts(4,6)["1,0"] == 3
    assert m.flux_zero_counts(4,6)["2,0"] == 3
    assert m.flux_zero_counts(4,6)["0,0"] == 0
