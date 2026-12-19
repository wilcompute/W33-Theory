"""Pass 12990: swapped orders fail; about 5% non-universality repairs quark mixing."""
import json, os
r = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "toe_pass12990_swap.json"), encoding="utf-8"))

def test_swaps_fail(): assert len([k for k in r if k.startswith("order")]) == 5 and all(r[k][0] > .3 for k in r if k.startswith("order"))
def test_small_corrections_suffice(): n = r["nonuniversal"]; assert n["largest_correction"] < .07 and abs(n["sin_delta"] - .91) < .05 and all(abs(a / b - 1) < .05 for a, b in zip(n["Vus_Vcb_Vub_Vtd"], (.225, .0435, .0039, .0092)))
