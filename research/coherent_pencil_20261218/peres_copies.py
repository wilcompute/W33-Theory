"""Coefficientwise certificate for n >= 2 copies. Uses x=3^(-n)."""
from pathlib import Path
import json
import numpy as np
from marked_peres import reduce_rows

data = json.loads(Path(__file__).with_name("marked_peres.json").read_text())
C = [np.array([list(map(int, r)) for r in data["generators"][i]])
     for i in data["ray_code_ids"]]
d = np.array([[len(reduce_rows(np.vstack([a,b])))-6 for b in C] for a in C])
I = np.eye(24, dtype=int)
A = (d==1).astype(int)
F = I + ((A@A)==2)
S = (d%2==0).astype(int)
X = 1-S
W = 2*I+F-A
# Orthogonal projectors scaled by 24: low, high, frame, signed, uniform
L = 3*(4*I-F+X-2*A)
projs = [L, 6*(4*I-F)-L, 6*F-2*S, S-X, S+X]
assert np.array_equal(sum(projs),24*I)
for i,P in enumerate(projs):
    assert np.array_equal(P,P.T)
    for j,Q in enumerate(projs):
        assert np.array_equal(P@Q,24*P if i==j else 0*I)
assert np.array_equal(24*W,4*L+6*projs[2]+12*projs[3])
assert [int(W[d==k].sum()) for k in range(4)]==[72,-144,72,0]

# Columns are powers x^0,...,x^3. Store twice H for integral coefficients.
p = np.array([1,-2,1,0])
a2 = np.array([0,-1,1,0])
b = np.array([0,0,-1,1])
H2 = np.array([2*i*I+j*(S-F)+2*k*(X-A) for i,j,k in zip(p,a2,b)])
G = np.array([(d==k).astype(int) for k in range(4)])
# G-H eigenvalues: 0,4(x-x^2),0,0,12(x+x^2).
for P,coef in zip(projs,[[0]*4,[0,4,-4,0],[0]*4,[0]*4,[0,12,12,0]]):
    assert np.array_equal((2*G-H2)@P,2*np.array(coef)[:,None,None]*P)
# Environment eigenvalues on each paired ray span and its complement.
assert (p+4*a2+6*b).tolist()==[1,-6,-1,6]
assert (p+4*a2-6*b).tolist()==[1,-6,11,-6]
assert (p-2*a2).tolist()==[1,0,-1,0]
print("All polynomial identities passed.")
