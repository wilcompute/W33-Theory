r"""Pass 12781 (consistency): generation structure of the code-allowed four-field operators in the three-generation [[45,3,3]] code.
The single-generation code allows only charged-scalar Yukawa-pair operators (Pass 12779).  b -> c tau nu needs the generation-mixing
(Q_2 d^c_3)(L_3 e^c_3)^dag structure; if the family-weighted checks forbid every off-diagonal generation pattern, the R(D) hook is dead.
Enumerate gauge-neutral, Delta B = 0 weight-4 monomials of the mixed types (Q d^c ~L ~e^c), (L Q e^c u^c), (Q d^c ~Q ~d^c), (Q Q d^c u^c)
across generations, check all 8 c-weighted rows, and list the allowed generation patterns.
usage: py -3 analysis/explore_pass12781_flavour4.py"""
import json, os, io, contextlib, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12781_rpvflavour.py"), encoding="utf-8").read().split("types = {")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12781_rpvflavour.py"), "__name__": "r"}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G)
S, site_field, site_gen, site_q, fam, c45 = G["S"], G["site_field"], G["site_gen"], G["site_q"], G["fam"], G["c45"]
B3 = np.array([1 if f == "Q" else (-1 if f in ("u^c", "d^c") else 0) for f in site_field])
types = {"(Q d^c)(L e^c)^dag": [("Q", 1), ("d^c", 1), ("L", -1), ("e^c", -1)],
         "(L e^c)(Q u^c)": [("L", 1), ("Q", 1), ("e^c", 1), ("u^c", 1)],
         "(Q d^c)(Q d^c)^dag": [("Q", 1), ("d^c", 1), ("Q", -1), ("d^c", -1)],
         "(Q u^c)(Q d^c)": [("Q", 1), ("Q", 1), ("d^c", 1), ("u^c", 1)]}
out = {}
for tname, spec in types.items():
    allowed = set(); total = set()
    pools = [[i for i, f in enumerate(site_field) if f == ft] for ft, _ in spec]
    for combo in itertools.product(*pools):
        if len(set(combo)) < 4: continue
        v = np.zeros(45, int)
        for (ft, sg), i in zip(spec, combo): v[i] += sg
        if np.abs(v @ site_q).max() > 1e-9 or (v @ B3) != 0: continue
        key = tuple(site_gen[i] for i in combo); total.add(key)
        if not ((S @ v) % 3).any(): allowed.add(key)
    offdiag = sorted(k for k in allowed if len(set(k)) > 1)
    out[tname] = dict(neutral_patterns=len(total), allowed=sorted(allowed), allowed_offdiagonal=offdiag)
    print(f"{tname}: {len(allowed)} allowed generation patterns of {len(total)} neutral; off-diagonal allowed: {offdiag[:12]}{' ...' if len(offdiag) > 12 else ''}", flush=True)
bctaunu = (1, 2, 2, 2)                                   # (Q_2 d^c_3)(L_3 e^c_3)^dag in 0-based generation labels: Q gen 1 (2nd), d gen 2, L gen 2, e gen 2
out["b_to_c_tau_nu_pattern_allowed"] = bctaunu in set(out["(Q d^c)(L e^c)^dag"]["allowed"])
print("(Q_2 d^c_3)(L_3 e^c_3)^dag allowed:", out["b_to_c_tau_nu_pattern_allowed"], flush=True)
json.dump({k: (v if not isinstance(v, dict) else {kk: [list(x) for x in vv] if isinstance(vv, list) else vv for kk, vv in v.items()}) for k, v in out.items()},
          open(os.path.join(ROOT, "data", "explore_pass12781_flavour4.json"), "w"), indent=1)
