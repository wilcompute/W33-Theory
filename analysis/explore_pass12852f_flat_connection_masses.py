r"""Pass 12852f -- masses from flat U(1) connections on the 11-cell manifold (the computable stand-in for twisted Dirac eta
invariants, which need a spin structure and the hyperbolic metric and are NOT computed here).
A real harmonic 1-cocycle a defines the flat connection exp(2 pi i t a) on the Coxeter triangulation; the twisted
Laplacian on 0-cochains Delta_0(t) = delta_t^* delta_t has lowest eigenvalue m^2(t), the mass^2 of a charged scalar.
By Schur's lemma the quadratic coefficient d^2 m^2/dt^2 at t = 0 is the same for every unit direction in the irreducible
10 of PSL(2,11); differences between the A5 pieces 3, 3', 4 can only enter at quartic order.  Measure both."""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850_cup_trilinear.py')).read().split('# ---- the massless locus')[0]
src = src.replace("print(json.dumps(res, indent=1))", "").replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850_cup_trilinear.json'), 'w'), indent=1)", "")
exec(src)
D0d = D0.toarray()                       # edges x vertices, +1 head, -1 tail
heads = np.argmax(D0d, axis=1); tails = np.argmin(D0d, axis=1)
def m2(avec, t):
    ph = np.exp(2j * np.pi * t * avec)
    M = np.zeros((nE, nV), dtype=complex); M[np.arange(nE), heads] = ph; M[np.arange(nE), tails] -= 1
    return float(np.linalg.eigvalsh(M.conj().T @ M)[0])
dirs = {}
for name, Bk in (('3', B3), ("3'", B3p), ('4', B4)):
    rng3 = np.random.default_rng(len(name))
    vecs = []
    for k in range(3):
        c = Bk @ rng3.normal(size=Bk.shape[1]); a = H @ c; a = a / np.abs(a).max(); vecs.append(a)
    dirs[name] = vecs
# common normalisation: scale every direction to unit L2 norm on edges times sqrt(nE) (so max |a| ~ O(1))
res2 = {}
ts = [0.01, 0.02, 0.05, 0.1, 0.15, 0.2]
for name, vecs in dirs.items():
    rows = []
    for a in vecs:
        a = a / np.linalg.norm(a) * np.sqrt(nE) * 0.1
        vals = [m2(a, t) for t in ts]
        quad = vals[0] / ts[0] ** 2
        rows.append(dict(quadratic_coeff=round(quad, 6), m2=[round(v, 8) for v in vals],
                         quartic_deviation_at_t02=round(vals[-1] - quad * ts[-1] ** 2, 8)))
    res2[name] = rows
quads = [r['quadratic_coeff'] for rows in res2.values() for r in rows]
out = dict(directions=res2, quadratic_coefficients_spread=round(max(quads) - min(quads), 6),
           quadratic_coefficients_relative_spread=round((max(quads) - min(quads)) / np.mean(quads), 6))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12852f_flat_connection_masses.json'), 'w'), indent=1)
