"""Three occupied network modes select flat permutation connections."""
from itertools import permutations,product,combinations
from collections import Counter
import numpy as np,json
from scipy.sparse import coo_matrix,eye,kron
from scipy.sparse.linalg import eigsh
def run():
    I=np.eye(3)
    P=[I[list(p)] for p in permutations(range(3))]
    states=list(product(range(6),repeat=3))
    occ=list(combinations(range(9),3))
    def lift(h):
        A=np.zeros((84,84))
        for i,t in enumerate(occ):
            for j,b in enumerate(t):
                for a in np.flatnonzero(h[:,b]):
                    u=list(t)
                    u[j]=int(a)
                    if len(set(u))<3:continue
                    sign=(-1)**sum(x>y for x,y in combinations(u,2))
                    A[occ.index(tuple(sorted(u))),i]+=sign*h[a,b]
        return A
    blocks=[]
    flat=[]
    counts=Counter()
    for i,j,k in states:
        a,b,c=P[i],P[j],P[k]
        h=np.block([[2*I,-a,-c.T],[-a.T,2*I,-b],[-c,-b.T,2*I]])
        z=int(np.trace(a@b@c))
        e=np.linalg.eigvalsh(h)
        flat.append(z==3)
        counts[z]+=1
        cost={3:0,1:1,0:4*(1-np.cos(2*np.pi/9))}[z]
        assert abs(e[:3].sum()-cost)<1e-12
        assert abs(e[0])<1e-12
        blocks.append(coo_matrix(lift(h)))
    assert counts=={3:36,1:108,0:72}
    from scipy.sparse import block_diag
    H=block_diag(blocks,format='csr')
    D=np.array([[int(np.trace(a@b.T)==1) for a in P] for b in P])
    L=3*np.eye(6)-D
    G=sum(kron(kron(L if i==0 else eye(6),L if i==1 else eye(6)),L if i==2 else eye(6)) for i in range(3))
    B=kron(G,eye(84),format='csr')
    out=[]
    for t in [.05,.2,.6]:
        val,v=eigsh(H+t*B,k=1,which='SA',tol=1e-10,v0=np.random.default_rng(123).normal(size=H.shape[0]))
        residual=np.linalg.norm((H+t*B)@v-val*v)
        assert residual<1e-8
        p=float((v.reshape(216,-1)[flat]**2).sum())
        out.append(dict(hopping=t,energy=float(val[0]),flat=p,residual=float(residual)))
    return dict(counts={str(k):v for k,v in counts.items()},ground=out)
if __name__=='__main__':print(json.dumps(run(),indent=2))
