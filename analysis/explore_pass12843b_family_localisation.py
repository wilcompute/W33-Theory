r"""Pass 12843b -- where do the quark doublets of the two three-family Z6-II orbifolder models (pass 12818 scan) live?
Parses 'print summary of fixed points no U1s' dumps (analysis/orbifolder_runs/M2317_fp.log, M4987_fp.log)."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
out = {}
for lab in ("M2317", "M4987"):
    txt = open(os.path.join(HERE, "orbifolder_runs", f"{lab}_fp.log"), encoding="utf-8", errors="replace").read()
    blocks = re.split(r"\n\s*-{20,}\n\s*sector:", txt)[1:]
    Q = []
    for b in blocks:
        kl = re.search(r"\(k,l\)\s*=\s*\((\d+),\s*(\d+)\)", b); fp = re.search(r"fixed point:\s*(\S+)", b)
        na = re.search(r"n_a\s*=\s*\(([^)]*)\)", b); vl = re.search(r"V_loc = (\([^)]*\)),\s*(\([^)]*\))", b)
        for mult, rep in re.findall(r"^\s*(\d+) \(\s*(-?3),\s*2,", b, re.M):
            Q.append(dict(k=int(kl.group(1)), l=int(kl.group(2)), fixed_point=fp.group(1) if fp else None,
                          n=[int(v) for v in na.group(1).split(",")] if na else None,
                          V_loc=(vl.group(1) + vl.group(2)) if vl else None, mult=int(mult), rep="(3,2)" if rep == "3" else "(3bar,2)"))
    out[lab] = dict(doublets=Q, net=sum(q["mult"] * (1 if q["rep"] == "(3,2)" else -1) for q in Q))
    print(lab, out[lab]["net"], [(q["k"], q["fixed_point"], q["n"], q["rep"]) for q in Q])
out["M2317"]["structure"] = "1 untwisted + 2 in T(5,0) at fixed points differing only in n6 (SU(2)^2 torus) with identical V_loc: degenerate pair (D4-like), 2+1"
out["M4987"]["structure"] = "untwisted + T(4,0) x2 (differ on the G2 torus, identical V_loc) + T(5,0), minus one (3bar,2) in T(2,0): light families from three inequivalent sectors"
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12843b_family_localisation.json"), "w"), indent=1)
