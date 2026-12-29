import numpy as np,json
from magic_pair import group,wigner,pair,pt
rng=np.random.default_rng(111);n=3;g,ad,su,ha,ch=group([n]);best=(0,None)
def cn(r):
    vals=[abs(np.sum(r[np.arange(3),ad[np.arange(3),a]]*ch[b])) for a,b in [(0,1),(1,0),(1,1),(1,2)]]
    return (1+2*sum(vals))/3
for i in range(35000):
 k=1 if i<22000 else 2
 A=rng.normal(size=(n,k))+1j*rng.normal(size=(n,k));r=A@A.conj().T;r/=r.trace()
 W=wigner(r,ad,su,ha,ch);p=min(1,1/(1-9*W.min())) if W.min()<0 else 1
 r=.985*(p*r+(1-p)*np.eye(3)/3)+.015*np.eye(3)/3
 # integer matrix exact trace
 ri=np.round(100*r.real).astype(int);ii=np.round(100*r.imag).astype(int);ri[2,2]=100-ri[0,0]-ri[1,1];r=(ri+1j*ii)/100
 if np.linalg.eigvalsh(r).min()<=1e-5 or wigner(r,ad,su,ha,ch).min()<=.001:continue
 v=cn(r)
 if v>best[0]:best=(v,r)
r=best[1];R=pair(r,ad,su);W=wigner(r,ad,su,ha,ch);realign=R.reshape(3,3,3,3).transpose(0,2,1,3).reshape(9,9)
print(best[0],r,W,np.linalg.eigvalsh(r),np.linalg.svd(realign,compute_uv=False))
print('c magnitudes',[abs(np.sum(r[np.arange(3),ad[np.arange(3),a]]*ch[b])) for a,b in [(0,1),(1,0),(1,1),(1,2)]])
