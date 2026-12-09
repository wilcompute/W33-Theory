"""Pass 12812 - exact Z3 E8 shift and Wilson-line lattice probe.

This is a finite root-lattice certificate, not a complete heterotic model.
It constructs the 240 roots of E8, enumerates order-three shifts, and
classifies the surviving root components.  A pair search reports only
root commutants whose phase constraints agree with Z3 and does not claim
a Standard-Model embedding or massless spectrum.
"""
import itertools
import json
import os


ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def e8_roots():
    roots = []
    for i in range(8):
        for j in range(i + 1, 8):
            for a in (-1, 1):
                for b in (-1, 1):
                    r = [0] * 8
                    r[i] = a
                    r[j] = b
                    roots.append(tuple(r))
    for signs in itertools.product((-1, 1), repeat=8):
        if sum(x < 0 for x in signs) % 2 == 0:
            roots.append(tuple(x / 2 for x in signs))
    return sorted(set(roots))


E8 = e8_roots()


def shift(c):
    return tuple(x / 3 for x in c)


def fixed_roots(roottuples, v):
    return [
        r
        for r in roottuples
        if abs(sum(a * b for a, b in zip(r, v)) - round(sum(a * b for a, b in zip(r, v)))) < 1e-9
    ]


def components(roots):
    n = len(roots)
    adjacency = [set() for _ in range(n)]
    for i, r in enumerate(roots):
        for j in range(i + 1, n):
            s = roots[j]
            if abs(sum(a * b for a, b in zip(r, s))) > 1e-9:
                adjacency[i].add(j)
                adjacency[j].add(i)
    seen = set()
    sizes = []
    for i in range(n):
        if i in seen:
            continue
        stack = [i]
        seen.add(i)
        size = 0
        while stack:
            k = stack.pop()
            size += 1
            for j in adjacency[k]:
                if j not in seen:
                    seen.add(j)
                    stack.append(j)
        sizes.append(size)
    return sorted(sizes)


v_candidate = (0, 0, 0, 0, 0, 1, 1, 2)
V = shift(v_candidate)
S = fixed_roots(E8, V)

e6a2_candidates = []
for c in itertools.product(range(3), repeat=8):
    if c == (0, 0, 0, 0, 0, 0, 0, 0):
        continue
    roots = fixed_roots(E8, shift(c))
    if len(roots) == 78 and components(roots) == [6, 72]:
        e6a2_candidates.append(c)

wilson_histogram = {}
wilson_candidates = []
for c in itertools.product(range(3), repeat=8):
    if c == (0, 0, 0, 0, 0, 0, 0, 0):
        continue
    W = shift(c)
    residual = fixed_roots(S, W)
    count = len(residual)
    wilson_histogram[count] = wilson_histogram.get(count, 0) + 1
    if count <= 30:
        wilson_candidates.append((c, residual))

pair_candidates = []
limit = 250
for i, (w1, r1) in enumerate(wilson_candidates[:limit]):
    for w2, r2 in wilson_candidates[i + 1:limit]:
        residual = [
            r
            for r in S
            if r in r1
            and r in r2
        ]
        if len(residual) in (18, 24):
            pair_candidates.append({
                "w1": w1,
                "w2": w2,
                "residual_roots": len(residual),
                "component_sizes": components(residual),
            })
            if len(pair_candidates) >= 10:
                break
    if len(pair_candidates) >= 10:
        break

result = {
    "n_e8_roots": len(E8),
    "candidate_v": v_candidate,
    "candidate_v_fixed_roots": len(S),
    "candidate_v_component_sizes": components(S),
    "candidate_v_is_e6_a2": len(S) == 78 and components(S) == [6, 72],
    "n_e6_a2_shift_candidates": len(e6a2_candidates),
    "wilson_residual_histogram": dict(sorted((str(k), v) for k, v in wilson_histogram.items())),
    "pair_candidates": pair_candidates,
    "claim": "exact_e6_a2_breaking_certificate",
    "scope": "No Standard-Model spectrum, Wilson massless spectrum, chirality, or k_Y normalization is claimed.",
}

out = os.path.join(ROOT, "data", "explore_pass12812_heterotic_z3.json")
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2)
print(json.dumps(result, indent=2))
