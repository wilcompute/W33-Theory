r"""Pass 12779 (5b): the charged-scalar theorem.  Every gauge-neutral, Delta B = 0, four-field operator (v in {-1,0,1}^15, weight 4) is
classified by (a) code-allowed or not and (b) its factorisations into two colour-singlet Yukawa pairs (one SU(2) doublet + one singlet each),
recording the electric charges of the pairs.  Claim tested exhaustively: allowed <=> some factorisation into two pairs of charge +-1
(charged-scalar exchange); vector-current operators (no Yukawa factorisation) and neutral-pair-only components are forbidden.
usage: py -3 analysis/explore_pass12779_charged.py"""
import json, os, io, contextlib
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12777_baryon.py"), encoding="utf-8").read().split("mons = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12777_baryon.py"), "__name__": "y"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
q, B3, charges, names = G["q"], G["B3"], G["charges"], G["names"]
qi = np.round(q * 6).astype(np.int64); QK, cc = charges(None)
Qem = q[:, 0] + q[:, 1]; col = q[:, 2:]; doublet = {"Q", "L"}
stats = Counter(); violations = 0; total = 0
for hi in range(3 ** 5):
    top = np.array([(hi // 3 ** (4 - j)) % 3 for j in range(5)]) - 1
    lo = np.indices([3] * 10).reshape(10, -1).T - 1
    V = np.hstack([np.tile(top, (lo.shape[0], 1)), lo]).astype(np.int64)
    V = V[~((V @ qi).any(1))]; V = V[((V != 0).sum(1) == 4) & ((V @ B3) == 0)]
    for v in V:
        idx = [i for i in range(15) if v[i]]; s = {i: int(v[i]) for i in idx}
        typ = " ".join(sorted(("~" if s[i] < 0 else "") + names[i] for i in idx))
        al = not ((QK @ v) % 3).any(); found = set(); a = idx[0]
        for b in idx[1:]:
            rest = [i for i in idx if i not in (a, b)]; ok = True; pc = []
            for (x, y) in ((a, b), tuple(rest)):
                if not ((names[x] in doublet) ^ (names[y] in doublet)) or not np.allclose(s[x] * col[x] + s[y] * col[y], 0):
                    ok = False; break
                pc.append(abs(round(float(s[x] * Qem[x] + s[y] * Qem[y]), 6)))
            if ok: found.add(tuple(sorted(pc)))
        charged = (1.0, 1.0) in found
        total += 1; violations += int(al != charged)
        stats[(typ, al, "charged" if charged else ("neutral-only" if found else "no Yukawa factorisation"))] += 1
rows = [dict(type=k[0], allowed=k[1], channel=k[2], count=n) for k, n in sorted(stats.items())]
for r_ in rows: print(f"{r_['type']:24s} allowed={r_['allowed']!s:5s} {r_['channel']:24s} {r_['count']}", flush=True)
print(f"theorem 'allowed <=> charged Yukawa-pair factorisation': {total} operators, {violations} violations", flush=True)
json.dump(dict(rows=rows, total=total, violations=violations), open(os.path.join(ROOT, "data", "explore_pass12779_charged.json"), "w"), indent=1)
