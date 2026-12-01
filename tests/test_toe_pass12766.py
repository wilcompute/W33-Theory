"""Pass 12766."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = json.load(open(os.path.join(ROOT, "data", "explore_pass12766_round.json")))


def test_no_vector_operator():
    t = R["scalar_vs_vector"]["targets"]["O_duNe (vector)"]
    assert t["direct"] == 0 and t["conjugate"] == 0


def test_coupled_code_is_tensor_product():
    c = R["coupled_code_structure"]
    assert c["tensor_span_equal"] and c["rank"] == 11 and c["C32_min_distance"] == 2
    assert min(int(k) for k in c["weight_enumerator_coupled"] if int(k) > 0) == 14


def test_link_goodput_ordering():
    rows = R["link_fec"]["rows"]
    sl = [r for r in rows if not r["dfe"] and r["sigma"] == 0.04][0]
    assert sl["nojump"]["goodput_t4"] > sl["nrz"]["goodput_t4"] > sl["pam3"]["goodput_t4"]
    df = [r for r in rows if r["dfe"] and r["sigma"] == 0.04][0]
    assert df["pam3"]["goodput_t4"] > df["nojump"]["goodput_t4"]
