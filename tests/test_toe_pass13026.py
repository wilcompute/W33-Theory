"""Pass 13026: covering projector, nine hexagons, Csaszar Fano planes, localized partners no-go."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(p): return json.load(open(os.path.join(ROOT, p)))
def test_cover():
    d = load("data/toe_pass13026_cover.json")
    assert all(abs(r["K"] - 3) < 1e-9 and r["fit_residual"] < 1e-12 for r in d["a1=0.5 at=0.5"])
    assert all(abs(r["K"] + 1) < 1e-9 for k in ("a1=0 at=0", "a1=0 at=0.5", "a1=0.5 at=0") for r in d[k])
def test_maps():
    d = load("data/toe_pass13026_maps.json")
    assert d["nine_hexagons"]["adjacent_pairs"] == 27 and d["nine_hexagons"]["nonadjacent_are_fixed_direction_cosets"]
    assert d["csaszar_fano"]["up_is_fano"] and d["csaszar_fano"]["down_is_fano"] and d["csaszar_fano"]["distinct"]
def test_partners_nogo():
    d = load("data/toe_pass13026_halfperiods.json")
    assert d["three nonzero half periods | (0.5,0.5)"]["rank"] == 2 and d["rotation fixed points | (0.5,0.5)"]["rank"] == 2
    assert min(v["deviation"] for v in d.values()) > 0.1
