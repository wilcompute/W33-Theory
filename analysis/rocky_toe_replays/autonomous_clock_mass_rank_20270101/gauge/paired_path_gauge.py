"""Actual finite-link two-endpoint charge transport through paired detuned orbitals."""
from pathlib import Path
import itertools as it,json,math
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh

def setup(N,S):
    # N links, N−1 intermediate sites with ±Δ orbitals.
    D=2*N;sites=[[0]]+[[2*i-1,2*i]for i in range(1,N)]+[[D-1]]
    empty=[x[0]for x in sites[1:-1]];filled=[x[1]for x in sites[1:-1]]
    baseline=(1<<0)+sum(1<<i for i in filled)
    end=(1<<(D-1))+sum(1<<i for i in filled)
    cuts=[sum(1<<j for v in sites[:i+1]for j in v)for i in range(N)]
    count_ref=[(baseline&c).bit_count()for c in cuts]
    def fields(s):return tuple(.5+(s&c).bit_count()-r for c,r in zip(cuts,count_ref))
    states=[]
    for r in it.combinations(range(D),N):
        s=sum(1<<i for i in r);f=fields(s)
        if all(abs(x)<=S for x in f):states.append(s)
    idx={s:i for i,s in enumerate(states)}
    assert baseline in idx and end in idx
    B=[];gaps=[]
    for j,s in enumerate(states):
        f=fields(s);g=sum((s>>i)&1 for i in empty)+sum(1-(s>>i&1)for i in filled);gaps.append(g)
        for k in range(N):
            left=sites[k];right=sites[k+1]
            pairs=list(zip(left,right))if len(left)==len(right)else list(it.product(left,right))
            for l,r in pairs:
                for a,b in ((l,r),(r,l)):
                    if not(s>>b&1) or s>>a&1:continue
                    sig=(-1)**((s&((1<<b)-1)).bit_count());ss=s^(1<<b)
                    sig*=(-1)**((ss&((1<<a)-1)).bit_count());ss^=1<<a
                    if ss not in idx:continue
                    F=fields(ss);assert all(F[z]==f[z]for z in range(N)if z!=k) and abs(F[k]-f[k])==1
                    amp=math.sqrt(1-((F[k]+f[k])/(2*(S+.5)))**2)
                    B.append((idx[ss],j,-sig*amp))
    rows,cols,vals=zip(*B);H=coo_matrix((vals,(rows,cols)),shape=(len(states),len(states))).tocsr()
    assert max(abs((H-H.T).data),default=0.)<1e-12
    assert gaps.count(0)==2
    # Exact Fock particle-hole/swap C and spatial reflection R, including signs.
    swap={0:0,D-1:D-1};reflect={0:D-1,D-1:0};parity={i:(-1)**x for x,v in enumerate(sites)for i in v}
    for x in range(1,N):
        for a in (0,1):
            swap[sites[x][a]]=sites[x][1-a]
            reflect[sites[x][a]]=sites[N-x][a]
    cr=[];cv=[];rr=[];rv=[]
    for j,s in enumerate(states):
        occ=[i for i in range(D)if s>>i&1]
        # C maps vacuum to completely filled state, and creation to annihilation.
        dest=(1<<D)-1;sign=1
        for i in reversed(occ):
            k=swap[i];sign*=parity[i]*(-1)**((dest&((1<<k)-1)).bit_count());dest^=1<<k
        cr.append(idx[dest]);cv.append(sign)
        image=[reflect[i]for i in occ]
        sign=(-1)**sum(a>b for z,a in enumerate(image)for b in image[z+1:])
        dest=sum(1<<k for k in image);rr.append(idx[dest]);rv.append(sign)
    m=len(states)
    C=coo_matrix((cv,(cr,np.arange(m))),shape=(m,m)).tocsr()
    Rf=coo_matrix((rv,(rr,np.arange(m))),shape=(m,m)).tocsr()
    assert max(abs((H@C-C@H).data),default=0.)<1e-12
    assert max(abs((H@Rf-Rf@H).data),default=0.)<1e-12
    assert not(diags(gaps,dtype=float)@C-C@diags(gaps,dtype=float)).nnz and not(diags(gaps,dtype=float)@Rf-Rf@diags(gaps,dtype=float)).nnz
    projective=(-1)**(N+1)
    assert not(Rf@C-projective*C@Rf).nnz
    return H,np.array(gaps),[idx[baseline],idx[end]],projective

def run(N,S):
    T,gaps,p,projective=setup(N,S)
    V=np.zeros((len(gaps),2));V[p,[0,1]]=1
    # At shortest order N, normalization/low revisits cannot contribute
    # to the endpoint off-diagonal; each of N edges must flip at least once.
    R=np.zeros(len(gaps));R[gaps>0]=-1/gaps[gaps>0]
    A=V
    for _ in range(N-1):A=R[:,None]*(T@A)
    off=(V.T@(T@A))[0,1]
    target=2. if N%2 else 0.
    assert abs(abs(off)-target)<1e-10
    # independent lower-order offdiag exact zeros
    A=V.copy()
    for n in range(1,N):
        assert abs((V.T@(T@A))[0,1])<1e-12
        A=R[:,None]*(T@A)
    rows=[]
    for t in (.05,.1,.2):
        H=diags(gaps,dtype=float)+t*T
        if len(gaps)<500:
            ev,U=np.linalg.eigh(H.toarray());ev=ev[:2];U=U[:,:2]
        else:
            ev,U=eigsh(H,k=2,which='SA',tol=1e-12,v0=np.sin(np.arange(len(gaps))*.371+.2));ev=np.sort(ev)
        half=(ev[1]-ev[0])/2
        if not N%2:assert abs(half)<1e-10
        rows.append(dict(t_over_delta=t,lowest_pair=ev.tolist(),half_splitting=float(half),half_splitting_over_tN=float(half/t**N),low_subspace_weight=float(np.linalg.norm(U[p,:])**2/2)))
    return dict(path=N,spin=S,states=len(gaps),leading_signed_transfer=off,expected_magnitude=target,reflection_particle_hole_commutation_sign=projective,controls=rows)

if __name__=='__main__':
    out=dict(scope='Full finite Gauss sector of paired-path light orbitals; gauge field spin links dynamical but no separate heavy plaquette Hamiltonian on this open chain.',cases=[run(N,S)for N,S in ((3,.5),(4,.5),(5,.5),(5,1.5),(5,8.5),(6,1.5),(7,.5),(7,2.5))])
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS reciprocal paired path',[(r['path'],r['spin'],r['states'],r['leading_signed_transfer'])for r in out['cases']])
