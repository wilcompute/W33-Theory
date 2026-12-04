"""Native stiffness scaling, exceptional Yukawa obstruction, Gauss-covariant flips,
protected SUM and three-dimensional dynamical stochastic pilots."""
import itertools as it, math,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh
from toe_20261203_dynamical_lift_extensions import css
from numba import njit
ROOT=Path(__file__).resolve().parents[1]

def stiffness():
    a=Q(57,10);b=Q(30019,7200)
    rows=[]
    for h in (.025,.05,.1,.2):
        for S in (1,2,8,16,32,64,128):
            U=2*float(a)*h*h/(S*(S+1));J=float(b)*h**4
            rows.append(dict(h=h,S=S,U=U,J=J,g2=math.sqrt(U/(2*J)),c=math.sqrt(2*U*J)))
    # Scalar counterterm (E^2) may cancel stiffness, but with positive energies
    # independent channels all contribute positive m^2; phase cannot cancel them.
    # Exact two-level self-energy for independent syndrome channels.
    return dict(scan=rows,g2_times_c_identity='g2*c=U',c_over_g2='2J',target_g2=.092,minimum_S=[dict(h=h,S=next(S for S in range(1,10000) if math.sqrt(float(a/b)/(S*(S+1)))/h<=.092)) for h in (.025,.05,.1,.2)],scope='leading bare harmonic comparator, not renormalized Maxwell theory; large-S simultaneous limit not uniform proved')

def exceptional():
    r=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            x=[0]*8;x[i]=a;x[j]=b;r.append(tuple(x))
    r += [s for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0]
    r=np.array(r);e=r[(r[:,0]==r[:,1])&(r[:,1]==r[:,2])]
    pos=[tuple(x) for x in e if next(z for z in x if z)>0];P=set(pos)
    simple=[x for x in pos if not any(tuple(np.array(x)-y) in P for y in pos)]
    assert len(simple)==6
    S=np.array(simple);w=r[(r[:,0]==r[:,1])&((r[:,1]-r[:,2])==2)]
    assert len(w)==27 and len(e)==72
    assert not np.any((e@S.T)%4) and not np.any((w@S.T)%4)
    rows=[];counts={}
    for k in it.product(range(2),repeat=6):
        v=np.array(k);er=e[((e@S.T//4@v)%2)==0];ww=(w@S.T//4@v)%2
        key=(len(er),int(sum(ww==0)),int(sum(ww==1)))
        counts[key]=counts.get(key,0)+1
        rows.append(dict(cocharacter=list(k),roots_even=key[0],weights_even=key[1],weights_odd=key[2]))
    assert set(counts)=={(72,27,0),(40,11,16),(32,15,12)}
    # All H1(V*) inherited from line subbundle L3* -> V*. Alternating determinant map vanishes.
    # Free involution: equal even/odd multiplicity since index 6 upstairs and single degree.
    return dict(simple_roots=S.tolist(),wilson_involutions=rows,types={str(k):v for k,v in counts.items()},upstairs_family_parity=[3,3],downstairs_families_per_weight=3,tree_level_cubic_yukawa_rank=0,scope='stable extension family of preceding pass, cubic holomorphic E6 matter coupling zero by factorization through line; other bundle deformations or higher interactions not excluded; Wilson lines preserve rank')

def geometry():
    # oriented boundary 01,12,23,30 and old 02 / new 13 diagonal.
    def B(es):
        M=np.zeros((4,5),int)
        for k,(a,b) in enumerate(es):M[a,k]=-1;M[b,k]=1
        return M
    boundary=[(0,1),(1,2),(2,3),(3,0)]
    A=B(boundary+[(0,2)]);C=B(boundary+[(1,3)])
    T=np.eye(5,dtype=int);T[:4,4]=[1,0,-1,0]
    Ti=np.rint(np.linalg.inv(T)).astype(int)
    assert np.array_equal(C@T,A) and np.array_equal(T@Ti,np.eye(5))
    # alternative path differs by a full boundary loop (same new diagonal orientation).
    R=T.copy();R[:4,4]-=1;assert np.array_equal(C@R,A)
    # old triangle cycles (01+12-02,02+23+30) and new (12+23-13,13+30+01)
    old=np.array([[1,1,0,0,-1],[0,0,1,1,1]]).T
    new=np.array([[0,1,1,0,-1],[1,0,0,1,1]]).T
    assert not np.any(A@old) and not np.any(C@new)
    # Exact transported face matrix.
    coeff=np.linalg.lstsq(new,T@old,rcond=None)[0].round().astype(int)
    assert np.array_equal(new@coeff,T@old)
    scans=[]
    for S in (1,2,3,4,8,16,32):
        xs=[old@np.array((i,j)) for i,j in it.product(range(-S,S+1),repeat=2) if abs(i-j)<=S]
        ys=[new@np.array((i,j)) for i,j in it.product(range(-S,S+1),repeat=2) if abs(i-j)<=S]
        assert len(xs)==len(ys)
        ok=[x for x in xs if max(abs(T@x))<=S]
        # alternate T can also map, but a conditional choice need not be injective.
        both=sum(max(abs(T@x))<=S and max(abs(R@x))<=S for x in xs)
        union=sum(min(max(abs(T@x)),max(abs(R@x)))<=S for x in xs)
        scans.append(dict(S=S,sector=len(xs),valid=len(ok),both=both,either=union))
    # A shared auxiliary generates a mixed gauge-geometry term and fixes its sign/size by Gram positivity.
    X=np.array([[0,1],[1,0]],float);Bmag=np.array([[0,1,0],[1,0,1],[0,1,0]],float)
    F=np.kron(X,np.eye(3));M=np.kron(np.eye(2),Bmag);G=.7*F+.3*M
    ev=np.linalg.eigvalsh(G);out=[]
    for h in (.1,.05,.025):
        # 12-state exact auxiliary Hamiltonian, low eigenvalues correspond to -G^2 h^2.
        H=np.block([[np.zeros((6,6)),h*G],[h*G,np.eye(6)]])
        z=np.linalg.eigvalsh(H)[:6];pred=np.sort(-h*h*ev**2)
        out.append(dict(h=h,error=float(max(abs(z-pred)))))
    return dict(old_incidence=A.tolist(),new_incidence=C.tolist(),transport=T.tolist(),alternative=R.tolist(),cycle_map=coeff.tolist(),bounded_flux=scans,shared_auxiliary=out,mixed_coefficient=-.42,scope='integer rotor charge-preserving unitary on unbounded edge lattice; finite truncation partial isometry; shared ancilla on fixed graph is a comparator, not derived gravitational constraints')

def memory():
    H0,X,Z,n=css(2,2);N=3**n
    st=np.array(list(it.product(range(3),repeat=n)),dtype=np.int8);pw=3**np.arange(n-1,-1,-1)
    # transversal SUM |a,b> -> |a,b+a>. permutation for full two-copy space.
    dst=np.arange(N)[:,None]*N+((st[:,None,:]+st[None,:,:])%3)@pw
    dst=dst.ravel();assert len(np.unique(dst))==N*N
    # At h=0 use explicit equal amplitude star orbits with face flatness, logical exponent radial path pairing.
    # Extract code basis via graph components of off-diagonal H0 and diagonal face syndrome.
    from scipy.sparse.csgraph import connected_components
    _,labels=connected_components(H0,directed=False)
    cand=[]
    for l in np.unique(labels):
        ix=np.flatnonzero(labels==l);v=np.zeros(N);v[ix]=1/math.sqrt(len(ix))
        if np.linalg.norm(H0@v)<1e-10:cand.append(v)
    P=np.column_stack(cand);assert P.shape==(N,3)
    # Sort three orbits by quotient linear character; zero orbit first.
    iz=np.argmax(P[0]);others=[i for i in range(3) if i!=iz];P=P[:,[iz]+others]
    def comp(P):
        V=np.column_stack([np.outer(P[:,a],P[:,b]).ravel() for a,b in it.product(range(3),repeat=2)])
        W=np.empty_like(V);W[dst]=V;C=V.T@W
        leak=float(np.linalg.norm(W-V@C,2))
        return C,leak
    C,l=comp(P);ideal=np.zeros((9,9))
    for a,b in it.product(range(3),repeat=2):ideal[3*a+(a+b)%3,3*a+b]=1
    assert np.max(abs(C-ideal))<1e-10 and l<1e-10
    # Finite perturbation: align perturbed basis to ideal via orthogonal Procrustes.
    V=sum(x+x.T for x in X)+diags(sum(Z));rows=[]
    for h in (.01,.02,.06):
        ev,Qm=eigsh(H0-h*V,k=4,which='SA',tol=1e-11,v0=np.cos(np.arange(N)*.27)+.1)
        order=np.argsort(ev);ev=ev[order];Qm=Qm[:,order[:3]]
        U,s,W=np.linalg.svd(Qm.T@P);Qm=Qm@U@W
        C,l=comp(Qm)
        rows.append(dict(h=h,leakage_norm=l,average_projected_gate_fidelity=float((np.linalg.norm(C,'fro')**2+abs(np.trace(ideal.T@C))**2)/90),gap=float(ev[3]-ev[2])))
    return dict(physical_qutrits=2*n,dimension=N*N,exact_logical_SUM=ideal.tolist(),unperturbed_leakage=0,perturbed=rows,scope='exact transversal Clifford SUM at stabilizer point; conjugation path local and isospectral, return commuting-projector interpolation gapped; bare gate at finite perturbation not fault-tolerant')

def lattice(L):
    sites=list(it.product(range(L),repeat=3));idx={(v,a):3*i+a for i,v in enumerate(sites) for a in range(3)}
    sh=lambda v,a:tuple((x+(i==a))%L for i,x in enumerate(v))
    p=[(idx[v,a],idx[sh(v,a),b],idx[sh(v,b),a],idx[v,b]) for v in sites for a,b in it.combinations(range(3),2)]
    es=np.array(p,dtype=np.int64)
    co=np.zeros((2,3*L**3))
    for v in sites:
        for a in (1,2):co[a-1,idx[v,a]]=math.cos(2*math.pi*v[0]/L)/math.sqrt(L**3/(1 if L==2 else 2))
    G=np.zeros((L**3,3*L**3),int)
    for v in sites:
        for a in range(3):
            G[sites.index(v),idx[v,a]]+=1;G[sites.index(sh(v,a)),idx[v,a]]-=1
    return es,co,G
@njit
def rates(x,es,S,kappa,b,lam,rt):
    # corrected spin-2 only in this pilot, fixed J=1
    R=0.;raw=0.
    for j in range(len(es)):
        for si in range(2):
            s=2*si-1;w=1.;ds=0;z=0
            for k in range(4):
                i=es[j,k];d=s if k<2 else -s;m=x[i];n=m+d
                if abs(n)>S:w=0.;break
                w*=math.sqrt(1-m*n/(S*(S+1)));ds+=n*n-m*m;z+=int(m==0)+int(n==0)
            w*=1-z/(324*lam*lam)
            raw+=w;w*=math.exp(-b*ds);R+=w;rt[2*j+si]=R
    D=0.
    for m in x:D+=m*m/6-(1/(27*lam)-1/(486*lam*lam))*int(m==0)
    # kappa=0 exact weighted RK, kappa=1 full corrected Hamiltonian
    return R,(1-kappa)*raw+kappa*D-R
@njit
def evolve(x,es,S,kappa,b,lam,tau,ref,rt):
    left=tau;logw=0.
    while left>0:
        R,E=rates(x,es,S,kappa,b,lam,rt)
        dt=-math.log(max(1e-300,np.random.random()))/R if R>0 else left+1
        logw-=(E-ref)*min(dt,left)
        if dt>=left:break
        p=np.searchsorted(rt,np.random.random()*R,side='right');j=p//2;s=2*(p%2)-1
        for k in range(4):x[es[j,k]]+=s if k<2 else -s
        left-=dt
    return logw
@njit
def pilot(es,co,L,kappa,b,seed,M,ng,tau,fw,charge_r=0,postburn=False):
    np.random.seed(seed);N=co.shape[1];x=np.zeros((M,N),np.int8);rt=np.zeros(2*len(es));lags=np.array([0,2,6,12]);hist=np.zeros((M,fw+13,2));out=np.zeros((4,2));ns=0;energy=0.;eff=0.;uniq=0.
    for j in range(charge_r):x[:,3*j*L*L]=1
    for gen in range(ng):
        logs=np.empty(M)
        for i in range(M):
            logs[i]=evolve(x[i],es,2,kappa,b,64.,tau,0.,rt)
            for j in range(fw+12,0,-1):hist[i,j]=hist[i,j-1]
            for a in range(2):hist[i,0,a]=np.sum(co[a]*x[i])
        mx=np.max(logs);w=np.exp(logs-mx);cum=np.cumsum(w);tot=cum[-1]
        if not postburn or gen>=ng//2:energy-= (mx+math.log(tot/M))/tau
        eff+=tot*tot/np.sum(w*w)/M
        if kappa!=0:
            # systematic resampling; at RK use no resampling, exact CT Markov trajectories
            start=np.random.random()/M
            ids=np.searchsorted(cum,(start+np.arange(M)/M)*tot)
            uniq+=len(np.unique(ids))/M
            x=x[ids].copy();hist=hist[ids].copy()
        else:uniq+=1
        if gen>=ng//2 and gen%2==0:
            for i in range(M):
                for j in range(4):
                    for a in range(2):out[j,a]+=hist[i,fw,a]*hist[i,fw+lags[j],a]/M
            ns+=1
    return out/ns,energy/(ng-ng//2 if postburn else ng),eff/ng,uniq/ng,x
def photon():
    rows=[]
    # RK exact stochastic generator, independent chains; offRK exploratory branching.
    for L,k,b,M,ng,fw in [(2,0,0.,192,220,30),(4,0,0.,64,140,25),(2,1,.22,384,300,35),(4,1,.22,96,180,30)]:
        es,c,G=lattice(L);runs=[]
        for seed in (101,202,303):
            y,e,ess,u,x=pilot(es,c,L,k,b,seed,M,ng,.1,fw)
            assert not np.any(x@G.T)
            assert not np.any(x[:,0::3].sum(axis=1)) and not np.any(x[:,1::3].sum(axis=1)) and not np.any(x[:,2::3].sum(axis=1))
            runs.append(dict(corr=y.tolist(),energy=e,ess=ess,unique_parent_fraction=u))
        a=np.array([r['corr'] for r in runs]);z=a.mean(axis=0);err=a.std(axis=0,ddof=1)/math.sqrt(3)
        rows.append(dict(L=L,kappa=k,b=b,walkers=M,generations=ng,forward=fw,lags=[0,.2,.6,1.2],mean=z.tolist(),seed_se=err.tolist(),runs=runs))
    return dict(scan=rows,scope='3D continuous-time importance-sampled trajectories, RK uniform exact stationary comparator; offRK population/forward/burn/guide convergence not established; no pole or static charge fit claimed')
def extras():
    import collections as C
    # Tetraquadric index mod4: only a single odd entry gives index 2 mod4.
    for x in it.product(range(2),repeat=4):
        val=(sum(x)+sum(x[i]*x[j]*x[k] for i,j,k in it.combinations(range(4),3)))%2
        assert val==int(sum(x)==1)
    # All three nonnegative, nonzero chiral indices with sum 6 would be 2,2,2,
    # violating even total parity of each column.
    assert not any(all(sum(row)==1 for row in M) and not any(np.sum(M,axis=0)%2) for M in it.product(list(it.product(range(2),repeat=4)),repeat=3))
    g=geometry();A=np.array(g['old_incidence']);B=np.array(g['new_incidence']);T=np.array(g['transport']);charged=[]
    for S in range(1,5):
        X=np.array(list(it.product(range(-S,S+1),repeat=5)));a=C.Counter(map(tuple,X@A.T));b=C.Counter(map(tuple,X@B.T));q=(-1,0,1,0)
        assert a[q]==3*S*(S+1) and b[q]==3*S*S+S
        charged.append(dict(S=S,old=a[q],new=b[q],mismatched_charge_sectors=sum(a[k]!=b[k] for k in a.keys()|b.keys()),valid_transport=int(np.sum(np.max(abs(X@T.T),axis=1)<=S)),full=len(X)))
    # Elementary adjacent path shift model with four paths, two complementary pairs.
    path=[]
    for S in (1,2):
        st=list(it.product(range(-S,S+1),repeat=4));ix={x:i for i,x in enumerate(st)};N=len(st);K=S*(S+1)
        D=np.array([sum((x[i]-x[i-1])!=0 for i in range(4)) for x in st],float)
        P=np.flatnonzero(D==0);R=np.flatnonzero(D>0);T=np.zeros((N,N))
        for i,x in enumerate(st):
            for e in range(4):
                for sign in (-1,1):
                    y=list(x);a=1.
                    for j in (e,(e+1)%4):
                        y[j]+=sign
                        if abs(y[j])>S:a=0.;break
                        a*=math.sqrt(1-x[j]*y[j]/K)
                    if a:T[ix[tuple(y)],i]+=a
        assert np.max(abs(T-T.T))<1e-12
        # positive path sign maps uniform zero to uniform one; normalized ladder amplitude1 at 0->1.
        i=S;j=S+1
        scan=[]
        for h in (.05,.025,.0125):
            H=np.diag(D)-h*T;F=-H[np.ix_(P,R)]@np.linalg.solve(H[np.ix_(R,R)],H[np.ix_(R,P)])
            scan.append(dict(h=h,loop=float(-F[i,j]/h**2),electric_difference=float((F[j,j]-F[i,i])/h**2)))
        assert abs(scan[-1]['loop']-2)<.02 and abs(scan[-1]['electric_difference']-(8/K-8/K**2))<.02
        path.append(dict(S=S,dimension=N,scan=scan,loop_limit=2,electric_difference_limit=8/K-8/K**2))
    return dict(parity_obstruction='all three index2 impossible for traceless rank3 split tetraquadric; no mirror split index6 requires at least one acyclic factor, split cubic zero',charged_flip=charged,two_edge_path=path,minimum_S_for_target=next(S for S in range(1,100) if math.sqrt(1/(S*(S+1))-1/(2*(S*(S+1))**2))<=.092),scope='two-edge elementary drive is an added operator, not derived from single-edge microscopic hopping; integer divergence model and uniform-flux bare harmonic comparator')
def static_control():
    L=4;es,c,G=lattice(L);rows=[]
    # Smaller matched off-RK run, exact integer static source divergence.
    for r in (0,1,2):
        e=[];corr=[]
        for seed in (101,202,303):
            y,z,ess,u,x=pilot(es,c,L,1,.22,seed,96,180,.1,30,r,True)
            q=np.zeros(L**3,int)
            if r:q[0]=1;q[r*L*L]=-1
            assert np.all(x@G.T==q)
            e.append(z);corr.append(y.tolist())
        rows.append(dict(r=r,energies=e,mean=float(np.mean(e)),seed_se=float(np.std(e,ddof=1)/math.sqrt(3))))
    for a in rows[1:]:
        diff=np.array(a['energies'])-rows[0]['energies'];a['paired_difference']=float(diff.mean());a['paired_se']=float(diff.std(ddof=1)/math.sqrt(3))
        a['G0_Gr']=float(sum((1-math.cos(2*math.pi*k[0]*a['r']/L))/sum(4*math.sin(math.pi*z/L)**2 for z in k) for k in it.product(range(L),repeat=3) if any(k))/L**3)
    return dict(rows=rows,scope='matched parameters pilot, independent charge-sector simulation, paired seeds not necessarily correlated, finite population/guide bias and short distance unresolved')
def run():return dict(stiffness=stiffness(),exceptional=exceptional(),geometry=geometry(),memory=memory(),photon=photon(),extras=extras(),static_control=static_control())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=lambda x:x.item()))
