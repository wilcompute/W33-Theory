import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
def load(n): return json.load(open(os.path.join(ROOT, "data", f"toe_pass13006_{n}.json")))
def test_shared_seesaw_fit_recomputed():
    import toe_pass13006_shared2 as S
    S.G.INV[:] = [1, 1]; x = np.array(load("seesaw_zero")["full"][0][1]); assert (S.fq(x, S.target(0)) ** 2).sum() < .05
    Hu, Hd, D, a = S.build(x); assert np.allclose(Hu, Hu.conj().T) and np.allclose(Hd, Hd.conj().T) and abs(np.linalg.det(Hd).imag) < 1e-9 * abs(np.linalg.det(Hd))
def test_all_parameters_needed(): assert all(v[0][0] > 1000 for k, v in load("seesaw_zero").items() if k != "full")
def test_control(): c = {**load("seesaw_control"), **load("seesaw_control21")}; v = sorted(r["chi2"] for r in c.values()); assert len(v) == 60 and v[0] > 1 and v[1] > 7
def test_leptons_fail(): assert min(r[0] for r in load("shared_lepton")) > 1000 and load("shared_nu")[0][0] > 100
def test_textures(): f = load("texture_0_2")["fits"]; g = sorted(r[2] for r in f if r[1] == 2); assert g[0] < 1.1 and g[2] < 5 < 14 < g[3] and all(r[2] > 100 for r in f if r[1] >= 3)
def test_search_control(): assert load("interference")["search"]["p_best"] > .1
