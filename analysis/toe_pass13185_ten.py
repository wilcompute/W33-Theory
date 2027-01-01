"""Pass 13185 B: neutral particles that make a family force consistent.  cubic anomaly of SU(3) representations from weights; families give 27.  which sets of at most three neutral representations give -27?
 masses: neutral-neutral terms must be E6 singlets built from the heights.  centre: 27 -> w, family 3 -> w^2 leaves X unchanged, so family triality is an exact Z3.  triality 0 states (10bar, 8, ...) may get masses.
 10bar: n^abc n^def eps_adg eps_beh F^g_c F^h_f with F = X*X family matrix diag(w1, w2, 0) (any function of it)."""
import itertools, json
import numpy as np
def dim(p, q): return (p + 1) * (q + 1) * (p + q + 2) // 2
def anomaly(p, q): return dim(p, q) * (p - q) * (2 * p + q + 3) * (p + 2 * q + 3) // 60
def masses(*Fs): return np.linalg.svd(sum(matrix(F) for F in Fs), compute_uv=False)
def matrix(F):
    eps = np.zeros((3, 3, 3)); [eps.__setitem__(x, np.linalg.det(np.eye(3)[list(x)])) for x in itertools.permutations(range(3))]
    M = np.einsum("adg,beh,gc,hf->abcdef", eps, eps, F, F); B = []
    for c in itertools.combinations_with_replacement(range(3), 3): v = np.zeros((3, 3, 3)); [v.__setitem__(x, 1.) for x in set(itertools.permutations(c))]; B.append(v / np.linalg.norm(v))
    m = np.einsum("iabc,abcdef,jdef->ij", B, M, B); return (m + m.T) / 2
def leftover():                                                           # charges (rank) left unbroken by two heights: without and with a family force
    import toe_pass13182_twist as T
    G = np.round(T.W27 @ T.W27.T * 2 / (T.ROOT[0] @ T.ROOT[0]), 6); i = 0; j = next(k for k in range(27) if abs(G[0, k] - G[0, 0] + 1) < 1e-6)   # two weights that differ by a root, as (2,2) and (2,1)
    f = np.array([[1, 1], [-1, 1], [0, -2]]) / np.array([2 ** .5, 6 ** .5]); A = np.array([T.W27[i], T.W27[j]]); B = np.c_[A, f[:2]]; return dict(without=6 - int(np.linalg.matrix_rank(A)), with_family_force=8 - int(np.linalg.matrix_rank(B)))
if __name__ == "__main__":
    R = [(p, q) for p in range(8) for q in range(8) if 0 < dim(p, q) <= 64 and p + q > 0]; s = []
    for n in (1, 2, 3): s += [dict(reps=c, states=sum(dim(*x) for x in c), triality_zero=all((a - b) % 3 == 0 for a, b in c)) for c in itertools.combinations_with_replacement(R, n) if sum(anomaly(*x) for x in c) == -27]
    s.sort(key=lambda z: z["states"]); w = json.load(open("../data/toe_pass13181_force.json"))["free_amplitude"]["0.5"]["occupied"]; F = np.diag(w); m0, m1 = masses(F), masses(F + .1 * np.eye(3)); g = lambda n: 4 / 7 * n * 7 / 4 * (10.75 / 106.75) ** (4 / 3)
    r = np.random.default_rng(0); Z = r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)); Y = r.normal(size=(3, 3)) + 1j * r.normal(size=(3, 3)); gen = masses(Z @ Z.conj().T); two = masses(Z @ Z.conj().T, Y @ Y.conj().T); o = dict(leftover_charges=leftover(), ten_rank_generic_family_field=int((gen > 1e-9 * gen[0]).sum()), ten_rank_two_family_fields=int((two > 1e-9 * two[0]).sum()), check=dict(three=anomaly(1, 0), six=anomaly(2, 0), ten=anomaly(3, 0), eight=anomaly(1, 1)), solutions=s[:12], smallest_complete=s[0], massless_27_triplets=81, extra_neutrino_kinds_if_hot=g(81), ten_masses=m0.tolist(), ten_rank=int((m0 > 1e-9).sum()), ten_rank_with_singlet_part=int((m1 > 1e-9).sum()), masses_with_singlet_part=m1.tolist(), scale_GeV=1.2e16 ** 4 / 1.04e17 ** 3); print(json.dumps(o)); json.dump(o, open("../data/toe_pass13185_ten.json", "w"), indent=1)
