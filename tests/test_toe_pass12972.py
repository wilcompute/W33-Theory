"""Pass 12972 (Claude track): box-3 search, control, block-sum theorem."""
import json, os, itertools
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def test_box3_search_and_control():
    d = json.load(open(os.path.join(ROOT, "data", "toe_pass12972_box3.json")))
    assert d["n_net_SM"] == 0 and d["n_clean_SM"] == 0 and d["n_weight_sets"] > 2_000_000
    assert d["control_relaxed_box2_count"] == 24 and d["relaxed_box3_count"] >= 24

def test_block_sum_theorem():
    k = (-2, -2, -2, 1, 1, 4)
    blocks = {-2: (0, 1, 2), 1: (3, 4), 4: (5,)}
    target = {b: len(ix) for b, ix in blocks.items()}  # block totals of (1,...,1): 3,2,1
    for S in itertools.combinations(range(6), 3):
        if sum(k[i] for i in S) != 0: continue
        got = {b: 2 * sum(1 for i in S if i in ix) for b, ix in blocks.items()}
        assert got != target  # equal-Y singlets preserve block totals -> no neutral D D x singlets operator
