"""Can a charge conjugation sign rescue the simultaneous C3 on the four triples?"""
from itertools import product
from pathlib import Path
from collections import Counter
import numpy as np
import json
from marked_peres import words

data=json.loads(Path(__file__).with_name('marked_peres.json').read_text())
result=[]
for i in data['ray_code_ids']:
    a=np.array([list(map(int,r)) for r in data['generators'][i]])
    w=words(6)@a%3
    signs=w[(w!=0).all(1)]
    # Image of ones must be a full-support word, and every cycle product must be +1.
    signs=signs[(signs.reshape(-1,4,3).prod(2)%3==1).all(1)]
    maps=[]
    for shift in product([1,-1],repeat=4):
        p=[3*j+(k+shift[j])%3 for j in range(4) for k in range(3)]
        for s in signs:
            if not ((a[:,p]*s)@a.T%3).any():maps.append((shift,s.tolist()))
    result.append(dict(id=i,count=len(maps),maps=maps))
hist=Counter(tuple(shift) for r in result for shift,s in r["maps"])
assert hist==Counter(product([1,-1],repeat=4))
assert Counter(r["count"] for r in result)=={0:16,2:8}
print(json.dumps(result))
