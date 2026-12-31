"""Independent physical construction from antisymmetric tensors, then direct partial traces."""
from singlet import A,B,outer,np,permutations,combinations,product,json,sqrt
from scipy.linalg import helmert
def basis(d):
    n=6
    # Singlets as products of 2 Levi-Civita tensors for color or 3 for weak.
    eps=np.zeros([d]*d)
    for t in permutations(range(d)):
        eps[t]=(-1)**sum(i>j for i,j in combinations(t,2))
    raw=eps.ravel()
    for _ in range(n//d-1):raw=np.kron(raw,eps.ravel())
    U=[]
    for p in permutations(range(n)):
        v=raw.reshape([d]*n).transpose(p).ravel().copy()
        for z in U:v-=z*(z@v)
        if np.linalg.norm(v)>1e-7:U.append(v/np.linalg.norm(v))
        if len(U)==5:break
    U=np.array(U).T
    H=helmert(6)
    def swap(Q,e):return Q.reshape([d]*6+[Q.shape[1]]).swapaxes(*e).reshape(Q.shape)
    # Intertwine the physical swaps with the six pentads.
    M=[];P=outer()
    for e,R in P.items():
        T=U.T@swap(U,e)
        D=H@R@H.T*(1 if d==3 else -1)
        M.append(np.kron(T,np.eye(5))-np.kron(np.eye(5),D.T))
    _,s,V=np.linalg.svd(np.vstack(M),full_matrices=False)
    assert s[-2]>1 and s[-1]<1e-12
    J=U@V[-1].reshape(5,5)@H*sqrt(5)
    for e,R in P.items():assert np.max(abs(swap(J,e)-(1 if d==3 else -1)*J@R))<1e-12
    return J

def code():
    c=basis(3);w=basis(2)
    return np.stack([(c@z@w.T).reshape([3]*6+[2]*6).transpose([k for i in range(6) for k in (i,i+6)]).reshape([6]*6) for z in (A/12,B/sqrt(48))])
def run():
    C=code()
    err=0;rows=[]
    for e in combinations(range(6),2):
        a,b=np.moveaxis(C,[1+i for i in e],[1,2]).reshape(2,36,-1)
        err=max(err,abs(a@a.T-b@b.T).max(),abs(a@b.T).max())
        rows.append(int(np.linalg.matrix_rank(a@a.T,tol=1e-10)))
    assert err<1e-12
    # Full recovery by decoding the single-site error span, including unknown locations.
    W=[]
    for v in C:
        blocks=[v.ravel()]
        for i in range(6):
            Z=np.moveaxis(v,i,0)
            for a,b in product(range(6),repeat=2):
                if a==b==5:continue
                T=np.zeros_like(Z);T[a]=Z[b]
                blocks.append(np.moveaxis(T,0,i).ravel())
        W.append(np.stack(blocks,axis=1))
    G=W[0].T@W[0]
    assert np.max(abs(G-W[1].T@W[1]))<1e-12 and np.max(abs(W[0].T@W[1]))<1e-12
    val,U=np.linalg.eigh(G);ok=val>1e-9
    D=U[:,ok]/np.sqrt(val[ok])
    # Coherent complex combination on a logical superposition.
    rng=np.random.default_rng(76)
    coeff=rng.normal(size=len(G))+1j*rng.normal(size=len(G))
    Y=(W[0]@coeff+1j*(W[1]@coeff))/sqrt(2)
    Z=np.stack([D.T@(w.T@Y) for w in W])
    leak=abs(1-np.linalg.norm(Z)**2/np.linalg.norm(Y)**2)
    loss=np.linalg.norm(Z[1]-1j*Z[0])/np.linalg.norm(Y)
    assert max(loss,leak)<1e-11
    return dict(marginal_error=float(err),pair_ranks=rows,syndrome_dim=int(ok.sum()),
        decoder_loss=float(loss),norm_residual=float(leak))
if __name__=='__main__':print(json.dumps(run(),indent=2))
