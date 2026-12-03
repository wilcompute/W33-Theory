"""Repeat independent chains and report physical-window diagnostics."""
import json
import math
import statistics
import subprocess
import sys
from pathlib import Path

SEEDS = (117, 709, 337, 1501, 4519, 2191, 611, 203)
METHODS = ("single", "blocks", "anchor16", "anchor64", "refresh")
HERE = Path(__file__).resolve().parent

def replay():
    for L in (2, 4, 5):
        with (HERE / f"flux_block_runs_L{L}.jsonl").open("w") as f:
            for seed in SEEDS:
                for method in METHODS:
                    n_steps = 250_000 if method in ("single", "anchor16", "anchor64") else 75_000
                    result = json.loads(subprocess.check_output(
                        ["node", str(HERE / "flux_block_replay.js"), str(L), str(n_steps), str(seed), method]))
                    result["seed"] = seed
                    print(json.dumps(result, separators=(",", ":")), file=f, flush=True)

def report():
    records = [json.loads(line) for L in (2, 4, 5)
               for line in (HERE / f"flux_block_runs_L{L}.jsonl").read_text().splitlines()]
    def cpu(r): return (r["cpu"]["user"]+r["cpu"]["system"])/1e6
    print("L method nseeds cpu_s tours tours/cpu_s W1 W2 sd_W1 sd_W2 steps")
    for L in (2,4,5):
        for method in METHODS:
            c=[r for r in records if r["L"]==L and r["method"]==method]
            if not c: continue
            t=sum(map(cpu,c)); tours=sum(r["roundtrips"] for r in c)
            endpoint=[r["ans"][-1] for r in c]
            counts=[sum(r["totals"][w] for r in endpoint) for w in range(3)]
            lam=c[0]["lambda"]; n=c[0]["nmax"]
            values=[math.log(counts[w]/counts[0])+n*math.log(lam[w]/lam[0]) if counts[w] and counts[0] else float("nan") for w in (1,2)]
            sd=[]
            for w in (1,2):
                v=[r["logR"][w] for r in endpoint if r["logR"][w] is not None]
                sd.append(statistics.stdev(v) if len(v)>1 else float("nan"))
            print(L, method, len(c), f"{t:.2f}", tours, f"{tours/t:.2f}",
                  *(f"{x:.5f}" for x in values+sd), sum(r["steps"] for r in c))
    print("Anchor16 endpoint and interior-window sector log ratios. In parentheses: valid-seed SD.")
    for L in (2,4,5):
        c=[r for r in records if r["L"]==L and r["method"]=="anchor16"]
        if not c: continue
        for i in range(len(c[0]["ans"])):
            n=c[0]["ans"][i]["n"]; lam=c[0]["lambda"]
            endpoints=[r["ans"][i] for r in c]
            counts=[sum(r["totals"][w] for r in endpoints) for w in range(3)]
            tag=[]
            for w in (1,2):
                x=math.log(counts[w]/counts[0])+n*math.log(lam[w]/lam[0]) if counts[w] and counts[0] else float("nan")
                v=[r["logR"][w] for r in endpoints if r["logR"][w] is not None]
                tag.append(f"{x:+.6f} ({statistics.stdev(v) if len(v)>1 else float('nan'):.3g})")
            print(f"L={L} n={n}: "+", ".join(tag)+" counts="+str(counts))
if __name__ == "__main__":
    if "--run" in sys.argv: replay()
    report()
