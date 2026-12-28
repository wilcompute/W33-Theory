"""Pass 13118: loops decide quiet beginnings; closed living world; ladder; copiers in one static state."""

import json
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "data"


def load(name):
    return json.loads((DATA / f"toe_pass13118_{name}.json").read_text())


def null(z):
    """Point of the conic u.u = 0 with coordinate z."""
    return np.array([1 - z * z, 1j * (1 + z * z), 2 * z])


def arrow(u):
    n = np.cross(u.real, u.imag)
    return n / np.linalg.norm(n)


def test_tree_always_has_quiet_beginnings():
    """Walk along a chain: each link condition is a quadratic for the next arrow."""
    rng = np.random.default_rng(1)
    S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    n, J = 4, rng.normal(size=(3, 3, 3))
    u = [null(complex(*rng.normal(size=2)))]
    for k in range(n - 1):
        a, b, c = u[-1] @ J[k]
        z = np.roots([-a + 1j * b, 2 * c, a + 1j * b])[0]
        u.append(null(z))
        assert abs(u[-2] @ J[k] @ u[-1]) < 1e-9 * np.linalg.norm(u[-2]) * np.linalg.norm(u[-1])
    # independent check: H|p> has no part with two neighbouring sites flipped
    def op(ms):
        M = np.eye(1)
        for k in range(n):
            M = np.kron(M, ms.get(k, np.eye(2)))
        return M
    H = sum(J[k, a, b] * op({k: S[a], k + 1: S[b]}) for k in range(n - 1) for a in range(3) for b in range(3))
    for sign in (1, -1):  # u and its orientation: one of the two arrows
        fr = [np.linalg.eigh(np.einsum("a,aij->ij", sign * arrow(v), S))[1] for v in u]
        up = [f[:, 1] for f in fr]
        dn = [f[:, 0] for f in fr]
        vec = lambda flip: _prod([dn[k] if k in flip else up[k] for k in range(n)])
        amp = max(abs(vec((k, k + 1)).conj() @ H @ vec(())) for k in range(n - 1))
        assert amp < 1e-9  # J is real, so both orientations are quiet


def _prod(vs):
    out = np.ones(1)
    for v in vs:
        out = np.kron(out, v)
    return out


def test_counts_on_one_loop_and_none_on_lattices():
    d = load("quiet")
    for r in d["loops"]:
        ring, tail, found, predicted = (r[k] for k in ("ring", "tail", "solutions", "predicted"))
        assert predicted == 2 ** (ring + tail + 1) and predicted - 3 <= found <= predicted
    for r in d["lattices"]:
        assert (r["slowest_over_typical"] > 5e-3) == (r["links"] > r["sites"])


def test_closed_world_dies_and_lifespan_scales():
    d = [r for r in load("closed") if r["kind"] == "pantry"]
    done = [r for r in d if r["pantry"] <= 200]
    assert len(done) == 15 and all(r["final_copiers"] < 0.01 for r in done)
    x = [r["last_alive"] / r["pantry"] for r in done if r["pantry"]]
    assert 10 < min(x) and max(x) < 14
    assert max(r["best_skill"] for r in done) < 2 < 4.5 < min(r["best_skill"] for r in d if r["pantry"] == 800)


def test_errors_set_the_height_and_long_runs_climb():
    runs = [r for r in load("ladder")["runs"] if r["L"] == 64 and r["islands"] == 1]
    lev = lambda m: np.mean([h[1] for r in runs if r["mutation"] == m for h in r["ladder"][10:]])
    assert lev(1e-4) > lev(3e-4) > lev(1e-3) > lev(3e-3)
    assert all(r["ladder"][-1][2] > r["ladder"][1][2] for r in load("ladder_long"))


def test_static_state():
    d = load("static")
    h = d["history"]
    total = [r["records_bits"] + r["blankness_bits"] for r in h]
    assert d["norm_H_Psi"] < 1e-10
    assert np.allclose(total, total[0]) and h[-1]["skilled_share"] > h[0]["skilled_share"]
