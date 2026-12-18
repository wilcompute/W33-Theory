"""Compare a quaternionic line and its orthogonal partner, using only disjoint pairs."""
import toe_20261218_quaternion as h
import numpy as np,json
from pathlib import Path
from itertools import permutations
from toe_20261218_triality import U,mesh,drive
cycles=[(0,)+r+(0,) for r in permutations(range(1,10),4) if all(h.H[i,j]>0 for i,j in zip((0,)+r,r+(0,)))]
def hol(c):
    z=h.I
    for i,j in zip(c,c[1:]):z=h.mul(h.links[i,j],z)
    return z
assert len(cycles)==12
assert all(hol(c)[0]==0 for c in cycles)
h.q=[h.star(x) for x in h.q]
h.links={(i,j):h.link(i,j) for i in range(10) for j in range(10)}
assert h.subgroup(-1)==24
assert all(2*hol(c)[0]==h.s.sqrt(6)/8 for c in cycles)
a=cycles[0]
b=next(c for c in cycles if h.mul(hol(c),hol(a))!=h.mul(hol(a),hol(c)))
# Complement is the antipodal map on S4, orientation reversing.
Z=[np.linalg.eigh(np.eye(4)-v@v.conj().T)[1][:,-2:] for v in U]
programs={}
for c in cycles:
    M=np.eye(4)
    for i,j in zip(c,c[1:]):M=drive(i,j)@M
    traces=[np.trace(q.conj().T@M@q).real for q in (U[0],Z[0])]
    assert np.allclose(sorted(traces),[0,np.sqrt(6)/8])
    if c==a:programs={'cycle':c,'other':b,'op':mesh(M),'traces':traces,'bright':[.5+x/4 for x in traces]}
print(programs['cycle'],programs['other'],programs['traces'])
Path(__file__).with_suffix('.json').write_text(json.dumps(programs,indent=2)+'\n')
