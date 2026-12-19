"""Pass 12996: axion coefficients, flux vacua, size relation."""
import json, os
from fractions import Fraction as Fr
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass12996_{n}.json")))
def test_E_over_N_by_hand():
    """em coefficient: (3 (1/6)^2 + e (1/2)^2)/2 from B-L, (3+e)/12 (T_L^2 + T_R^2) from SU(2)s; colour 1/2"""
    d = D("axion")
    for e, n in ((1, "lepton_triplet"), (-1, "lepton_antitriplet")): em = (3 * Fr(1, 36) + e * Fr(1, 4)) / 2 + Fr(3 + e, 12) * Fr(1, 2); assert Fr(d[n]["E_over_N"]) == 2 * em / Fr(1, 2); assert d[n]["stueckelberg"] != "0"
def test_flux_bound():
    """V = y^2 (L - y + n^2 y^2): stationary points 2L - 3y + 4 n^2 y^2 = 0 are real iff n^2 <= 9/(32 L); flat at n0 iff L = 1/(4 n0^2)"""
    L = 1 / (4 * 25); assert abs(9 / (32 * L) - 9 / 8 * 25) < 1e-12; y = np.linspace(1e-6, 1, 200001)
    for n, ok in ((3, True), (5, True), (7, False)): V = y ** 2 * (L - y + n * n * y ** 2); i = np.argmin(V[1:-1]) + 1; assert (V[i] < V[i - 1] and V[i] < V[i + 1] and V[i] < 1e-9 and i > 1) == ok
def test_triality_of_proton_operators():
    for e in (1, -1): assert (1 + 1 + 1 + e) % 3 != 0 and 3 + e != 0
def test_size_relation_is_only_a_hint():
    s = D("sizes"); assert s["fits_12"][0][1] == [2, -1] and s["fits_12"][0][0] > 12.6 and s["fits_4"][0][0] > 12.6 and s["control"]["p"] > .01 and s["ratios_12"]["signs"] == [1, -1, 1]
