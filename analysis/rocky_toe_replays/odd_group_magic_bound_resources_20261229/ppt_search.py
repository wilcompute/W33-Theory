import numpy as np,json
from magic_pair import group,wigner,pair,pt,pure
rng=np.random.default_rng(7471)
n=3;g,ad,su,ha,ch=group([n])
def realign(R):return R.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n)
def rnorm(R):return np.linalg.svd(realign(R),compute_uv=False).sum()
best=(0,None,None)
for i in range(120000):
 k=1 if i<40000 else 2 if i<80000 else 3
 X=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k))
 rho=X@X.conj().T;rho/=rho.trace()
 w=wigner(rho,ad,su,ha,ch);p=min(1,1/(1-n*n*w.min())) if w.min()<0 else 1
 rho=p*rho+(1-p)*np.eye(n)/n
 R=pair(rho,ad,su);v=rnorm(R)
 if v>best[0]:best=(v,rho,wigner(rho,ad,su,ha,ch))
 if v>1.001:break
v,rho,W=best
print(json.dumps(dict(trials=i+1,realignmentNorm=float(v),densityReal=rho.real.tolist(),densityImag=rho.imag.tolist(),wigner=W.tolist(),rhoMin=float(np.linalg.eigvalsh(rho).min()),PTmin=float(np.linalg.eigvalsh(pt(pair(rho,ad,su),n)).min())),indent=2))
