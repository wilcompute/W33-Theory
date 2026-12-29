"""Local history consistency, clock sectors and local probe conditioning."""
import numpy as np,json
from itertools import product
def test():
    n,T=5,3
    rng=np.random.default_rng(13121)
    gates={}
    for t in range(T):
        for i in range(t%2,n-1,2):
            z=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            gates[t,i]=np.linalg.qr(z)[0]
    def legal(c):
        return all((c[i]>t)==(c[i+1]>t) for t,i in gates)
    cuts=list(product(range(T+1),repeat=n))
    def successors(c):
        for i,t in enumerate(c):
            if t==T:continue
            if (t,i-1) in gates:continue
            if (t,i) in gates and c[i+1]!=t:continue
            d=list(c);d[i]+=1
            if (t,i) in gates:d[i+1]+=1
            yield tuple(d)
    def evolve(c):
        x=np.eye(2**n,dtype=complex)[:,0]
        for (t,i),U in gates.items():
            if c[i]>t:
                x=np.einsum('ij,ajb->aib',U,x.reshape(2**i,4,-1)).flatten()
        return x
    def rho(x,i):
        a=np.moveaxis(x.reshape([2]*n),i,0).reshape(2,-1)
        return a@a.conj().T
    start=(0,)*n
    seen={start}
    adj=np.zeros((len(cuts),len(cuts)))
    index={c:i for i,c in enumerate(cuts)}
    for c in cuts:
        for d in successors(c):
            assert legal(c)==legal(d)
            if c in seen:seen.add(d)
            adj[index[c],index[d]]=adj[index[d],index[c]]=1
    from scipy.sparse.csgraph import connected_components
    components=connected_components(adj,directed=False,return_labels=False)
    assert seen==set(filter(legal,cuts))
    err=max(np.linalg.norm(rho(evolve(c),i)-rho(evolve((c[i],)*n),i)) for c in seen for i in range(n))
    assert err<1e-12 and components>1
    return dict(total=len(cuts),legal=len(seen),clock_components=int(components),
                local_error=err,legal_dimension_with_input=1)
if __name__=='__main__':print(json.dumps(test()))
