"""Charge compatibility for exchange channels. Include interaction energy in the measured spectrum."""
import json,numpy as np
from itertools import combinations
def check(n):
    I=np.eye(n)
    pairs=[(i,j) for i in range(n) for j in range(i,n)]
    rows=[I[0]]
    for (i,j),(k,l) in combinations(pairs,2):
        if i+j==k+l:rows.append(I[i]+I[j]-I[k]-I[l])
    R=np.array(rows)
    # Missing exchanges between different parity classes.
    J=np.arange(n)
    restricted=R[(R@(J%2))==0]
    assert np.linalg.matrix_rank(R)==n-1 and not (R@J).any()
    return dict(n=n,all_exchanges=n-np.linalg.matrix_rank(R).item(),
        parity_restricted=n-np.linalg.matrix_rank(restricted).item(),forbidden=int(len(R)-len(restricted)))
if __name__=='__main__':print(json.dumps([check(n) for n in (4,8,16,24)],indent=2))
