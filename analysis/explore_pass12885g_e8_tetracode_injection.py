r"""Pass 12885g (own idea I3) -- the family Yukawa as magic-state injection into the E8 tetracode stabiliser state.

E8 = A2^4 + tetracode glue (12885e: 240 roots).  Codewords (a, a+b, a+2b, b): the last A2 is the bundle's SU(3) structure group,
b = 0 -> E6 glue (78,1), b = 1 -> (27,3) classes (even permutations), b = 2 -> (27bar,3bar) (odd permutations).
Tetracode state |T> = (1/3) sum_{c in tetracode} |c1 c2 c3 c4>  (a 4-qutrit stabiliser state: the tetracode is self-dual).
Claim: projecting the bundle qutrit onto the strange state |S> = (|1> - |2>)/sqrt2 gives exactly the Levi-Civita / Aharonov
Yukawa state on the three family qutrits, i.e. Yukawa = <S|_bundle |T_E8>: a stabiliser (zero-magic) E8 state plus one injected
strange state.  Checks: mana(|T>) = 0, projection equals eps/|eps|, success probability, and mana bookkeeping."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12884i_aharonov_yukawa_magic.py')).read().split("eps = np.zeros(27, complex)")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12884i_aharonov_yukawa_magic.py')}; exec(src, g)
mana = g['mana']
T = np.zeros(81, complex)
code = set()
for a, b in itertools.product(range(3), repeat=2):
    c = (a % 3, (a + b) % 3, (a + 2 * b) % 3, b % 3); code.add(c)
    T[27 * c[0] + 9 * c[1] + 3 * c[2] + c[3]] = 1
T /= np.linalg.norm(T)
res = dict(tetracode_size=len(code), self_dual=all(sum(x * y for x, y in zip(c1, c2)) % 3 == 0 for c1 in code for c2 in code))
res['mana_tetracode_state'] = mana(T, 4)[0]
S = np.array([0, 1, -1]) / np.sqrt(2)
proj = np.einsum('abcd,d->abc', T.reshape(3, 3, 3, 3), S.conj()).reshape(27)
prob = float(np.vdot(proj, proj).real); proj_n = proj / np.sqrt(prob)
eps = np.zeros(27, complex)
for a, b, c in itertools.permutations(range(3)):
    eps[9 * a + 3 * b + c] = 1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1
eps /= np.linalg.norm(eps)
res['projection_equals_eps'] = bool(np.isclose(abs(np.vdot(eps, proj_n)), 1.0))
res['overlap'] = float(abs(np.vdot(eps, proj_n)))
res['postselection_probability'] = prob
res['mana_projected'] = mana(proj_n, 3)[0]; res['log5/3'] = float(np.log(5 / 3))
# the other bundle projections: |0> -> GHZ-like adjoint (stabiliser), |1>,|2> -> 27 / 27bar class states
for name, phi in (('bundle_0 (E6 glue)', np.array([1, 0, 0])), ('bundle_1 (27)', np.array([0, 1, 0])), ('bundle_2 (27bar)', np.array([0, 0, 1]))):
    p = np.einsum('abcd,d->abc', T.reshape(3, 3, 3, 3), phi).reshape(27); p /= np.linalg.norm(p)
    res[f'mana_{name}'] = mana(p, 3)[0]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12885g_e8_tetracode_injection.json'), 'w'), indent=1)
