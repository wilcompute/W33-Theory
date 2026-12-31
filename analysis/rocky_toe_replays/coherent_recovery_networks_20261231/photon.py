import numpy as np,itertools,json
from pathlib import Path
from scipy.linalg import eigh
from scipy.special import roots_laguerre
def census(edges,V,q,ps):
    E=len(edges);G=np.zeros((V,E),int)
    for j,(a,b) in enumerate(edges):G[a,j]=1;G[b,j]=-1
    rows=np.array(list(itertools.product((-1,0,1),repeat=E)))
    synd=(rows@G.T)%q
    wt=np.count_nonzero(rows,axis=1)
    # errors within same syndrome differ by distinct cyclic shifts unless identical modulo q.
    groups={}
    for i,s in enumerate(synd):groups.setdefault(tuple(s),[]).append(i)
    best=np.array([min(wt[v] for v in r) for r in groups.values()])
    counts=np.bincount(best,minlength=E+1)
    # number of infidelity coefficients at each weight from min-weight ML tie choice
    residual=np.bincount(wt,minlength=E+1)-counts
    ans=[]
    for p in ps:
        fail=float(sum(residual[j]*(p/2)**j*(1-p)**(E-j) for j in range(E+1)))
        ans.append(dict(p=p,optimal_failure=fail,scaled_p2=fail/p**2))
    assert residual[0]==0 and residual[1]==0
    return dict(q=q,edges=E,vertices=V,syndrome_count=len(groups),residual_weight_counts=residual.tolist(),rates=ans)
def latency(q,e=1.,K=.8,N=4):
    n=np.arange(q);center=lambda x:(x+q//2)%q-q//2
    z=center(n);zp=center(n+1)
    S=np.roll(np.eye(q),1,axis=0)
    H0=np.diag(e*N*z*z/2)-K*(S+S.T)/2
    H1=np.diag(e*((N-1)*z*z+zp*zp)/2)-K*(S+S.T)/2
    Delta=H1-H0;D=np.linalg.norm(Delta,2)
    # 1-link shift syndrome sector is unitarily identified with q-dimensional Gauss physical sector.
    # L=sqrt(gamma)I from defect to physical; rates are independent of field state.
    lam0,V0=eigh(H0);lam1,V1=eigh(H1)
    rng=np.random.default_rng(3);psi=rng.normal(size=q)+1j*rng.normal(size=q);psi/=np.linalg.norm(psi)
    a=V0.conj().T@psi;b=V1.conj().T@psi
    nodes,weights=roots_laguerre(96)
    ans=[]
    for gamma in (1.,2.,4.,8.,16.,32.,64.):
        v0=V0@(a[:,None]*np.exp(-1j*lam0[:,None]*nodes[None,:]/gamma))
        v1=V1@(b[:,None]*np.exp(-1j*lam1[:,None]*nodes[None,:]/gamma))
        loss=float(np.dot(weights,1-np.abs(np.sum(v0.conj()*v1,axis=0))**2))
        bound=min(1.,2*D*D/gamma**2)
        assert loss<=bound+1e-10
        ans.append(dict(gamma=gamma,latency_infidelity=loss,bound=bound,scaled=loss*gamma**2))
    var=float(np.vdot(psi,Delta@Delta@psi).real-np.vdot(psi,Delta@psi).real**2)
    assert abs(ans[-1]['scaled']-2*var)<.1
    # Full two-sector Lindblad generator: exact physical block dark; eigenvalues include all Bohr frequencies.
    I=np.eye(2*q);H=np.block([[H0,np.zeros_like(H0)],[np.zeros_like(H1),H1]])
    gamma=4.;L=np.zeros_like(H);L[:q,q:]=np.eye(q)*np.sqrt(gamma)
    A=L.T@L
    Li=-1j*(np.kron(I,H)-np.kron(H.T,I))+np.kron(L.conj(),L)-.5*(np.kron(I,A)+np.kron(A.T,I))
    inds=[i+2*q*j for j in range(q) for i in range(q)]
    phys=Li[:,inds];out=np.delete(phys,inds,axis=0)
    assert np.max(abs(out))==0
    exact=-1j*(np.kron(np.eye(q),H0)-np.kron(H0.T,np.eye(q)))
    assert np.max(abs(phys[inds,:]-exact))==0
    return dict(q=q,delta_norm=D,variance=var,rates=ans,physical_bohr_gap=float(lam0[1]-lam0[0]),dark_residual=float(np.max(abs(out))))
if __name__=='__main__':
    cycles=[census([(i,(i+1)%N) for i in range(N)],N,q,[.001,.01,.05,.1]) for q in (3,5,7) for N in (4,6,8)]
    strip=[census([(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)],6,q,[.001,.01,.05,.1]) for q in (3,5,7)]
    assert all(x['residual_weight_counts'][2]==6 for x in cycles if x['edges']==4)
    assert all(x['residual_weight_counts'][2]==0 for x in cycles if x['edges']>4)
    out=dict(cycles=cycles,strip=strip,latency=[latency(q) for q in (3,5,7,9)])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS',len(cycles),len(strip),len(out['latency']));print(cycles[0]);print(strip[0]);print(out['latency'][1])
