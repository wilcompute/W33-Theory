r"""Pass 12884i (own idea A) -- the family Yukawa as a quantum state: the 3-qutrit Aharonov state.

Yukawa ~ eps_abc (12884f) = the totally antisymmetric ('Aharonov') state |A> = (1/sqrt6) sum eps_abc |abc>, known to maximise
all three fundamental SL3^3 invariants of three qutrits (arXiv:2307.00970) and the unique SU(3)-singlet in (C^3)^{(x)3}.
The geometric Z3 acts as the shift X (12884h): X(x)X(x)X|A> = |A> (det = 1).
Quantum-information diagnostics with Gross's discrete Wigner function (odd d): mana M = log sum_u |W(u)|, against the
single-qutrit strange state (log 5/3), the 3-qutrit GHZ, and Haar-random states; stabilizer fidelity by brute force over
products of single-qutrit stabilizer states (a lower bound on the stabilizer extent)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = 3; w = np.exp(2j * np.pi / 3)
X = np.roll(np.eye(d), 1, axis=0); Z = np.diag([w ** k for k in range(d)])
inv2 = 2                                   # 2^{-1} mod 3
def D(a, b):
    return w ** (inv2 * a * b % 3) * np.linalg.matrix_power(Z, b) @ np.linalg.matrix_power(X, a)
A0 = np.zeros((d, d)); [A0.__setitem__(((-x) % d, x), 1) for x in range(d)]
Aop = {(a, b): D(a, b) @ A0 @ D(a, b).conj().T for a in range(d) for b in range(d)}
def wigner(rho, n):
    W = []
    for u in itertools.product(range(d), repeat=2 * n):
        Op = np.array([[1.0 + 0j]])
        for k in range(n): Op = np.kron(Op, Aop[(u[2 * k], u[2 * k + 1])])
        W.append(np.real(np.trace(Op @ rho)) / d ** n)
    return np.array(W)
def mana(psi, n):
    rho = np.outer(psi, psi.conj()); W = wigner(rho, n)
    assert abs(W.sum() - 1) < 1e-9
    return float(np.log(np.abs(W).sum())), float(W.min())
eps = np.zeros(27, complex)
for a, b, c in itertools.permutations(range(3)):
    sgn = 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
    eps[9 * a + 3 * b + c] = sgn
eps /= np.linalg.norm(eps)
ghz = np.zeros(27, complex); ghz[[0, 13, 26]] = 1; ghz /= np.linalg.norm(ghz)
strange = np.array([0, 1, -1]) / np.sqrt(2)
res = {}
res['XXX_invariant'] = bool(np.allclose(np.kron(np.kron(X, X), X) @ eps, eps))
res['ZZZ_eigen'] = complex(np.vdot(eps, np.kron(np.kron(Z, Z), Z) @ eps)).real
res['strange_mana'] = mana(strange, 1)
res['aharonov_mana'] = mana(eps, 3)
res['ghz_mana'] = mana(ghz, 3)
res['strange_x3_mana'] = mana(np.kron(np.kron(strange, strange), strange), 3)
rng = np.random.default_rng(0); rm = []
for _ in range(20):
    v = rng.normal(size=27) + 1j * rng.normal(size=27); v /= np.linalg.norm(v); rm.append(mana(v, 3)[0])
res['random_mana_mean_max'] = [float(np.mean(rm)), float(np.max(rm))]
# reduced states
rho = np.outer(eps, eps.conj()).reshape(3, 9, 3, 9)
r1 = np.einsum('ajbj->ab', rho); res['one_qutrit_marginal_maximally_mixed'] = bool(np.allclose(r1, np.eye(3) / 3))
# best product-stabilizer overlap: single-qutrit stabilizer states (12 of them)
stabs = []
for a, b in [(0, 1), (1, 0), (1, 1), (1, 2)]:
    vals, vecs = np.linalg.eig(D(a, b))
    for k in range(3): stabs.append(vecs[:, k] / np.linalg.norm(vecs[:, k]))
best = max(abs(np.vdot(np.kron(np.kron(s1, s2), s3), eps)) ** 2 for s1 in stabs for s2 in stabs for s3 in stabs)
res['max_product_stabilizer_fidelity'] = float(best)
# logical basis of the code stabilised by XXX and ZZZ
def ket(*idx):
    v = np.zeros(27, complex); v[9 * idx[0] + 3 * idx[1] + idx[2]] = 1; return v
L0 = (ket(0, 0, 0) + ket(1, 1, 1) + ket(2, 2, 2)) / np.sqrt(3)
L1 = (ket(0, 1, 2) + ket(1, 2, 0) + ket(2, 0, 1)) / np.sqrt(3)
L2 = (ket(0, 2, 1) + ket(1, 0, 2) + ket(2, 1, 0)) / np.sqrt(3)
enc_strange = (L1 - L2) / np.sqrt(2)
res['aharonov_equals_encoded_strange_state'] = bool(np.allclose(enc_strange, eps))
res['code_dimension'] = int(round(np.real(np.trace((np.eye(27) + np.kron(np.kron(X, X), X) + np.linalg.matrix_power(np.kron(np.kron(X, X), X), 2)) @ (np.eye(27) + np.kron(np.kron(Z, Z), Z) + np.linalg.matrix_power(np.kron(np.kron(Z, Z), Z), 2))) / 9)))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12884i_aharonov_yukawa_magic.json'), 'w'), indent=1)
