"""Export only anonymous edges. No Albert labels, charges or spinor data travel with them."""
from transition_net import cloud
import json,numpy as np
y=cloud();w=np.r_[1,1,1,np.full(24,2)]
z=y[~(y*w@y.T==7).any(1)]
A=z*w@z.T==5
p=np.random.default_rng(3010).permutation(len(z))
print(json.dumps(np.argwhere(np.triu(A[np.ix_(p,p)],1)).tolist()))
