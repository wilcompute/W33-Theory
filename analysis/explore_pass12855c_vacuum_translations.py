r"""Pass 12855c -- which family translations survive trinification-breaking vacua?
Translations (a,b,c) in Z3^3 act on the trinification fields by cyclic index shifts L_ij -> L_{i+a, j+b}, Q_jk -> Q_{j+b,k+c},
Q^c_ki -> Q^c_{k+c,i+a} (pass 12855b: they are Weyl 3-cycles of SU(3)_1 x SU(3)_2 x SU(3)_3).  A vacuum <A,B,C> preserves a
translation iff it is invariant up to an overall phase.  Check the cubic N = det A + det B + det C - tr(ABC) is invariant, then
tabulate the residual translation group for standard vev patterns (rank 1, 2, 3; diagonal and off-diagonal)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def shift(M, r, c):
    return np.roll(np.roll(M, -r, axis=0), -c, axis=1)
def act(t, A, B, C):
    a, b, c = t
    return shift(A, a, b), shift(B, b, c), shift(C, c, a)
def N(A, B, C): return np.linalg.det(A) + np.linalg.det(B) + np.linalg.det(C) - np.trace(A @ B @ C)
rng = np.random.default_rng(1)
A, B, C = (rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)) for _ in range(3))
T = list(itertools.product(range(3), repeat=3))
res = {'cubic_invariant_under_translations': bool(all(abs(N(*act(t, A, B, C)) - N(A, B, C)) < 1e-9 for t in T))}
def residual(A, B, C):
    keep = []
    for t in T:
        A2, B2, C2 = act(t, A, B, C)
        v1 = np.concatenate([A.ravel(), B.ravel(), C.ravel()]); v2 = np.concatenate([A2.ravel(), B2.ravel(), C2.ravel()])
        if abs(abs(np.vdot(v1, v2)) - np.vdot(v1, v1).real) < 1e-9: keep.append(t)
    return keep
Z = np.zeros((3, 3))
E = lambda i, j: np.eye(3)[[i]].T @ np.eye(3)[[j]]
patterns = {
    'A = E33 (rank 1)': (E(2, 2), Z, Z),
    'A = diag(0,v,v) (rank 2)': (np.diag([0, 1, 1.]), Z, Z),
    'A = v I (rank 3, Jordan identity)': (np.eye(3), Z, Z),
    'A = diag(v1,v2,v3) distinct': (np.diag([1, 2, 3.]), Z, Z),
    'A = B = C = I': (np.eye(3), np.eye(3), np.eye(3)),
    'A = E33, B = E33 (two-block)': (E(2, 2), E(2, 2), Z),
    'A = J (all ones)': (np.ones((3, 3)), Z, Z),
}
tab = {}
for name, (A_, B_, C_) in patterns.items():
    r = residual(A_.astype(complex), B_.astype(complex), C_.astype(complex))
    # identify residual: list of directions
    tab[name] = dict(order=len(r), elements=[list(t) for t in r if any(t)][:8])
res['residual_translations'] = tab
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12855c_vacuum_translations.json'), 'w'), indent=1)
