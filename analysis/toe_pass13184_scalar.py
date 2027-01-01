"""Pass 13184 E: the same question for a spinless 27 on the circle that feels the cubic cost of 13181 with the height: at the point, cost m * sum_f w_f |d(phi, X_f, .)|^2, w = shares of the two heights.
 energy = + int d^4p/(2 pi)^4 sum_i log(1 + m e_i S_i(p)/p) per complex field, S of toe_pass13184_tie, e_i: cost of state i.  only differences between the three choices are used.
 groups: 0 leptons, 1 antiquarks (right index), 2 quarks (left index): see who().  the left state keeps the doublet of the left index."""
import json
import numpy as np
import toe_pass13180_law as L
import toe_pass13184_tie as T
def costs(h):
    D = [np.einsum("ijk,k->ij", L.d, L.e[L.ix(*x)]) * np.sqrt(w) for x, w in h]; A = sum(d.conj().T @ d for d in D); return [np.sort(np.linalg.eigvalsh(A[9 * g:9 * g + 9, 9 * g:9 * g + 9]))[::-1].round(9) for g in range(3)]
def who():                                                                # which nine carries the first (left) index of the height?  change that index and see which partner states change
    f = lambda a, b: [set(np.nonzero(abs(L.d[L.ix(a, b)][9 * g:9 * g + 9]).sum(1))[0].tolist()) for g in (1, 2)]; x, left, right = f(2, 2), f(1, 2), f(2, 1); return dict(left_index=[g for g in (1, 2) if x[g - 1] != left[g - 1]], right_index=[g for g in (1, 2) if x[g - 1] != right[g - 1]])
def energy(e, s, m):
    y = 0
    for g in range(3): S = T.S(T.P, ((g + s) / 3) % 1); y = y + sum(np.log(1 + m * x * S / T.P) - np.log(1 + m * x / 2 / T.P) for x in e[g])
    return float(np.trapezoid(T.P ** 3 * y, T.P) / 8 / np.pi ** 2)
if __name__ == "__main__":
    o = dict(who=who()); w = json.load(open("../data/toe_pass13181_force.json"))["free_amplitude"]["0.5"]["occupied"]
    for nm, h in (("one height", [((2, 2), 1.)]), ("two heights, left state", [((2, 2), w[0]), ((2, 1), w[1])]), ("two heights, mirror state", [((2, 2), w[0]), ((1, 2), w[1])])):
        e = costs(h); o[nm] = dict(touched=[int((x > 1e-9).sum()) for x in e], total=[float(x.sum()) for x in e], energy={str(m): {k: energy(e, s, m) for k, s in (("leptons", 0), ("antiquarks", 2), ("quarks", 1))} for m in (.1, 1., 10., 100.)})
    print(json.dumps(o, indent=0)); json.dump(o, open("../data/toe_pass13184_scalar.json", "w"), indent=1)
