import json, os, sys
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13115_beginning as B, toe_pass13115_parts as P, toe_pass13115_soup as S
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13115_{n}.json")))


def test_dimension_count_behind_the_theorem():
    # isometries D x 2 with |V_i1| = |V_i2| in every row: tangent space has codimension D-1 in the Stiefel manifold
    rng = np.random.default_rng(3)
    for d in (4, 8, 16):
        r = np.sqrt(np.repeat(rng.dirichlet(np.ones(d // 2)), 2) / 2); th = rng.uniform(0, 6.28, d // 2); t = np.stack([th, th + np.pi], 1).ravel()   # sum r^2 e^{it} = 0
        V = np.stack([r * np.exp(1j * rng.uniform(0, 6.28, d)), r + 0j], 1); V[:, 1] = V[:, 0] * np.exp(1j * t); assert np.allclose(V.conj().T @ V, np.eye(2))
        rows = []
        for i in range(d):
            for c in range(2):
                for u in (1, 1j):
                    X = np.zeros((d, 2), complex); X[i, c] = u; g = X.conj().T @ V + V.conj().T @ X
                    rows.append([g[0, 0].real, g[1, 1].real, g[0, 1].real, g[0, 1].imag, *(2 * (V[:, 0].conj() * X[:, 0] - V[:, 1].conj() * X[:, 1]).real)])
        J = np.array(rows); assert np.linalg.matrix_rank(J, 1e-9) - np.linalg.matrix_rank(J[:, :4], 1e-9) == d - 1


def test_one_beginning():
    d = D("beginning"); assert all(r["other_beginnings"] == 0 for r in d["twins"] if r["N"] >= 3) and any(r["other_beginnings"] > 5 for r in d["twins"] if r["N"] == 2)
    assert all(r["found_product_state"] == r["of_these_the_original"] for r in d["clocks"]) and sum(r["found_product_state"] for r in d["clocks"]) > 100
    r = B.twins((3, "haar", 0, 20)); assert r["other_beginnings"] == 0


def test_parts_rank_and_gradient():
    assert all(r["rank"] == r["unknowns_modulo_rotations"] for r in D("parts")["rank"] if r["N"] >= 5)
    G = P.gens(3); x = np.random.default_rng(1).normal(size=len(G) + 6); J = P.lists(x, G, 3, True); e = np.zeros(len(x)); e[7] = 1e-6
    assert np.allclose((P.lists(x + e, G, 3) - P.lists(x - e, G, 3)) / 2e-6, J[:, 7], atol=1e-5)


def test_blankness_plus_records_is_constant():
    d = D("balance"); assert all(v["drift"] < 1e-9 for k, v in d.items() if k.startswith("reversible")); q = d["six qubits"]; assert abs(q["blank_at_beginning"] - 6) < 1e-6


def test_soup_reversible_and_copying():
    rng = np.random.default_rng(5)
    for _ in range(300):
        t = rng.integers(0, 16, 32); h = rng.integers(0, 32, 2); a, b = t.copy(), h.copy(); S.run(t, h, True); S.run(t, h, True, -1); assert (t == a).all() and (h == b).all()
    assert S.fertile(S.ANC, True) == 32 and all(r["replicators"] == 0 for r in D("soup")["runs"] if r["reversible"] and r["supply"] == 0)
