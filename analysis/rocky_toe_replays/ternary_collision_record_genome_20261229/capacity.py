"""Physical collision can have positive single-letter coherent information despite serial two-step EB."""
import numpy as np,json
from prior_magic_pair import group
from collision import program_map
rng=np.random.default_rng(778);g,ad,su,ha,ch=group([3]);P=np.eye(3)[su[0]]
def entropy(x):
 e=np.linalg.eigvalsh(x);return -sum(z*np.log2(z) for z in e if z>1e-13)
best=(-1,None,None)
for i in range(15000):
 v=rng.integers(-2,3,size=3)+1j*rng.integers(-2,3,size=3)
 if np.dot(v.conj(),v)==0:continue
 r=np.outer(v,v.conj());r/=r.trace()
 A=rng.integers(-2,3,size=(3,2))+1j*rng.integers(-2,3,size=(3,2))
 s=A@A.conj().T
 if s.trace()==0:continue
 s/=s.trace()
 y=program_map(r,ad,su,s);e=program_map(P@r@P,ad,su,s)
 I=entropy(y)-entropy(e)
 if I>best[0]:best=(I,v,A)
print(best)
