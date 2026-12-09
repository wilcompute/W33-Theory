"""Pass 12813 - exhaustive Z3 Wilson-vector and pair residual classification."""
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


def fixed_by_shift(roots, c):
    v = tuple(x / 3 for x in c)
    result = []
    for r in roots:
        d = sum(a * b for a, b in zip(r, v))
        if abs(d - round(d)) < 1e-9:
            result.append(r)
    return frozenset(result)


def components(roots):
    roots = tuple(roots)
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
    return tuple(sorted(sizes))


v0 = (0, 0, 0, 0, 0, 1, 1, 2)
S0 = fixed_by_shift(E8, v0)

shifts = [c for c in itertools.product(range(3), repeat=8) if c != (0,) * 8]
single_histogram = {}
single_components = {}
by_shift = {}
for c in shifts:
    residual = frozenset(r for r in S0 if r in fixed_by_shift(E8, c))
    single_histogram[len(residual)] = single_histogram.get(len(residual), 0) + 1
    comp = components(residual)
    single_components.setdefault(comp, 0)
    single_components[comp] += 1
    by_shift[c] = residual

pair_histogram = {}
pair_components = {}
pair_examples = {}
rank2_subspaces = 0
seen_spans = set()

for i, a in enumerate(shifts):
    for b in shifts[i + 1:]:
        span = {
            tuple((ma * ai + mb * bi) % 3 for ai, bi in zip(a, b))
            for ma in range(3)
            for mb in range(3)
        }
        span.discard((0,) * 8)
        if len(span) != 8:
            continue
        span_key = frozenset(span)
        if span_key in seen_spans:
            continue
        seen_spans.add(span_key)
        residual = S0
        for c in span:
            residual = frozenset(residual.intersection(by_shift[c]))
        rank2_subspaces += 1
        n = len(residual)
        pair_histogram[n] = pair_histogram.get(n, 0) + 1
        comp = components(residual)
        pair_components.setdefault(comp, 0)
        pair_components[comp] += 1
        pair_examples.setdefault((n, comp), (a, b))

result = {
    "n_e8_roots": len(E8),
    "base_shift": v0,
    "base_fixed_roots": len(S0),
    "base_component_sizes": components(S0),
    "n_nonzero_wilson_vectors": len(shifts),
    "single_residual_histogram": dict(sorted((str(k), v) for k, v in single_histogram.items())),
    "single_residual_component_histogram": {
        str(k): v for k, v in sorted(single_components.items(), key=lambda x: str(x[0]))
    },
    "n_rank2_z3_subspaces": rank2_subspaces,
    "pair_residual_histogram": dict(sorted((str(k), v) for k, v in pair_histogram.items())),
    "pair_residual_component_histogram": {
        str(k): v for k, v in sorted(pair_components.items(), key=lambda x: str(x[0]))
    },
    "pair_examples": {
        f"{n}:{comp}": {"w1": example[0], "w2": example[1]}
        for (n, comp), example in pair_examples.items()
    },
    "claim": "exact_z3_wilson_pair_residual_certificate",
    "scope": "Phase-only rank/root residual certificate. No massless spectrum or Standard-Model embedding.",
}

out = os.path.join(ROOT, "data", "explore_pass12813_exact_wilson_pairs.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2)
print(json.dumps(result, indent=2))
