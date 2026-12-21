"""Single logical Pauli displacements followed by the flag projector."""
from logical_lift import data
from marked_peres import words
from pathlib import Path
from collections import Counter
import json
import numpy as np

root=Path(__file__).parent
V=words(6)
_,B,Q=data()
labels=json.loads((root/'flag_register.json').read_text())['register']
rays=np.array(json.loads((root/'marked_peres.json').read_text())['rays'])
tag=3**np.arange(6)
free=np.zeros(729,int)
free[np.array(labels)@tag]=1
A=np.stack([words(3)@q%3 for q in Q])
L=free[((V[:,None,None,:]+A)%3)@tag].sum(2)
assert L.max()==8 and (L[0]==0).all()
optimal=V[L.min(1)==8]
assert len(optimal)==36
orth=rays@rays.T==0
ranks=Counter()
for x in optimal:
    W=np.zeros((24,729),int)
    np.put_along_axis(W,((x+A)%3)@tag,1,1)
    H=(W*free)@W.T
    assert 4 in H[orth]
    assert Counter((W*free).sum(0)[free!=0])=={0:128,2:48,6:16}
    ranks[int(np.linalg.matrix_rank(H))]+=1
print(json.dumps(dict(shifts=optimal.tolist(),peak="8/27",physical_example=(optimal[0]@B%3).tolist(),
                     histogram=dict(Counter(map(int,L.min(1)))),used=64,rank_numeric=ranks)))
