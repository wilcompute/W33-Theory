"""Minimal native context control; prior exact Heawood matching dictionary frozen."""
import json
from itertools import combinations
from collections import Counter
contexts=[([0, 8], [[0, 1], [2, 3], [4, 7], [5, 6]]), ([0, 9], [[0, 6], [1, 5], [2, 4], [3, 7]]), ([0, 10], [[0, 4], [1, 7], [2, 6], [3, 5]]), ([0, 12], [[0, 3], [1, 2], [4, 5], [6, 7]]), ([1, 9], [[0, 4], [1, 3], [2, 6], [5, 7]]), ([1, 10], [[0, 2], [1, 5], [3, 7], [4, 6]]), ([1, 11], [[0, 7], [1, 6], [2, 3], [4, 5]]), ([1, 13], [[0, 1], [2, 5], [3, 4], [6, 7]]), ([2, 7], [[0, 1], [2, 4], [3, 6], [5, 7]]), ([2, 10], [[0, 3], [1, 6], [2, 7], [4, 5]]), ([2, 11], [[0, 2], [1, 4], [3, 7], [5, 6]]), ([2, 12], [[0, 5], [1, 7], [2, 6], [3, 4]]), ([3, 8], [[0, 3], [1, 2], [4, 6], [5, 7]]), ([3, 11], [[0, 6], [1, 7], [2, 5], [3, 4]]), ([3, 12], [[0, 2], [1, 3], [4, 7], [5, 6]]), ([3, 13], [[0, 7], [1, 6], [2, 4], [3, 5]]), ([4, 7], [[0, 5], [1, 7], [2, 3], [4, 6]]), ([4, 9], [[0, 3], [1, 4], [2, 5], [6, 7]]), ([4, 12], [[0, 7], [1, 5], [2, 4], [3, 6]]), ([4, 13], [[0, 4], [1, 3], [2, 7], [5, 6]]), ([5, 7], [[0, 6], [1, 3], [2, 7], [4, 5]]), ([5, 8], [[0, 7], [1, 4], [2, 6], [3, 5]]), ([5, 10], [[0, 1], [2, 5], [3, 6], [4, 7]]), ([5, 13], [[0, 5], [1, 2], [3, 7], [4, 6]]), ([6, 7], [[0, 2], [1, 4], [3, 5], [6, 7]]), ([6, 8], [[0, 6], [1, 5], [2, 7], [3, 4]]), ([6, 9], [[0, 5], [1, 6], [2, 3], [4, 7]]), ([6, 11], [[0, 4], [1, 2], [3, 6], [5, 7]])]
def mask(e):return sum(1<<i for i in e)
def cm(a):return min(a,a^255)
axes=[{cm(mask(e+f)) for e,f in combinations(m,2)} for _,m in contexts]
def closure(S):
 S=set(S)
 while True:
  new=S|{cm(a^b) for a,b in combinations(S,2) if (a&b).bit_count()%2}
  if new==S:return S
  S=new
counts={}
winning=[]
for n in (1,2,3):
 c=Counter()
 for ids in combinations(range(28),n):
  q=set().union(*(axes[i] for i in ids));C=closure(q)
  c[len(C)]+=1
  if len(C)==63:
   assert all(any((a&b).bit_count()%2 for b in q) for a in q)
   winning.append([contexts[i][0] for i in ids])
 counts[n]=dict(sorted(c.items()))
assert counts[2].get(63,0)==0 and counts[3][63]==504
assert [[0,12],[1,13],[2,7]] in winning
print(json.dumps({'census':counts,'winning_example':[[0,12],[1,13],[2,7]],'winning_triples':winning},indent=2))
