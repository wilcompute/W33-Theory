"""Pass 13174 A3: free charges.  In the real frame of its own copy every arrow is one of the same 27 real weights.  Charges left = 6 - real rank of the filled arrows (in the frame of the common law);
 free charges (light-like U(1)) = that minus rank of the SU(2), SU(3) left.   Two rules for a meeting: 'full' (arrows add to zero in the complex space, 13173) and 'common' (only the charges of the common law count)."""
import json
from collections import Counter
from itertools import combinations, product
import numpy as np
import toe_pass13173_matter as m
from toe_pass13174_meet import A, order, H, kind, Z
from toe_pass13174_height import left
W = A[4]; G = (W.conj() @ W.T).real; rk = {"SU(3)": 2, "SU(2)": 1}
def law(ix):                                          # indices of the same 27 weights
    ix = sorted(set(ix)); r = np.linalg.matrix_rank(G[np.ix_(ix, range(27))], tol=1e-6); n = left([W[i] for i in ix]); u = 6 - r - sum(rk.get(x, 0) for x in n.split(" x ")); return n + f" + {u} charges"
res = dict(one=dict(Counter(law([i]) for i in range(27))), two_same_kind=dict(Counter(law(p) for p in combinations(H, 2))), two_any=dict(Counter(law(p) for p in combinations(range(27), 2))))
full = [(i, j, k) for i, j, k in product(range(27), repeat=3) if Z(A[4][i] + A[order[1]][j] + A[order[2]][k])]; res["meet_full"] = dict(Counter(law(t) for t in full)); com = [t for t in product(range(27), repeat=3) if Z(W[t[0]] + W[t[1]] + W[t[2]])]; res["meet_common"] = len(com)
Q = [i for i in range(27) if kind[i] == (1, 1, 0)]; q = [i for i in range(27) if kind[i] == (1, 0, 1)]; res["mass_meetings_between_copies_common_rule"] = sum((kind[a], kind[b], kind[c]) == ((1, 1, 0), (1, 0, 1), (0, 1, 1)) for a, b, c in com)
print(json.dumps(res, indent=0)); json.dump(res, open("../data/toe_pass13174_rank.json", "w"), indent=1)
