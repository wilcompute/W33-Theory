import itertools as it,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
def solve(vertices,edges):
    bits=np.arange(2**vertices)
    # diagonalize in the original Z basis, align by weak transverse X
    z=np.array([1-2*((bits>>i)&1) for i in range(vertices)],float)
    h=csr_matrix((len(bits),len(bits)),dtype=float)
    def flip(i,v):
        return csr_matrix((np.broadcast_to(v,len(bits)),(bits,bits^i)),shape=h.shape)
    for i,j in edges:
        c=z[i]*z[j]
        h+=flip((1<<i)+(1<<j),-1-.75*c)-diags(c)
    A=sum(flip(1<<i,1) for i in range(vertices))
    out=[]
    for b in [.05,.2,1.]:
        def state(angle):
            H=h-b*(np.cos(angle)*A+np.sin(angle)*diags(z.sum(0)))
            u,v=eigsh(H,k=1,which='SA',tol=1e-12,v0=np.ones(len(bits)))
            return u[0],v[:,0]
        e,v=state(0)
        a=(v@A@v)/vertices
        C=np.mean([np.dot(v**2,z[i]*z[j]) for i,j in edges])
        def rates(angle):
            w=state(angle)[1]**2
            n=1+z
            return np.array([(n@w).mean(),np.mean([np.dot(n[i]*n[j],w) for i,j in edges]),np.mean([np.dot(1+n[i]*n[j]/2-(2-n[i])*(2-n[j])/2,w) for i,j in edges])])
        x=rates(1e-4);y=rates(-1e-4)
        q=(x-y)/.0002/rates(0)
        assert np.allclose(q,[a,2*a/(1+C),2*a],atol=1e-7)
        out.append(dict(b=b,energy=e,polarization=a,Czz=C,signed=q[2]/q[0],q=q[1]/q[0],gamma=q[1]/q[0]-1))
    return out
if __name__=='__main__':
    out={str(n):solve(2**n,[(i,i^(1<<j)) for i in range(2**n) for j in range(n) if i&(1<<j)]) for n in (2,3)}
    print(out['3'])
    (p/'quantum.json').write_text(json.dumps(out,indent=1)+'\n')
