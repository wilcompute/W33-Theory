"""Exact synthetic umbrella and exchange sanity tests; no stochastic data."""
from fractions import Fraction as F
import numpy as np
from itertools import permutations
from analyze import fit
# Three frozen paths with target multipliers 1, 2 and 4 at unit strength.
u=[F(1),F(2),F(4)]
s=[0,1,2]
P=list(permutations(s))
w={p:np.prod([u[i]**p[i] for i in range(3)]) for p in P}
for a in P:
 for k in (0,1):
  b=list(a);i,j=b.index(k),b.index(k+1);b[i],b[j]=b[j],b[i];b=tuple(b)
  ab=u[i]**(b[i]-a[i])*u[j]**(b[j]-a[j])
  assert ab==w[b]/w[a]
  assert w[a]*min(1,ab)==w[b]*min(1,1/ab)
# Synthetic cell masses: exact tilted stationary expected counts, not equal row totals.
sizes=5*np.arange(15)+10
B=np.log(np.array([2,3,4,1,2]*3))
counts=[(sizes*np.rint(np.exp(k*B)).astype(int)).tolist() for k in s]
obj=dict(L=2,N=64,T=counts,strengths=s,anchorUnits=B.tolist(),lam=[1.83,1.795,1.70])
z=np.log(sizes.reshape(5,3))
v=np.asarray(obj['lam'])*np.exp(np.diff(z,axis=0)/16)
truth=(24*(v[:,:1]-v[:,1:])).flatten()
assert max(abs(fit([obj])-truth))<5e-7
obj['strengths']=[1,1,1]
obj['T']=[counts[1]]*3
assert max(abs(fit([obj])-truth))<5e-7
print('Exact rational exchange flow and synthetic reweighting: passed')
