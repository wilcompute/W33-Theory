"""Pass 13164e: births among contemporaries.   Warned by 13163e (a family with very uneven ages usually fails) the world asks its families of like age first (ORDER=ages) instead of the most overdue first (ORDER=late).
Everything else is 13162_births: same seeds, same law, same time on the computer.
usage: ORDER=ages|late  LAG=.05 SLOPE=.8 MASS=1  together.py SEED TMAX LIMIT      |  together.py table"""
import glob
import json
import os
import sys

if __name__ == "__main__":
    if sys.argv[1] == "table":
        out = []
        for f in sorted(glob.glob("../data/toe_pass13164_*_small_*.json")):
            d = json.load(open(f))
            out.append(dict(order=f.split("13164_")[1].split("_")[0], seed=d["seed"], texts=d["texts"], births=d["births"], refused=d["refused"], reached=d["reached"], why=d["why"], repairs=d["sum_of_repairs"], curve=[[r["t"], r.get("texts", r.get("n"))] for r in d["rows"]]))
            print({k: v for k, v in out[-1].items() if k != "curve"})
        json.dump(out, open("../data/toe_pass13164_together.json", "w"), indent=1)
        sys.exit()
    import toe_pass13162_births  # noqa: F401  compiled geometry first
    import toe_pass13160_level as M

    M.L.PASS = "13164_" + os.environ.get("ORDER", "late")
    M.L.top = M.top
    M.L.small(5, int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(os.environ.get("LAG", 0.1)))
