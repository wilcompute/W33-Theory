import json, os, sys
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13116_local as A, toe_pass13116_weights as W, toe_pass13116_budget as B, toe_pass13116_second as S, toe_pass13116_task as T
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13116_{n}.json")))
K = "(1, 2, 3, 4, 5, 6)"


def test_local_certificate_on_a_fresh_law():
    p = 30029; rng = np.random.default_rng(77); H, s, op = A.ham(3, [(0, 1), (1, 2)], rng, p); pt = [rng.integers(1, p, 2).astype(object) for _ in range(6)]
    assert A.fibre(3, H, pt[:3], pt[3:], (1, 2, 3, 4, 5, 6), p)[2] == 1 and [A.arrows(3, H, s, op, k, p) for k in range(3)] == [3, 3, 3]


def test_local_stored_and_controls():
    d = D("local"); assert len(d["runs"]) == 4 and all(r["fibre"][K][2] == 1 and r["arrow_rank"] == [3] * 3 for r in d["runs"])
    assert d["control_real_law"][K][2] == 2 and all(v[2] > 1 for v in d["control_two_sites"].values())


def test_rank_kernel_against_sympy():
    from sympy import GF
    from sympy.polys.matrices import DomainMatrix
    rng = np.random.default_rng(4); M = rng.integers(0, 101, (12, 5)) @ rng.integers(0, 101, (5, 14)) % 101
    assert A.rank(M.astype(np.int64), 101) == DomainMatrix([[GF(101)(int(v)) for v in r] for r in M], M.shape, GF(101)).rank() == 5


def test_weights_and_attach():
    e = W.attach(); assert e[2] < e[1] / 5 < e[0] / 25; q = D("weights")["nearest"]
    assert all(r["distance"] < 1e-8 if r["list"] == "beginning" else r["distance"] > 0.05 for r in q)


def test_counter_reuses_one_register():
    a, b = B.machine(300, False), B.machine(300, True); assert a["registers_used"] == 301 and b["registers_used"] == 1 and a["returned_exactly"] and b["returned_exactly"] and b["moved"]
    c = B.cosmic(); lam = 3 / c["horizon_radius_m"]**2; assert abs(c["waste_allowed_per_update"] / (lam * 1.616e-35**2 / 4) - 1) < 1e-9; assert abs(B.lost(2) - .5) < 1e-12


def test_second_universe():
    d = D("second"); four = [r for r in d if r["N"] >= 4]; assert all(r["other_universes"] == 0 and r["exact"] == r["exact_and_same_universe"] for r in four) and sum(r["exact"] for r in four) > 500
    r = next(r for r in d if r["N"] == 3 and r["with_weights"] and r["others"]); N, G = 3, S.gens(3); rng = np.random.default_rng([3, r["seed"]]); x0 = np.concatenate([rng.normal(size=8), rng.uniform(0, 1.5, 6)]); v = np.array(r["others"][0]["v"])
    assert abs(S.lists(v, G, 3, True) - S.lists(x0, G, 3, True)).max() < 1e-8        # same list
    assert min(abs(q - S.invariants(x0, 3, True)[0]).max() for q in S.invariants(v, 3, True)) > 1e-3      # different law


def test_task_soup():
    d = D("task")["runs"]; rev = [r for r in d if r["reversible"]]; irr = [r for r in d if not r["reversible"]]; assert len(rev) == 5 and len(irr) == 3
    assert all(r["task"]["copier_mean_level"][-1] > 3.5 and r["control"]["copier_mean_level"][-1] < 0.6 and abs(r["task"]["mean_blank_supply"] - r["control"]["mean_blank_supply"]) < 1e-9 and r["task"]["winner_level"] == 5 for r in rev)
    assert all(r["task"]["copier_mean_level"][-1] < 0.6 for r in irr)
    assert T.level(np.array([11, 11, 11, 12, 12, 13] + [0] * 10)) == 5 and T.level(T.ANC) == 0
