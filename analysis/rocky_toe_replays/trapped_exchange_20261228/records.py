"""Graph current versus total one-site linear entropy. Pauli convention."""
import numpy as np,json
from functools import reduce
from itertools import product
P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def kron(a):return reduce(np.kron,a)
def run(ph,edges,defect=0,field=None,t=.001):
    n=len(ph)
    D=np.zeros(n)
    L=np.zeros((n,n))
    H=np.zeros((2**n,2**n),complex)
    for k,(i,j,w) in enumerate(edges):
        angle=ph[j]-ph[i]
        b=np.eye(n)[i]-np.eye(n)[j]
        J=w*np.sin(angle)
        D+=b*J
        L+=np.outer(b,b)*J**2
        for p,a in zip(P,[1,1,np.cos(angle)+(defect if k==0 else 0)]):
            H+=a*w*kron([p if l in (i,j) else np.eye(2) for l in range(n)])
    v=kron([np.array([1,np.exp(1j*t)])/np.sqrt(2) for t in ph])
    if field is None:field=np.zeros(n)
    for i,f in enumerate(field):H+=f*kron([P[2] if l==i else np.eye(2) for l in range(n)])
    E,U=np.linalg.eigh(H)
    def records(t):
        y=(U@(np.exp(-1j*E*t)*(U.conj().T@v))).reshape([2]*n)
        return sum(2*np.linalg.svd(np.moveaxis(y,i,0).reshape(2,-1),compute_uv=False).prod()**2 for i in range(n))
    a,b=records(t),records(2*t)
    var=np.linalg.norm(H@v-np.vdot(v,H@v)*v)**2
    pred=4*(D@L@D+field@L@field)
    if defect:assert abs(a/1e-6-4*(defect*edges[0][2])**2)<.001
    else:
        assert abs(var-D@D-field@field)<1e-10
        assert abs(a/t**4-pred)<.001*(1+pred)
    return dict(variance=var,quartic_if_quiet=pred,entropy_at_t=a,order=np.log2(b/a) if a>1e-24 else None)
if __name__=='__main__':
    ring=[(i,(i+1)%6,1) for i in range(6)]
    ph=np.arange(6)*np.pi/3
    out=[run(ph,ring),run(ph,ring[:-1]),run(ph,ring,.2)]
    for seed in range(6):
        rng=np.random.default_rng(seed)
        out.append(run(rng.normal(size=5),[(i,j,rng.uniform(-1,1)) for i,j in product(range(5),repeat=2) if i<j]))
    print(json.dumps(out,indent=2))
