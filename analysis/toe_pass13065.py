"""Pass 13065: is the wall group <D, S, C, J> (Pass 13048) isomorphic to G162/centre?  Compare element-order spectra mod phases with G162
built from its definition: the qutrit clock Z, shift X, the 60-degree rotation acting as a Clifford element of order 6, and the quadratic
phase diag(1, w, w) (Pass 13023), both generated groups taken mod phases.  Also compare commutator subgroup and centre sizes."""
import json, os, itertools
import numpy as np
from collections import Counter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
z = np.exp(2j * np.pi / 3); D = np.diag([z ** j for j in range(3)]); S = np.roll(np.eye(3), 1, axis=0)
J = np.zeros((3, 3))
for j in range(3): J[(-j) % 3, j] = -1
def key(A):
    k = np.argmax(np.abs(A.flatten()) > 1e-6); ph = A.flatten()[k] / abs(A.flatten()[k]); return tuple(np.round((A / ph).flatten(), 5))
def gen(gs, cap=5000):
    G = {key(np.eye(3)): np.eye(3, dtype=complex)}; fr = [np.eye(3, dtype=complex)]
    while fr and len(G) < cap:
        a = fr.pop()
        for g in gs:
            b = g @ a; k = key(b)
            if k not in G: G[k] = b; fr.append(b)
    return list(G.values())
def order(A):
    B = np.eye(3, dtype=complex)
    for n in range(1, 200):
        B = B @ A
        if key(B) == key(np.eye(3)): return n
def profile(G): return dict(sorted(Counter(order(g) for g in G).items()))
# wall group: C with C D C^-1 ~ S, C S C^-1 ~ (DS)^-1
target2 = np.linalg.inv(D @ S); C = None
for l1, l2 in itertools.product(range(3), range(3)):
    M = np.vstack([np.kron(D.T, np.eye(3)) - np.kron(np.eye(3), z ** l1 * S), np.kron(S.T, np.eye(3)) - np.kron(np.eye(3), z ** l2 * target2)])
    u, s, vh = np.linalg.svd(M)
    if s[-1] < 1e-10: C = vh[-1].conj().reshape(3, 3, order="F"); C = C / abs(np.linalg.det(C)) ** (1 / 3); break
W = gen([D, S, C, J])
# G162 from its definition: clock/shift plus the quadratic phase Dq = diag(1, w, w) and the Fourier/rotation generator
Dq = np.diag([1, z, z]); F = np.array([[z ** (i * k) for k in range(3)] for i in range(3)]) / np.sqrt(3)
G = gen([D, S, Dq, J])
O = dict(wall_size=len(W), wall_profile=profile(W), G162_def_size=len(G), G162_def_profile=profile(G), same_profile=profile(W) == profile(G))
print(json.dumps(O, indent=1, default=str)); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13065.json"), "w"), indent=1, default=str)
kW = {key(g) for g in W}; kG = {key(g) for g in G}
O["Dq_in_wall"] = key(Dq) in kW; O["C_in_G162"] = key(C) in kG; O["identical_sets"] = kW == kG
print("Dq in wall group:", O["Dq_in_wall"], " C in G162:", O["C_in_G162"], " identical as sets:", O["identical_sets"])
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13065.json"), "w"), indent=1, default=str)
