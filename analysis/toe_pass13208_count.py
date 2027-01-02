"""Pass 13208 A: what do strings on curves give to couplings of polynomial waves?   counting of zero modes in the linear model (method: McOrist, Melnikov, arXiv:0810.0012, section 5.2, there for p of hypersurfaces).
 fields on a round string (sphere) wrapped with degrees n = (n_1..):  a boson of charge q is a polynomial of degree q.n on the sphere:  q.n + 1 free numbers if q.n >= 0, none if q.n < 0.
 monad  A -> B -> C :  each summand c of C has a field p_c of charge -c.  a polynomial wave is  p_c P(z) ;  ten: 1 p,  five u: 1 p and one Fermi field,  non lifting part: p^2 w.   every three-wave coupling therefore contains p at least three times.
 rule: degree n can contribute only if some p_c has free numbers:  c.n <= 0  for some summand c of C.   the constant string n = 0 always does (that is the ordinary overlap).
 argued at the level of that paper (localisation, holomorphy), not a theorem of mathematics.  the free numbers of z (compact: a projective space) do not matter."""
import json, itertools
import numpy as np
def allowed(C, hs, top=4):
    """degrees n (0 < sum <= top) on which a three wave coupling may be corrected"""
    return [n for n in itertools.product(range(top + 1), repeat=hs) if 0 < sum(n) <= top and any(np.dot(c, n) <= 0 for c in C)]
def left(A, B, C): return np.array(C).sum(0) + np.array(A).sum(0) - np.array(B).sum(0)          # mixed anomaly of the p-number with the gauge group; zero = the p-number is a good charge
CASES = {"ours: O(-1) -> O^6+O(1) -> O(2) on two cubics": ([[-1]], [[0]] * 6 + [[1]], [[2]]), "quintic, tangent field": ([[0]], [[1]] * 5, [[5]]), "two cubics, tangent field (p of degree 3, 3)": ([[0]], [[1]] * 6, [[3], [3]]), "bicubic, tangent field": ([[0, 0], [0, 0]], [[1, 0]] * 3 + [[0, 1]] * 3, [[3, 3]]), "P4(1,1,2,2,2)[8] resolved, tangent field (known: counting alone not enough)": ([[0, 0], [0, 0]], [[0, 1]] * 2 + [[1, 0]] * 3 + [[1, -2]], [[4, 0]]), "a field with a flat target O(1,0) on P1 x P3": ([[0, 0]], [[1, 0], [0, 1]], [[1, 0], [0, 1]])}
if __name__ == "__main__":
    out = {}
    for k, (A, B, C) in CASES.items(): a = allowed(C, len(C[0])); out[k] = dict(anomaly=left(A, B, C).tolist(), allowed=a); print(k, "| p-number anomaly", left(A, B, C).tolist(), "| degrees up to 4 that may contribute:", a)
    print("one shape parameter (h11 = 1): C ample means c >= 1, so never, for every field of this kind")
    json.dump(out, open("../data/toe_pass13208_count.json", "w"), indent=1)
