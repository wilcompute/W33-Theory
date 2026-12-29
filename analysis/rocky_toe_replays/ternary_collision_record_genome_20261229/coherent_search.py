import numpy as np,json
from prior_magic_pair import group,pure
from collision import program_map
rng=np.random.default_rng(1278);n=3;g,ad,su,ha,ch=group([3]);P=np.eye(3)[su[0]]
def entropy(x):
 e=np.linalg.eigvalsh(x);e=e[e>1e-14];return -sum(e*np.log2(e))
best=(-1,None,None)
for i in range(24000):
 v=rng.normal(size=3)+1j*rng.normal(size=3);v/=np.linalg.norm(v);r=pure(v)
 A=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2));s=A@A.conj().T;s/=s.trace()
 y=program_map(r,ad,su,s);e=program_map(P@r@P,ad,su,s)
 I=entropy(y)-entropy(e)
 if I>best[0]:best=(I,v,s)
print(best[0],best[1],best[2])
