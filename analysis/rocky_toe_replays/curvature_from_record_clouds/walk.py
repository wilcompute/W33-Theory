"""An autonomous coined walk with adjacency and weights fixed by unordered record comparisons."""
from cloud import gram,infer
import numpy as np,json
def coin(F):
    n=len(F)
    f=np.maximum(1-F,0);np.fill_diagonal(f,np.inf)
    r=np.median(np.min(f,axis=1))*5
    A=np.exp(-f/r)
    return np.sqrt(A/A.sum(axis=1)[:,None])
def step(v,c,back=False):
    if back:v=v.T
    v=2*c*np.sum(c*v,axis=1)[:,None]-v
    return v if back else v.T
def trial():
    rng=np.random.default_rng(341)
    x=rng.normal(size=(40,3))*.015
    F=gram(np.vstack([np.zeros(3),x,-x]),[2]*3)
    c=coin(F)
    perm=rng.permutation(len(F))
    reindex=lambda v:v[perm][:,perm]
    r=coin(reindex(F))
    init=np.zeros_like(c);init[0]=c[0]
    v=init.copy();u=reindex(v)
    for _ in range(75):
        v=step(v,c);u=step(u,r)
    err=np.linalg.norm(u-reindex(v))
    ret=float(v[0]@v[0])
    for _ in range(75):v=step(v,c,True)
    val=np.linalg.eigvalsh(F[1:,1:]-F[1:,0,None]-F[None,0,1:]+1)[::-1]
    dim=1+np.argmax(val[:6]/val[1:7])
    assert dim==3 and np.linalg.norm(v-init)<1e-11 and err<1.e-11
    return dict(dimension_gap_estimate=int(dim),curvature=sum(infer(F)[0]),relabel=err,
        reversed=np.linalg.norm(v-init),return_probability=ret)
if __name__=='__main__':print(json.dumps(trial(),indent=2))
