"""Pass 13171 A: why the pentagram rule?  Let the energy be the square of a sum of exchanges, H = Q^2, Q = sum_e J_e P_e, one P_e = P_e^+ , P_e^2 = 1 for each pair of n places.
 H = sum J_e^2 + sum_{e<f} J_e J_f {P_e,P_f}.   {P_e,P_f} is 0 or 2 P_e P_f.
 (1) no energy term may join two exchanges without common place (locality), for all J  <=>  far pairs anticommute.
 (2) if pairs with a common place anticommute too, H is a number: nothing ever happens.
 With all places alike this leaves ONE rule: far = disturb, near = not.   Realisation: P_e = i a_i a_j x_e (two place fermions and one fermion on the way).
 All 4 symmetric rules are tried; then reasons for n=5 are listed (table of mirrors, anomaly, up-type mass)."""
import json
from fractions import Fraction as F
from itertools import combinations, permutations
import numpy as np


def paulis(m):
    """m anticommuting hermitian matrices"""
    X, Y, Z, I = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1. + 0j, -1]), np.eye(2, dtype=complex); q = (m + 1) // 2; out = []
    for k in range(q):
        for A in (X, Y):
            M = np.eye(1)
            for j in range(q): M = np.kron(M, Z if j < k else A if j == k else I)
            out.append(M)
    return out[:m]


def exchanges(n, carrier):
    """carrier: does the way carry a fermion of its own?"""
    E = list(combinations(range(n), 2)); g = paulis(n + (len(E) if carrier else 0)); return E, [1j * g[i] * 1 @ g[j] @ (g[n + k] if carrier else np.eye(len(g[0]))) for k, (i, j) in enumerate(E)]


def study(n, carrier, r):
    E, P = exchanges(n, carrier); J = r.normal(size=len(E)); com = lambda a, b: "commute" if np.allclose(a @ b, b @ a) else "disturb" if np.allclose(a @ b, -b @ a) else "?"
    rule = {k: sorted({com(P[a], P[b]) for a, b in combinations(range(len(E)), 2) if bool(set(E[a]) & set(E[b])) == k}) for k in (False, True)}
    Q = sum(j * p for j, p in zip(J, P)); H = Q @ Q; near = sum((J[a] * J[b] * (P[a] @ P[b] + P[b] @ P[a]) for a, b in combinations(range(len(E)), 2) if set(E[a]) & set(E[b])), 0 * H)
    ev = np.linalg.eigvalsh(H); return dict(places=n, carrier_is_fermion=carrier, square=float(abs(P[0] @ P[0] - np.eye(len(H))).max()), far=rule[False], near=rule[True], energy_from_far_pairs=float(np.linalg.norm(H - near - (J ** 2).sum() * np.eye(len(H))) / np.linalg.norm(H)), spread_of_energy=float(ev[-1] - ev[0]), lowest=float(ev[0]))


def eps_sign(p): return (-1) ** sum(p[a] > p[b] for a, b in combinations(range(len(p)), 2))


if __name__ == "__main__":
    r = np.random.default_rng(3); rows = [study(4, False, r), study(5, False, r), study(4, True, r)]
    # n=5: 15 fermions, 256 states
    rows.append(study(5, True, r)); [print(x) for x in rows]
    # the four symmetric rules, on paper: far (0/1) x near (0/1) anticommute
    four = [dict(far_disturb=f, near_disturb=s, local=bool(f), alive=not (f and s)) for f in (0, 1) for s in (0, 1)]; print(four)
    five = []
    for n in range(3, 9):
        E = list(combinations(range(n), 2)); M = np.array([[2 if e == f else 0 if set(e) & set(f) else 1 for f in E] for e in E]); low = np.linalg.eigvalsh(M)[0]
        a = [F(k * k + 1) for k in range(n - 1)]; a.append(-sum(a)); p3 = sum(x ** 3 for x in a); an = (sum((a[i] + a[j]) ** 3 for i, j in E) - p3) / p3
        five.append(dict(places=n, lowest_of_mirrors=round(float(low), 9), anomaly_places_plus_pairs=int(an), two_pairs_and_a_place_fill_all=2 + 2 + 1 == n)); print(five[-1])
    E = list(combinations(range(5), 2)); T = np.zeros((10, 10))
    for a, b in combinations(range(10), 2):
        if not set(E[a]) & set(E[b]): m = (set(range(5)) - set(E[a]) - set(E[b])).pop(); T[a, b] = T[b, a] = eps_sign(E[a] + E[b] + (m,))
    ev = np.linalg.eigvalsh(2 * np.eye(10) + T); print("table with the signs of the up-type mass (eps):", np.round(ev, 3))
    best = []
    for s in range(32):                                        # signs of the five Higgs entries
        h = [1 if s >> k & 1 else -1 for k in range(5)]; T2 = T.copy()
        for a, b in combinations(range(10), 2):
            if T[a, b]: m = (set(range(5)) - set(E[a]) - set(E[b])).pop(); T2[a, b] = T2[b, a] = T[a, b] * h[m]
        best.append(float(np.linalg.eigvalsh(2 * np.eye(10) + T2)[0]))
    print("over signs of the five entries:", sorted(set(np.round(best, 3))))
    json.dump(dict(rows=rows, four=four, five=five, eps_table=[float(x) for x in ev], eps_over_signs=best), open("../data/toe_pass13171_square.json", "w"), indent=1)
