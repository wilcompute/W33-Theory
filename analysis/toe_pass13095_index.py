"""Pass 13095: parity-graded family count of the leptons.  lambda: 6 even + 3 odd (toe_pass13095_swap).  Mirrors: Z3-invariant H^2 of X.
H^2(X) = Pic(S_x) + Pic(S_y); the swap exchanges the two halves, so its invariant part splits equally.  Here the invariant rank of one half is
computed from the action x -> diag(1, 1, w, w^2) x on the 27 lines of the Fermat cubic (trace on Pic = (trace on lines - ... ) via the Gram matrix)."""
import itertools, cmath
import numpy as np
w = cmath.exp(2j * cmath.pi / 3)
def lines():   # x_i + w^a x_j = 0 = x_k + w^b x_l
    return [((i, j, a), (k, l, b)) for (i, j), (k, l) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))) for a in range(3) for b in range(3)]
def mat(L): M = np.zeros((2, 4), complex); [M.__setitem__((r, i), 1) or M.__setitem__((r, j), w**a) for r, (i, j, a) in enumerate(L)]; return M
def invariant_rank():
    L = lines(); c = [0, 0, 1, 2]; act = lambda L_: tuple((i, j, (a + c[i] - c[j]) % 3) for i, j, a in L_)     # substitution x_i -> w^c_i x_i, sign convention irrelevant for the rank
    G = np.array([[-1 if p == q else int(np.linalg.matrix_rank(np.r_[mat(p), mat(q)], tol=1e-9) == 3) for q in L] for p in L])
    assert (G.sum(1) == 9).all() and np.linalg.matrix_rank(G) == 7                                                 # each line meets ten others; Picard rank 7
    ix = {p: n for n, p in enumerate(L)}; g = [ix[act(p)] for p in L]; Pg = np.eye(27)[g]
    return int(np.linalg.matrix_rank(G @ (np.eye(27) + Pg + Pg @ Pg), tol=1e-8))
if __name__ == "__main__":
    k = invariant_rank(); print("invariant rank of one half", k, "-> mirrors: %d even + %d odd; h11 = %d" % (k, k, 2 * k), "| net leptons: even", 6 - k, "odd", 3 - k)
