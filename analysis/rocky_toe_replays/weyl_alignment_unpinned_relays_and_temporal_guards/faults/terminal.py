"""Search and verify a compact point-star family separating 130 Z carriers."""
from itertools import combinations
from random import Random
def coord(a): return [(a//3**i)%3 for i in range(4)]
def enc(v): return sum((x%3)*3**i for i,x in enumerate(v))
def canon(a):
 v=coord(a)
 return enc(x*next(z for z in v if z) for x in v)
pts=list(dict.fromkeys(canon(i) for i in range(1,81)))
lines=list(dict.fromkeys(tuple(sorted([a,b]+[canon(enc(x+k*y for x,y in zip(coord(a),coord(b)))) for k in (1,2)])) for a,b in combinations(pts,2)))
assert len(lines)==130
col=[sum(1<<pts.index(p) for p in l) for l in lines]
sep=lambda a: len(set([0]+[m&a for m in col]))==131
mask=(1<<40)-1
r=Random(4054)
for _ in range(3072):
 order=list(range(40));r.shuffle(order); b=(1<<40)-1
 for i in order:
  a=b^(1<<i)
  if sep(a): b=a
 if b.bit_count()<mask.bit_count(): mask=b
assert sep(mask)
print('stars:',mask.bit_count(),[i for i in range(40) if mask>>i&1])
print('distinct signatures including no error:',len(set([0]+[m&mask for m in col])))
print('two-round total support:',2*mask.bit_count()*13)
