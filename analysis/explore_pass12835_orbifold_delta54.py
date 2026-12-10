r"""Pass 12835b -- the explicit model's family symmetry inside the W(3,3) vacuum stabiliser.
Families sit at the three fixed points of the third torus (no Wilson line there).  Stringy flavour symmetry of such a
torus (Kobayashi, Nilles, Ploger, Raby, Ratz, hep-ph/0611020): cyclic permutation X of the fixed points, space-group
selection-rule phases Z = diag(1, w, w^2), and the reflection P: j -> -j  =>  Delta(54).
Check: <X, Z, P> (SU(3)-normalised) has order 54 (Delta(27) x| Z2 with centre Z3) and lies in the 648-element qutrit
Clifford group (pass 12835); index 12 = |A4|, i.e. the W(3,3) stabiliser extends the orbifold flavour group by A4.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12835_qutrit_clifford_mixing.py")).read().split("orders = [order(M) for M in G]")[0]
exec(src)
Pm = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex)
def gen_group(gs):
    out = {key(np.eye(3)): np.eye(3)}; fr = [np.eye(3)]
    while fr:
        nx = []
        for A in fr:
            for g in gs:
                B = g @ A; k = key(B)
                if k not in out: out[k] = B; nx.append(B)
        fr = nx
    return out
D54 = gen_group([su3(X), su3(Zc), su3(Pm)])
D27 = gen_group([su3(X), su3(Zc)])
Ckeys = set(group.keys())
res = dict(Delta27_order=len(D27), Delta54_order=len(D54), clifford_order=len(group),
           Delta54_inside_clifford=all(k in Ckeys for k in D54), index=len(group) / len(D54),
           Delta27_nonabelian=not np.allclose(su3(X) @ su3(Zc), su3(Zc) @ su3(X)))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12835_orbifold_delta54.json"), "w"), indent=1)
