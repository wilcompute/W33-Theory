import json, os, sys, subprocess
import numpy as np
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13117_race as R, toe_pass13117_soft as S, toe_pass13117_collide as C, toe_pass13117_parts as P
D = lambda n: json.load(open(os.path.join(ROOT, "data", f"toe_pass13117_{n}.json")))


def test_race():
    a, b = R.info(np.array([9, 11, 12, 13])), R.info(np.array([9, 11, 12])); assert R.eats(a[0], a[1], b[0], b[1]) and not R.eats(b[0], b[1], a[0], a[1]) and not R.eats(a[0], a[1], a[0], a[1])
    m = lambda r, k: np.mean([h["mean_steps"] for h in r[k]["history"][5:]]); d = D("race")["runs"]; assert len(d) == 9 and all(m(r, "task") > m(r, "control") for r in d) and all(m(r, "task") < 7 for r in d)


def test_quiet_beginnings():
    d = D("soft"); assert all(r["found"] and r["family_dimension"] == [2] and abs(r["records_grow_as_t_to"] - 4) < .05 for r in d if r["graph"] == "chain")
    assert all(r["found"] and r["family_dimension"] == [0] for r in d if r["graph"] == "ring") and all(r["found"] == 0 for r in d if r["graph"] == "all pairs"); r = S.one(("chain", 4, 9)); assert r["found"] and r["family_dimension"] == [2]


def test_charpoly_and_counts():
    p = 7; inv = np.array([0] + [pow(i, -1, p) for i in range(1, p)]); from sympy import Matrix, symbols, Poly
    r = np.random.default_rng(0); M = r.integers(0, p, (6, 6)); c = [int(v) % p for v in Matrix(M.tolist()).charpoly(symbols("t")).all_coeffs()][1:]; h = 0
    for v in c[::-1]: h = h * p + v
    assert C.charpoly_hash(M.astype(np.int64), p, inv) == h
    d = D("collide"); f = {r["p"]: r["partners_per_law"] for r in d if r.get("N") == 4}; assert f[7] < f[5] / 50 and next(r for r in d if "control" in r)["partners_per_law"] > .9


def test_parts_exceptions_photon():
    d = D("parts"); assert all(a["rank"] == a["needed"] for a in d["attach"] if a["levels"] <= 5) and all(q["exact"] > 0 and q["other_beginnings"] == 0 for q in d["qutrits"]); assert P.span(3, 5)["rank"] == 9
    assert all(min(c for c, o in r["five_smallest"] if o < .999) < 1e-24 for r in D("closest") if r["sites"] == 4)
    assert all(r["beginnings"] == 1 and r["original_found"] for r in D("photon")["runs"] if r["qubits"] >= 3)


def test_life_paper_claims():
    assert subprocess.run([sys.executable, os.path.join(ROOT, "papers", "life", "build.py"), "--check"]).returncode == 0
