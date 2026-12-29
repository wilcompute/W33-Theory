"""Check a signed matter response against the canonical stress tensor in port variables."""
import numpy as np,json
from ports import V,lift,moments,construct
from bonds import signed
rng=np.random.default_rng(29)
w=rng.uniform(.05,.12,(64,16))
s=rng.normal(0,.04,(64,16))
s[:,0]=.23
p=construct(w,s)
p=signed(p)
u=rng.normal(size=(64,4))
def matter(q):
    K,J=moments(q)
    v=np.sum((q*(u@V.T)[...,None])**2,axis=(1,2))
    c=(u*J).sum(-1)**2/np.einsum('ni,nij,nj->n',J,np.linalg.inv(K),J)
    return c-v/2
g=lift(*moments(p))
U=np.linalg.inv(g)
volume=np.sqrt(-np.linalg.det(g))
raised=np.einsum('nij,nj->ni',U,u)
stress=np.einsum('ni,nj->nij',raised,raised)-.5*U*np.sum(u*raised,axis=1)[:,None,None]
identity=np.max(abs(matter(p)+.5*volume*np.sum(u*raised,axis=1)))
err=0
for k in range(16):
    for j in range(2):
        q=p.astype(complex)
        q[:,k,j]+=1.e-20j
        dg=lift(*moments(q)).imag*1e20
        err=max(err,np.max(abs(matter(q).imag*1e20-.5*volume*np.einsum('nij,nij->n',stress,dg))))
assert identity<1.e-12 and err<1.e-10
print(json.dumps(dict(identity=identity,variation=err,probes=64*32)))
