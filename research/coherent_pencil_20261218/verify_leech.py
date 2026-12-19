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

import numpy as np,itertools
V=[]
for i,j in combinations(range(24),2):
 for s in [-1,1]:
  x=[0]*24;x[i]=4;x[j]=4*s;V.append(x)
for m in O:
 I=[j for j in range(24) if m>>j&1]
 for u in range(64):
  x=[0]*24
  for i,j in enumerate(I):x[j]=2*(-1)**(((u<<1 | (u.bit_count()%2)<<7)>>i)&1)
  V.append(x)
def word(m):
 x=0
 for j in range(12):
  if m>>j&1:x^=0xae3<<j
 return x|((x.bit_count()%2)<<23)
for m in range(2048):
 for j in range(24):
  x=[(-1)**(word(m)>>k&1) for k in range(24)]
  x[j]*=-3;V.append(x)
V=np.array(V,dtype=np.int16)
assert len(V)==98280
p=V@V[0]
for t in (0,8,16):
 q=V@V[np.where(p==t)[0][0]]
 print(t,Counter(zip(abs(p).tolist(),abs(q).tolist(),np.sign(t*p*q).tolist())).get((16,16,0)),sum((abs(p)==8)&(abs(q)==8)&(np.sign(t*p*q)==(1 if t==8 else -1))))

