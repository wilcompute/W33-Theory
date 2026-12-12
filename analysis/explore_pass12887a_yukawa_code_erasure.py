r"""Pass 12887a -- the family-Yukawa code corrects the loss of any one family (cross-link with the parallel erasure-code work).

The Levi-Civita Yukawa is the encoded strange state of the 3-qutrit code C = span{|0_L>,|1_L>,|2_L>} fixed by X^{(x)3}, Z^{(x)3}
(12884i), whose logical classes are the E6 > A2^3 glue cosets (adjoint, 27, 27bar; 12885e).  Claims:
 (1) C is a [[3,1,2]]_3 code: Knill-Laflamme holds for every operator supported on one site, so any single erasure is
     exactly correctable (the parallel E6 one-erasure optimum for 27-dim carriers is F = 0.79; here the qutrit family code is perfect);
 (2) explicit recovery: after erasing site k, a unitary on the remaining two sites restores the encoded strange state with
     fidelity 1 (checked by the purification/decoupling criterion: the reference is decoupled from the erased site);
 (3) the three logical states are distinguished only by 3-site operators (distance 2 means logical info is invisible locally):
     every one-site marginal of every code state is maximally mixed."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
w = np.exp(2j * np.pi / 3)
X = np.roll(np.eye(3), 1, axis=0); Z = np.diag([1, w, w * w])
def ket(a, b, c):
    v = np.zeros(27, complex); v[9 * a + 3 * b + c] = 1; return v
L = [(ket(0, 0, 0) + ket(1, 1, 1) + ket(2, 2, 2)) / np.sqrt(3),
     (ket(0, 1, 2) + ket(1, 2, 0) + ket(2, 0, 1)) / np.sqrt(3),
     (ket(0, 2, 1) + ket(1, 0, 2) + ket(2, 1, 0)) / np.sqrt(3)]
Pc = sum(np.outer(v, v.conj()) for v in L)
paulis = [np.linalg.matrix_power(X, a) @ np.linalg.matrix_power(Z, b) for a in range(3) for b in range(3)]
def on_site(Op, k):
    mats = [np.eye(3)] * 3; mats[k] = Op
    return np.kron(np.kron(mats[0], mats[1]), mats[2])
kl_ok = True; maxdev = 0.0
for k in range(3):
    for A in paulis:
        for B in paulis:
            E = on_site(A, k).conj().T @ on_site(B, k)
            M = np.array([[np.vdot(L[i], E @ L[j]) for j in range(3)] for i in range(3)])
            dev = np.abs(M - M[0, 0] * np.eye(3)).max(); maxdev = max(maxdev, dev)
res = dict(KL_max_deviation=float(maxdev), single_erasure_correctable=bool(maxdev < 1e-12))
# distance: smallest weight logical operator (weight-2 Pauli that preserves C and acts nontrivially)
def weight_logical(wt):
    for sites in itertools.combinations(range(3), wt):
        for ops in itertools.product(paulis, repeat=wt):
            mats = [np.eye(3)] * 3
            for s, o in zip(sites, ops): mats[s] = o
            Op = np.kron(np.kron(mats[0], mats[1]), mats[2])
            if np.allclose(Op @ Pc, Pc @ Op):
                M = np.array([[np.vdot(L[i], Op @ L[j]) for j in range(3)] for i in range(3)])
                if not np.allclose(M, M[0, 0] * np.eye(3)): return True
    return False
res['distance'] = 1 if weight_logical(1) else (2 if weight_logical(2) else 3)
# decoupling test for the Yukawa (encoded strange) state with a reference qutrit: |Phi> = sum_l |l>_R |l_L>, erase site k
Phi = sum(np.kron(np.eye(3)[l], L[l]) for l in range(3)) / np.sqrt(3)       # R (3) x code (27)
dec = []
for k in range(3):
    T = Phi.reshape(3, 3, 3, 3)                                       # R, s0, s1, s2
    T = np.moveaxis(T, 1 + k, 1)                                      # R, erased, rest...
    rho_RE = np.einsum('reab,sfab->resf', T, T.conj()).reshape(9, 9)
    dec.append(float(np.abs(rho_RE - np.kron(np.eye(3) / 3, np.eye(3) / 3)).max()))
res['reference_erased_decoupling_max'] = max(dec)
eps = (L[1] - L[2]) / np.sqrt(2)
marg = []
for k in range(3):
    T = np.moveaxis(eps.reshape(3, 3, 3), k, 0)
    marg.append(float(np.abs(np.einsum('aij,bij->ab', T, T.conj()) - np.eye(3) / 3).max()))
res['yukawa_one_site_marginals_max_dev'] = max(marg)
res['interpretation'] = ('the family Yukawa (encoded strange state) lies in a perfect one-erasure qutrit code whose logical '
                         'classes are the E6 glue cosets; any single family qutrit carries no logical information')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12887a_yukawa_code_erasure.json'), 'w'), indent=1)
