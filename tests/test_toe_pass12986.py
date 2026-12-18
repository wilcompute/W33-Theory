"""Pass 12986: potential, powers, neutrinos, next-order theta, universal mass, exact structure."""
import json, os
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data"); J = lambda n: json.load(open(os.path.join(D, f"toe_pass12986_{n}.json"), encoding="utf-8"))

def test_potential_prefers_special_directions():
    r = J("round"); p = r["potential"]; assert p["orthogonal_pairs"] + p["parallel_pairs"] > .65 and p["generic_mixed"] < .25
    w = r["powers"]; assert w["random directions, k=3"]["relative_to_null"] > .3 and w["random directions, k=1"]["relative_to_null"] < .06 and w["potential directions, k=3"]["relative_to_null"] < .1

def test_neutrinos_with_own_vectors():
    n = J("round")["neutrinos"]["own random vectors, rank 2"]; assert n["hits"] > 1000 and n["P"] > 4 * 1.85e-4 and .055 < n["sum_mnu_eV"][1] < .062

def test_next_order_is_not_negligible():
    t = J("round")["next_order"]["total, x_d = 0.08"]; assert 1e-26 < t["dn"][1] < 1e-24 and t["allowed"] < .3

def test_universal_mass_must_be_small():
    u = J("round")["universal_mass"]; assert u["r_u=0.006, r_d=0.006"]["P"] == 0 and u["r_u=1e-05, r_d=0.01"]["relative_to_null"] > .1

def test_exact_structure():
    s = J("structure"); t = s["two_loop_chains"]; assert s["alternating_irreducible"] == {"up": 0, "down": 0}
    assert {k for k, v in t.items() if v["one_particle_irreducible"]} == {"up: UUU", "up: UDD", "up: DDU", "down: DDD", "down: UUD", "down: DUU"}      # the diagrams of arXiv:2610.39697
    assert s["jarlskog_real_multiplets"] < 1e-12 < 1e-3 < s["jarlskog_with_adjoint_vev"] and s["sphere_flux_3"] == dict(families=3, spin=1.0, real_representation=True)
