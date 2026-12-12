"""Three transverse sites, genuine interacting four-flavor Wilson boundary.
At zero twist isolate target k=0; full remaining 20-mode flavor sectors."""
import json
from itertools import combinations,combinations_with_replacement,product
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def matrix(N,theta=0):
    k=2*np.pi*np.arange(N)/N+theta
    # Keep target nonzero momenta and all real-space mirrors.
    U=np.exp(1j*np.outer(2*np.pi*np.arange(N)/N,np.arange(N)))/np.sqrt(N)
    A=np.diag(np.sin(k[1:]))
    B=np.diag(1-np.cos(k[1:]))@U[:,1:].conj().T
    C=U@np.diag(-np.sin(k))@U.conj().T
    F=np.block([[A,B],[B.conj().T,C]])
    assert np.max(abs(F-F.conj().T))<1e-12
    return F,U
def make(F,diff,g,mirrors):
    L=len(F);occ=[[sum(1<<i for i in a) for a in combinations(range(L),k)] for k in range(L+1)]
    bs=[]
    for n in range(L+1):
        ns=[n+x for x in diff]
        if max(ns)>L:continue
        bs.extend(sum(v<<(L*f) for f,v in enumerate(a)) for a in product(*(occ[k] for k in ns)))
    ix={m:i for i,m in enumerate(bs)};rr=[];cc=[];vv=[]
    edges=[(i,j,F[i,j]) for i,j in combinations(range(L),2) if abs(F[i,j])>1e-15]
    for j,m in enumerate(bs):
        diag=0.
        for f in range(4):
            for i in range(L):
                if m>>(L*f+i)&1:diag+=F[i,i].real
            for i,k,t in edges:
                a=1<<(L*f+i);b=1<<(L*f+k)
                if bool(m&a)!=bool(m&b):
                    sg=(-1)**((m&(b-2*a)).bit_count())
                    rr.append(ix[m^a^b]);cc.append(j);vv.append((t if m&b else t.conjugate())*sg)
        for i in mirrors:
            inds=[L*f+i for f in range(4)];mask=sum(1<<k for k in inds);n=(m&mask).bit_count()
            diag+=g*[4/7,1,8/7,1,4/7][n]
            if n in (0,4):
                y=m;sg=1
                for k in (inds if n else inds[::-1]):
                    sg*=(-1)**((y&((1<<k)-1)).bit_count());y^=1<<k
                rr.append(ix[y]);cc.append(j);vv.append(-g*4/7*sg)
        rr.append(j);cc.append(j);vv.append(diag)
    H=coo_matrix((vv,(rr,cc)),shape=(len(bs),len(bs))).tocsr()
    D=H-H.conj().T;assert D.nnz==0 or np.max(abs(D.data))<1e-13
    return H,bs,ix
def low(H,k=1):
    if H.shape[0]<=max(48,k+1):e,u=np.linalg.eigh(H.toarray());return e[:k],u[:,:k]
    e,u=eigsh(H,k=k,which='SA',tol=1e-10,v0=np.random.default_rng(92).normal(size=H.shape[0]))
    i=np.argsort(e);assert np.max(np.linalg.norm(H@u[:,i]-u[:,i]*e[i],axis=0))<1e-7
    return e[i],u[:,i]
def scan(N,g):
    F,U=matrix(N);L=len(F);mirrors=list(range(N-1,L))
    H,bs,_=make(F,(0,0,0,0),g,mirrors);e,u=low(H,2);E=e[0];comps=[]
    dim=len(bs)
    for c in combinations_with_replacement(range(L+1),3):
        if not any(c):continue
        G,_,_=make(F,(0,)+c,g,mirrors)
        if G.shape[0]:comps.append(float(low(G)[0][0]));dim+=G.shape[0]
    gap=float(min(e[1],*comps)-E);assert gap>1e-8,(N,g,gap)
    G,_,ix=make(F,(1,0,0,0),g,mirrors);v,z=low(G, min(8,G.shape[0]))
    ops={}
    for i in range(N-1):ops['target_'+str(i+1)]=np.eye(L)[:,i]
    for k in range(N):ops['mirror_'+str(k)]=np.r_[np.zeros(N-1),U[:,k]]
    weights={}
    for name,vec in ops.items():
        p=np.zeros(G.shape[0],complex)
        for j,m in enumerate(bs):
            for i,a in enumerate(vec):
                if abs(a)>1e-15 and not m>>i&1:p[ix[m|1<<i]]+=a*u[j,0]*(-1)**((m&((1<<i)-1)).bit_count())
        w=abs(z.conj().T@p)**2
        weights[name]=dict(lowest_pole=float(w[abs(v-v[0])<1e-7].sum()),total_addition=float(np.vdot(p,p).real))
    # finite twist: free target retained, rest perturbation operator norm <=
    # 4(2N-1)*sqrt(2)*|theta| (h derivative norm 1 actually);
    # target-mirror mixing norm <=4(1-cos theta). Use safe bound.
    theta=min(.01,gap/(64*L))
    restgap=gap-8*L*theta
    mixing=4*(1-np.cos(theta));bandwidth=4*abs(np.sin(theta))
    denom=restgap-bandwidth-mixing
    assert denom>0
    return dict(N=N,g=g,remaining_modes=4*L,ground_sector_dimension=len(bs),inequivalent_sector_count=len(comps)+1,
        total_representative_dimensions=dim,global_gap=gap,addition_gap=float(v[0]-E),weights=weights,
        twist_test_bound=dict(theta=float(theta),rest_gap_lower=float(restgap),mixing_norm_upper=float(mixing),
            target_bandwidth=float(bandwidth),band_self_energy_upper=float(mixing**2/denom),
            scope='analytic finite-size perturbation bound, not direct twisted ED'))
def run():
    return dict(rows=[scan(N,g) for N,g in [(2,1.),(2,4.),(3,1.),(3,4.)]],
        scope='four-flavor finite 1D transverse model, all inequivalent number-difference sectors; no full Spin10 or thermodynamic limit')
if __name__=='__main__':print(json.dumps(run(),indent=2))
