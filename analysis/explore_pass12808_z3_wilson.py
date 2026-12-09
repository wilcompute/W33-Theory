r"""Pass 12808 (2'): trinification as the centraliser of an order-3 torus element (a Z3 Wilson line).
Torus elements t = exp(2 pi i lambda/3) with lambda in the weight (= coweight, simply laced) lattice; alpha(lambda) = sum_i alpha_i n_i for
lambda = sum n_i omega_i.  Centraliser roots: alpha . n = 0 (mod 3).  Enumerate n in (Z_3)^6 (729 classes), classify centralisers, and match
those of type A2^3 (18 roots) to the 40 trinification root systems.
usage: py -3 analysis/explore_pass12808_z3_wilson.py"""
import itertools, json, os, importlib.util, io, contextlib
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
spec = importlib.util.spec_from_file_location("tri", os.path.join(HERE, "explore_pass12805_e6_trinification.py")); tri = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(tri)
roots, rootsets = tri.roots, tri.rootsets
tri_sets = {frozenset(r): t for t, r in enumerate(rootsets)}
sizes = Counter(); per_tri = Counter()
for n in itertools.product(range(3), repeat=6):
    C = frozenset(i for i, a in enumerate(roots) if int(a @ np.array(n)) % 3 == 0)
    sizes[len(C)] += 1
    if C in tri_sets: per_tri[tri_sets[C]] += 1
out = dict(n_elements=729, centraliser_size_histogram={str(k): v for k, v in sorted(sizes.items())}, trinifications_realised=len(per_tri),
           elements_per_trinification=sorted(set(per_tri.values())))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12808_z3_wilson.json"), "w"), indent=1)
print(out)
