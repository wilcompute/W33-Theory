"""Finite phase-covariant local replica selector and continuous-gauge obstruction."""
import numpy as np,json,itertools as it
from pathlib import Path
from scipy.sparse import coo_matrix,csr_matrix
from scipy.sparse.linalg import eigsh

def parent(d,N):
    # logical a,b[,c] are orthonormal *within-record* Schmidt components
    # of a desired rank-d entangled record; constraints act on record blocks.
    states=np.array(list(it.product(range(d),repeat=N)),dtype=np.int8)
    size=len(states);pw=d**np.arange(N-1,-1,-1)
    idx=np.arange(size)
    row=[];col=[];val=[]
    def add(i,j,v):
        row.append(np.asarray(i));col.append(np.asarray(j));val.append(np.broadcast_to(v,len(i)))
    for x in range(N-1):
        mask=np.flatnonzero(states[:,x]!=states[:,x+1]); sw=mask+(states[mask,x+1].astype(int)-states[mask,x].astype(int))*(pw[x]-pw[x+1])
        # (I-Swap)/2 positive projector
        add(mask,mask,.5);add(mask,sw,-.5)
    for x in range(N-2):
        same=np.flatnonzero((states[:,x]==states[:,x+1])&(states[:,x]==states[:,x+2]))
        old=states[same,x]
        # projector on zero-sum combination of all d equal-label triples
        add(same,same,1.)
        for a in range(d):
            dest=same+(a-old.astype(int))*int(sum(pw[x:x+3]))
            add(same,dest,-1/d)
    H=coo_matrix((np.concatenate(val),(np.concatenate(row),np.concatenate(col))),shape=(size,size)).tocsr()
    assert np.max(abs((H-H.T).data),initial=0)<1e-12
    # Label occupation vector mod 3; all terms preserve it.
    counts=np.stack([(states==a).sum(1) for a in range(d)],axis=1)
    res=counts%3
    sectors=np.unique(res,axis=0)
    gaps=[];ground_res=[]
    # Exact Fourier/occupation kernel vectors: constant on each residue class.
    for r in sectors:
        use=np.flatnonzero((res==r).all(1));M=H[use,:][:,use]
        g=np.ones(len(use))/np.sqrt(len(use))
        residual=np.linalg.norm(M@g);assert residual<1e-10
        ground_res.append(float(residual))
        # rank-one shift projects ground out; sparse spectrum via actual symmetric H
        if len(use)>1:
            vals=np.linalg.eigvalsh(M.toarray())[:2] if len(use)<=150 else eigsh(M,k=2,which='SA',v0=np.cos(np.arange(len(use))+.123),tol=1e-10,return_eigenvectors=False)
            vals=np.sort(vals)
            assert abs(vals[0])<1e-7 and vals[1]>1e-8
            gaps.append(float(vals[1]))
    # All unentangled pure Schmidt-component products cost (1-1/d) per triple.
    for a in range(d):
        i=a*int(sum(pw));assert abs(H[i,i]-(N-2)*(1-1/d))<1e-12
    return dict(d=d,N=N,dimension=size,ground_dim=len(sectors),gap=min(gaps),rank_one_energy=(N-2)*(1-1/d),max_ground_residual=max(ground_res),sector_count=len(sectors))

def continuous_test(d=2):
    # isolate extreme pure-product state by exact finite Fourier quadrature.
    # For two Schmidt components the torus group phase is (e^i theta,e^-i theta).
    rows=[]
    for N in range(2,13):
        ntheta=N+1
        theta=np.pi*np.arange(ntheta)/ntheta
        states=np.array(list(it.product(range(2),repeat=N)))
        weights=states.sum(1)
        orbit=np.exp(1j*theta[:,None]*(N-2*weights)[None,:])/2**(N/2)
        dft=np.exp(-1j*N*theta)@orbit/ntheta
        target=np.zeros(2**N);target[0]=2**(-N/2)
        err=np.max(abs(dft-target));assert err<1e-12
        # A local term with expected residual eps on a product target can
        # penalize the extreme at most 2^k eps; sharp projector control.
        sharp=2**N*abs(orbit[0,0])**2
        assert abs(sharp-1)<1e-12
        rows.append(dict(N=N,quadrature=ntheta,extreme_amplitude=float(abs(dft[0])),residual=float(err)))
    return rows

def finite_cats(d):
    # phases of each label relative to label 0 independently in Z3
    w=np.exp(2j*np.pi/3)
    psi=np.array([(w**np.array([0,*x]))/np.sqrt(d) for x in it.product(range(3),repeat=d-1)])
    # A generic gauge invariant orientation cat need not be a product; one
    # local reduced state tends to mixture of product branches.
    G=psi.conj()@psi.T
    assert np.max(abs(np.diag(G)-1))<1e-12
    maxover=float(np.max(abs(G-np.eye(len(G)))))
    # Exact GHZ-style reduced states on local support; basis-independent norm
    rows=[]
    for N,k in [(6,1),(12,1),(20,1),(30,2),(50,2)]:
        phik=psi if k==1 else np.array([np.kron(a,a) for a in psi])
        norm=(G**N).sum().real
        rho=phik.T@(G.T**(N-k))@phik.conj()/norm
        classical=phik.T@phik.conj()/len(psi)
        assert abs(np.trace(rho)-1)<1e-12
        eig=np.linalg.eigvalsh(rho-classical)
        rows.append(dict(N=N,k=k,trace_distance=float(sum(abs(eig))/2)))
    # Discriminate the symmetry branches by an ideal square-root measurement on m records.
    mrows=[]
    for m in [1,2,3,4,6,8,12]:
        ev=np.linalg.eigvalsh(G**m)
        success=(np.sqrt(np.where(ev>1e-12,ev,0)).sum()/len(psi))**2
        mrows.append(dict(m=m,success=float(success)))
    # uniform upper bound for arbitrary normalized superposition, not only the equal cat
    for row in rows:
        N,k=row['N'],row['k']
        row['any_cat_bound']=float((len(psi)-1)*(maxover**(N-k)+maxover**N)/(2*(1-(len(psi)-1)*maxover**N)))
        assert row['trace_distance']<=row['any_cat_bound']+1e-12
    return dict(d=d,branches=len(psi),max_overlap=maxover,rows=rows,branch_discrimination=mrows)

def main():
    out=dict(continuous_fourier=continuous_test(),finite_parent=[parent(d,N) for d,ns in [(2,range(3,14)),(3,range(3,9))] for N in ns],finite_cats=[finite_cats(d) for d in [2,3]])
    for r in out['finite_parent']:print(r,flush=True)
    print(out['finite_cats'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
