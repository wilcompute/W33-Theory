import itertools as it, numpy as np, json,networkx as nx
from collections import Counter
from pathlib import Path
d=json.loads(Path(__file__).with_name("reye_intersections.json").read_text())[0]
G=nx.Graph()
G.add_edges_from((i,j+12) for j,t in enumerate(d) for i in t)
P=[tuple(m[i] for i in range(12)) for m in nx.isomorphism.GraphMatcher(G,G).isomorphisms_iter()]
print('Aut',len(P),flush=True)
# invariant partitions into pairs with triangles projecting to K4 boundaries
from itertools import combinations
def pairs(s):
 if not s: yield ();return
 i=min(s)
 for j in sorted(s-{i}):
  for p in pairs(s-{i,j}):yield ((i,j),)+p
D=Counter()
for p in pairs(set(range(12))):
 f={i:j for j,pair in enumerate(p) for i in pair}
 b=Counter(tuple(sorted(f[i] for i in t)) for t in d)
 if len(b)==4 and set(b.values())=={4} and all(len(set(k))==3 for k in b):
  st=[g for g in P if all(f[g[i]]==f[g[j]] for i,j in p)]
  D[len(st)]+=1
print('pairings',D)
assert D=={192:3}
