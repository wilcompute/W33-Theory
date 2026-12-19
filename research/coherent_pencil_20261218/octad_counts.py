from itertools import combinations
from collections import Counter
O=[]
for m in range(4096):
 x=0
 for j in range(12):
  if m>>j&1:x^=0xae3<<j
 x|=(x.bit_count()%2)<<23
 if x.bit_count()==8:O.append(x)
assert len(O)==759
print(Counter(tuple(sorted(((a&b).bit_count(),(a&c).bit_count(),(b&c).bit_count()))) for a,b,c in combinations(O,3)))
