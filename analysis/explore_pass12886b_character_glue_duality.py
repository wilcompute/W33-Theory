r"""Pass 12886b (step 4) -- Pontryagin duality between Z3 characters (Wilson-line charges) and A2 glue classes.

In the eps-frame the geometric Z3 is the shift X (12884h), so eps-frame indices are 'position' labels and Z3 characters are
Fourier-dual 'momentum' labels.  Prediction: the Fourier transform of eps (each slot by the character eigenvectors of X) has the
same support pattern as the computed character-basis Yukawa (12883b): 6 nonzero entries on one character-sum coset, with the
three entries rho1 = rho2 vanishing (after allowed per-slot label shifts).  Also: block charges b_X = <h, class(X)> with the
glue classes of Q, L, R = (1,2,0), (0,1,2), (2,0,1) (the 27 classes), i.e. the Wilson line acts on the glue classes by pairing."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
eps = np.zeros((3, 3, 3))
for a, b, c in itertools.permutations(range(3)):
    eps[a, b, c] = 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
X = np.roll(np.eye(3), 1, axis=0)
F = np.array([[w ** (-r * j) for j in range(3)] for r in range(3)]) / np.sqrt(3)
labels = []
for r in range(3):
    lam = (X @ F[r])[np.argmax(abs(F[r]))] / F[r][np.argmax(abs(F[r]))]
    labels.append(int(round(np.angle(lam) / (2 * np.pi / 3))) % 3)
Eh = np.einsum('abc,ia,jb,kc->ijk', eps, F, F, F)
supp = sorted((labels[i], labels[j], labels[k]) for i in range(3) for j in range(3) for k in range(3) if abs(Eh[i, j, k]) > 1e-9)
computed = sorted(tuple(e[0]) for e in json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883b_z3_quotient_yukawa.json')))['nonzero_eigen_entries'])
# compare up to per-slot label shifts (normalisation of each family's cube root) and slot permutation
match = None
for perm in itertools.permutations(range(3)):
    for sh in itertools.product(range(3), repeat=3):
        S = sorted(tuple((t[perm[q]] + sh[q]) % 3 for q in range(3)) for t in supp)
        if S == computed: match = dict(slot_permutation=perm, shifts=sh); break
    if match: break
res = dict(fourier_eps_support=supp, n_fourier=len(supp), computed_support=computed, match_up_to_relabelling=match is not None, match=match,
           fourier_magnitudes=sorted({round(float(abs(x)), 6) for x in Eh.flatten() if abs(x) > 1e-9}))
# Wilson line pairing: glue classes of blocks; b = <h, class> for h = (cC, cL, cR)
cls = {'Q': (1, 2, 0), 'L': (0, 1, 2), 'R': (2, 0, 1)}
ok = True
for h in itertools.product(range(3), repeat=3):
    b = {X_: sum(x * y for x, y in zip(h, cls[X_])) % 3 for X_ in 'QLR'}
    bdef = {'Q': (h[0] - h[1]) % 3, 'L': (h[1] - h[2]) % 3, 'R': (h[2] - h[0]) % 3}
    ok &= b == bdef
res['block_charge_equals_pairing_with_glue_class'] = bool(ok)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12886b_character_glue_duality.json'), 'w'), indent=1, default=str)
