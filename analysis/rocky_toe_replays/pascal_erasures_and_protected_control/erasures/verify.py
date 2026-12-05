"""Independent GL-normalized two-ball rank tests, optionally augmented by Singer."""
import json


def subspace(basis):
    v = [0]
    for b in basis:
        v += [i ^ b for i in v]
    return tuple(sorted(v))


def hyperplanes(W):
    basis = [W[i] for i in range(1, len(W)) if i & (i - 1) == 0]
    # Sorted vector order need not be coefficient order. Rebuild that order.
    v = [0]
    for b in basis:
        v += [i ^ b for i in v]
    assert tuple(sorted(v)) == W
    return [tuple(sorted(x for i, x in enumerate(v) if (a & i).bit_count() % 2 == 0))
            for a in range(1, len(v))]


def ball(U, n):
    # Affine cosets of each lower hyperplane outside U; each used once.
    out = set(range(1 << n)).difference(U)
    B = {U}
    for H in hyperplanes(U):
        remain = out.copy()
        while remain:
            x = next(iter(remain))
            C = {x ^ h for h in H}
            B.add(tuple(sorted(set(H) | C)))
            remain.difference_update(C)
    return B


def rank(columns):
    piv = {}
    for a in columns:
        b = 0
        while a | b:
            h = (a | b).bit_length()
            if h not in piv:
                piv[h] = (a, b) if a.bit_length() == h else (b, a)
                break
            c, d = piv[h]
            if a.bit_length() == h:
                c, d = d, c
            a, b = ((a & ~(c | d)) | (c & ~(a | b)) | (b & d),
                    (b & ~(c | d)) | (d & ~(a | b)) | (a & c))
    return len(piv)


def mul_x(x, n, primitive):
    a = x << 1
    return a ^ primitive if a >> n else a


def orbit(U, n, primitive):
    ans = {U}
    v = U
    for j in range(1, (1 << n) - 1):
        v = tuple(sorted(mul_x(x, n, primitive) for x in v))
        ans.add(v)
    assert len(ans) == (1 << n) - 1
    return ans


def lower_nullity(R):
    checks = {}
    matrix = (sum(1 << checks.setdefault(H, len(checks)) for H in hyperplanes(W)) for W in sorted(R))
    return len(R) - rank(matrix)


def test(m):
    n = 2 * m
    U = subspace([1 << i for i in range(m)])
    B = ball(U, n)
    R = orbit(U, n, {3: 67, 4: 285, 5: 1033}[m])
    assert lower_nullity(R) == 0
    rows = []
    for d in range(m + 1):
        V = subspace([1 << i for i in [*range(m-d), *range(m, m+d)]])
        S = B | ball(V, n)
        alone, augmented = lower_nullity(S), lower_nullity(S | R)
        star_count = (2 ** m - 1) * (1 if d == 0 else 2) - (d == 1)
        if m >= 4:
            assert alone == augmented == star_count
        if m == 3 and d == 1:
            assert alone > star_count
        rows.append(dict(center_distance=d, ball_sites=len(S), augmented_sites=len(S|R),
                         lower_nullity=alone, augmented_nullity=augmented, stars=star_count))
    return rows


if __name__ == '__main__':
    print(json.dumps({m: test(m) for m in (3, 4, 5)}, indent=2))
