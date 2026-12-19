"""Pack disjoint unions of complete signed coordinate orbits including A."""
import numpy as np,json
from scipy.optimize import milp,Bounds,LinearConstraint
d=json.load(open('short_types.json'))
s=np.array(d['sizes'])
n=np.array(list(map(len,d['seeds'])))
A=np.array(d['columns'])
A=A[(A!=s).any(axis=1)]
# Enumerate nondecreasing type lists, no reuse beyond actual supply.
solutions=[]
tr=np.array(d['trivial'])
assert set(tr)=={0,1}
def rec(i,left,x,c):
    if left==0:
        if not c.any():solutions.append(x.copy())
        return
    if np.max(abs(c))>left:return
    for j in range(i,len(n)):
        if tr[j]==0 and s[j]<=left and x[j]<n[j]:
            x[j]+=1
            rec(j,left-s[j],x,c+A[:,j])
            x[j]-=1
for i in np.flatnonzero(tr):
    rec(0,192-s[i],np.eye(len(n),dtype=int)[i],A[:,i])
M=np.array(solutions).T
assert np.all(s@M==192) and not (A@M).any()
opt=milp(-np.ones(M.shape[1]),integrality=1,bounds=Bounds(0,np.inf),constraints=LinearConstraint(M,0,n),options={'mip_rel_gap':0})
assert opt.success
mult=np.rint(opt.x).astype(int)
assert np.all(M@mult<=n)
groups=[]
for bundle in np.repeat(M.T,mult,axis=0):
    groups.append([d['seeds'][i].pop() for i,k in enumerate(bundle) for _ in range(k)])
print(len(solutions),len(groups))
json.dump(dict(types=M.T.tolist(),groups=groups),open('packing.json','w'),indent=2)
