"""Multiplicity-aware search using the exact Pass 12982 input sample."""
import itertools, json, math, os, io, contextlib
from collections import Counter, defaultdict
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); res = {}
G = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}; src = open(os.path.join(ROOT, "analysis", "toe_pass12981_yukawa.py"), encoding="utf-8").read().split("rows = []\nfor s in (1, -1):")[0].replace("len(good_pairs) < 40", "len(good_pairs) < 6")
with contextlib.redirect_stdout(io.StringIO()): exec(src, G)
store, idx, good_pairs, singlets, SH = (G[k] for k in ("store", "idx", "good_pairs", "singlets", "SH"))

from pathlib import Path
out=[]
for m,(k,q) in enumerate(good_pairs[:6]):
    A,_=singlets(k,q,SH[m%len(SH)][0],1)
    count={t:sum(int(v) for loc,v in occ) for t,occ in A.items()}
    tri=set()
    for a,b in itertools.combinations_with_replacement(A,2):
        c=tuple(-np.array(a)-np.array(b))
        if c in A:tri.add(tuple(sorted((a,b,c))))
    # For copy-blind W, all terms have zero derivative when each contributing
    # pair has a vanishing sum of copies. Require three repeated weights.
    usable=[t for t in sorted(tri) if len(set(t))==3 and min(count[w] for w in t)>=2]
    w0=usable[0] if usable else []
    if w0: assert not np.sum(w0,0).any()
    row=dict(model=m,fields=sum(count.values()),weights=len(A),neutral=len(tri),multi=len(usable),witness=[dict(w=list(map(int,t)),copies=count[t]) for t in w0])
    print(m,len(tri),len(usable),flush=True)
    out.append(row)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
