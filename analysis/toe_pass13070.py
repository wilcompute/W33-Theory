"""Pass 13070, lemma: shortest words in the Clifford generators F (Fourier), Q (quadratic phase) that conjugate the wall group W onto
G162/centre (Pass 13066), and the corresponding symplectic (SL(2,3)) matrices."""
import json, itertools, numpy as np
src = open("analysis/toe_pass13065.py").read().split("O = dict(")[0]; ns = {"__file__": "x"}; exec(src, ns)
W, G, key = ns["W"], ns["G"], ns["key"]
z = np.exp(2j * np.pi / 3); F = np.array([[z ** (i * k) for k in range(3)] for i in range(3)]) / np.sqrt(3); Q = np.diag([z ** (j * j) for j in range(3)])
gens = {"F": F, "Q": Q, "f": np.linalg.inv(F), "q": np.linalg.inv(Q)}
kG = {key(g) for g in G}; found = None
for L in range(0, 7):
    for word in itertools.product("FQfq", repeat=L):
        V = np.eye(3, dtype=complex)
        for c in word: V = V @ gens[c]
        if {key(V @ w @ np.linalg.inv(V)) for w in W} == kG: found = "".join(word) or "identity"; break
    if found: break
print("shortest conjugating word (F = Fourier, Q = quadratic phase, lower case = inverse):", found)
json.dump(dict(word=found), open("data/toe_pass13070.json", "w"))
