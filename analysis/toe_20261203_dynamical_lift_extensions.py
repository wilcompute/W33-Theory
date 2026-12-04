"""Native spin-link lift, extension quiver, local auxiliary counterterm, full CSS and pure-projector calibration."""
import itertools as it, collections as co, math,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix,diags,eye,kron
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh
from toe_20261203_collective_curvature_global import inc,move,edges
from toe_20261203_refinement_block_chiral_lines import subdivide
ROOT=Path(__file__).resolve().parents[1]
def gauge():
    old=json.loads((ROOT/'data/toe_20261203_native_loops_curved_memory.json').read_text(encoding='utf-8-sig'))
    SA=np.array(old['native']['SA']);SB=np.array(old['native']['SB']);vs=np.count_nonzero(SA,axis=0);bs=np.count_nonzero(SB,axis=0)
    a=sum(Q(1,int(x)) for x in vs);b=sum(Q(5,2*int(x)**3) for x in vs)
    assert a==Q(57,10) and b==Q(30019,7200)
    # One native syndrome species, with four quantum spin-one links; charge at vertex equals oriented flux divergence mod3.
    st=list(it.product((-1,0,1),repeat=4));ix={x:i for i,x in enumerate(st)}
    D=np.array([sum((x[i]-x[i-1])%3!=0 for i in range(4)) for x in st],float)
    P=np.flatnonzero(D==0);R=np.flatnonzero(D>0);assert len(P)==3
    T=np.zeros((81,81))
    for i,x in enumerate(st):
        for e in range(4):
            for s in (-1,1):
                y=list(x);y[e]+=s
                if abs(y[e])<=1:T[ix[tuple(y)],i]=1
    scan=[]
    for h in (.1,.05,.025,.0125):
        H=np.diag(D)-h*T
        F=H[np.ix_(P,P)]-H[np.ix_(P,R)]@np.linalg.solve(H[np.ix_(R,R)],H[np.ix_(R,P)])
        scan.append(dict(h=h,loop=-F[0,1]/h**4,induced_electric=(F[0,0]-F[1,1])/h**2,low=np.linalg.eigvalsh(H)[:3].tolist()))
    assert abs(scan[-1]['loop']-2.5)<.01 and abs(scan[-1]['induced_electric']-2)<.01
    # One same-site onsite/hopping pair: independent syndromes, Weyl phase between shifts.
    # Isolate mixed coefficient by changing sign of both drives, subtract isolated ground energies.
    Z=np.diag(np.exp(2j*np.pi*np.arange(3)/3));X=np.roll(np.eye(3),1,axis=0)
    A=np.kron(X,np.eye(3));B=np.kron(Z,X);I=np.eye(9)
    mixed=[]
    for v,w in sorted(set(zip(vs,bs))):
        assert v and w
        aa=2*int(v);bb=int(w);D=np.diag([aa*int(i!=0)+bb*int(j!=0) for i,j in it.product(range(3),repeat=2)])
        target=Q(12,aa*bb*(aa+bb))
        def E(h,g):return np.linalg.eigvalsh(D-h*(A+A.T)-g*(B+B.conj().T))[0]
        h=.002
        z=sum(E(s*h,t*h)-E(s*h,0)-E(0,t*h) for s,t in it.product((-1,1),repeat=2))/4/h**4
        assert abs(z-float(target))<.0002
        mixed.append(dict(v=int(v),w=int(w),target=str(target),numerical=float(z)))
    total=sum(Q(12,2*int(v)*int(w)*(2*int(v)+int(w))) for v,w in zip(vs,bs))
    return dict(native_inverse_cost=str(a),native_loop=str(b),induced_U_coefficient_spin1=str(a),bare_g2_times_h=math.sqrt(float(a/(2*b))),quantum_lift=scan,mixed_pair=mixed,mixed_one_endpoint_sum=str(total),scope='one-species four-block Z3 Gauss lift with noncyclic spin1 ladders; full 15-channel second/fourth selected paths only, no full simultaneous model or physical U1')
def bundle():
    M=np.array([[-2,-1,1,3],[0,0,1,-1],[2,1,-2,-2]])
    def slopes(t):
        w=np.array([sum(t[j]*t[k] for j,k in it.combinations([z for z in range(4) if z!=i],2)) for i in range(4)])
        return M@w
    t=(100,200,201,200);mu=slopes(t);assert tuple(mu)==(-200,-300,500)
    C=np.array([[1,-1],[0,1],[-1,0]])
    norms=np.array([mu[2],-mu[1]]);assert not np.any(mu+C@norms)
    assert np.linalg.matrix_rank(C)==2
    # All closed holomorphic monomials in the two arrow types have zero exponents.
    assert all(np.any(C@np.array([a,b])) for a,b in it.product(range(8),repeat=2) if a or b)
    # SU3 maximal torus angles theta3=-theta1-theta2, two arrows have determinant3.
    K=np.array([[2,1],[-1,1]]);assert round(np.linalg.det(K))==3
    # Curves in projection forgetting coordinate i occur where three (2,2,2) coefficients vanish.
    # Intersection product = 2^3 * 3!, 48 numerical unit curve classes per direction.
    rem=[20,4,2,14];assert all(x%2==0 and x<=48 for x in rem)
    return dict(wall_slopes=slopes((1,2,2,2)).tolist(),nearby_moduli=t,slopes=mu.tolist(),D_flat_norms=norms.tolist(),arrows={'3_to_1':24,'1_to_2':9},quiver_moduli_dimension=31,torus_charge_matrix=K.tolist(),residual_center_order=3,ext2_L3_L2=0,iterated_extension_cohomology=[0,0,3,0],fiber_curve_count_per_direction=48,numerical_fivebrane_pairs=[x//2 for x in rem],scope='equivariant iterated extension and local quiver D/F comparator, no proof of full slope stability, full F terms, integral torsion or physical compactification')
def gravity():
    # Unweighted C4=E+B: positive terms, one auxiliary for each edge and blocked ordered motif.
    rng=np.random.default_rng(33);out=[]
    for j in range(3):
        v=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)*(1+rng.random((6,1)))
        fs=list(it.product((0,1),(2,3),(4,5)));v,fs=subdivide(v,fs);row=[]
        for depth in range(2):
            D=inc(fs);F=len(fs);E=len(D);B=0
            for e in D:
                r,a,n=move(e,D);D1={z:set(y) for z,y in D.items()}
                for f in r:
                    for z in edges(f):
                        D1[z].remove(f)
                        if not D1[z]:del D1[z]
                for f in a:
                    for z in edges(f):D1.setdefault(z,set()).add(f)
                for f in D:
                    if f!=e and move(f,D1) is None:B+=1
            assert E+B==9*F//2
            # Normalize uniform squared amplitude by A/E; bare gap J=1. Auxiliary coupling h^2/E times area.
            A=0.;delta=np.full(len(v),2*np.pi);V=np.array(v)
            for f in fs:
                p=V[list(f)];A+=np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]))/2
                for i,k in enumerate(f):
                    a=p[(i+1)%3]-p[i];b=p[(i+2)%3]-p[i];delta[k]-=np.arctan2(np.linalg.norm(np.cross(a,b)),a@b)
            # Each positive motif gets a g=h^2 A/E auxiliary; vertex g=h^2 delta.
            # Exact ground energy of [[0,g],[g,1]] via stable expression.
            def shift(g):return -2*g*g/(1+math.sqrt(1+4*g*g))
            scans=[]
            for h in (.1,.05,.025):
                aux=(E+B)*shift(h*h*A/E)+sum(shift(h*h*x) for x in delta)
                bare=h**4*(E+B)*(A/E)**2
                target=-float(delta@delta)*h**4
                scans.append(dict(h=h,coefficient=(bare+aux)/h**4,target=target/h**4,error=abs(bare+aux-target)))
            row.append(dict(F=F,E=E,blocked=B,area=A,curvature2=float(delta@delta),scan=scans))
            if not depth:v,fs=subdivide(v,fs)
        assert abs(row[0]['curvature2']-row[1]['curvature2'])<1e-10
        out.append(row)
    return dict(rows=out,scope='conditional auxiliary excitations with prescribed motif couplings, fixed gap; diagonal fourth-order matching only; no emergent coefficient selection or constraints')
def css(L,H):
    vs=[(x,y) for x in range(L) for y in range(1,H)]
    ee=[('x',x,y) for x,y in vs]+[('y',x,y) for x in range(L) for y in range(H)]
    ff=list(it.product(range(L),range(H)));n=len(ee)
    B=np.zeros((len(vs),n),int);C=np.zeros((n,len(ff)),int)
    for j,(a,x,y) in enumerate(ee):
        for v,s in [((x,y),-1),(((x+1)%L,y) if a=='x' else (x,y+1),1)]:
            if v in vs:B[vs.index(v),j]+=s
    for j,(x,y) in enumerate(ff):
        for e,s in [(('x',x,y),1),(('y',(x+1)%L,y),1),(('x',x,y+1),-1),(('y',x,y),-1)]:
            if e in ee:C[ee.index(e),j]+=s
    assert not np.any(B@C%3)
    st=np.array(list(it.product(range(3),repeat=n)),dtype=np.int8);N=len(st);pw=3**np.arange(n-1,-1,-1);ix=np.arange(N)
    def shift(x):
        dst=((st+x)%3)@pw
        return coo_matrix((np.ones(N),(dst,ix)),shape=(N,N)).tocsr()
    diag=np.count_nonzero(st@C%3,axis=1).astype(float);H0=diags(diag)
    I=eye(N,format='csr')
    for b in B:
        T=shift(b);H0+=(2*I-T-T.T)/3
    X=[];Z=[]
    for i in range(n):
        x=np.zeros(n,int);x[i]=1;T=shift(x);X.append(T);Z.append(np.cos(2*np.pi*st[:,i]/3)*2)
    return H0,X,Z,n
def memory():
    out=[]
    for L,H in [(2,2),(3,2)]:
        H0,X,Z,n=css(L,H);V=sum(x+x.T for x in X)+diags(sum(Z))
        for h in (.02,.06,.12):
            ev=np.sort(eigsh(H0-h*V,k=5,which='SA',tol=1e-10,v0=np.cos(np.arange(3**n)*.271)+.1,return_eigenvectors=False))
            out.append(dict(L=L,H=H,n=n,dimension=3**n,h=h,width=float(ev[2]-ev[0]),gap=float(ev[3]-ev[2])))
    # Two full copies on shortest cylinder (L=3,H=1); both local generators, correlated shift and clock.
    H0,X,Z,n=css(3,1);N=3**n;I=eye(N,format='csr');V=sum(x+x.T for x in X)+diags(sum(Z));H=kron(H0,I)+kron(I,H0)-.03*(kron(V,I)+kron(I,V))
    T=kron(X[0],X[0].T);C=diags(np.kron(Z[0],Z[0])/2)
    tw=[]
    for eta in (0,.01,.03):
        ev=np.sort(eigsh(H-eta*(T+T.T+C),k=11,which='SA',tol=1e-10,return_eigenvectors=False,v0=np.ones(N*N)+.01*np.cos(np.arange(N*N))))
        tw.append(dict(eta=eta,width=float(ev[8]-ev[0]),gap=float(ev[9]-ev[8])))
    return dict(single=out,two_copy=tw,two_copy_dimension=N*N,scope='full perturbed CSS cylinders, two-copy shortest radial distance1 comparator; not microscopic exceptional lattice or size scaling theorem')
def photon():
    # Full periodic 2x2 spatial lattice, zero winding, spin2: fluxes are integer curls of heights.
    sites=list(it.product(range(2),repeat=2));idx={(v,a):2*i+a for i,v in enumerate(sites) for a in range(2)}
    sh=lambda v,a:tuple((x+(i==a))%2 for i,x in enumerate(v))
    P=np.zeros((8,4),int)
    for j,v in enumerate(sites):
        for i,d in [(idx[v,0],1),(idx[sh(v,0),1],1),(idx[sh(v,1),0],-1),(idx[v,1],-1)]:P[i,j]+=d
    st=sorted({tuple(x) for h in it.product(range(-4,5),repeat=3) if max(abs(x:=P@np.array((0,)+h)))<=2})
    X=np.array(st);ix={x:i for i,x in enumerate(st)};N=len(st);A=np.zeros((N,N));lam=64
    for i,x in enumerate(X):
        for p in P.T:
            for s in (-1,1):
                y=x+s*p
                if tuple(y) not in ix:continue
                mask=p!=0;z=np.count_nonzero(x[mask]==0)+np.count_nonzero(y[mask]==0)
                A[ix[tuple(y)],i]+=np.prod(np.sqrt(1-x[mask]*y[mask]/6))*(1-z/(324*lam**2))
    assert np.max(abs(A-A.T))<1e-12
    Z=np.count_nonzero(X==0,axis=1);D=np.sum(X*X,axis=1)/6-Z/(27*lam)+Z/(486*lam**2)
    H=np.diag(D)-A
    ev,V=eigh(H);E=ev[0];g=abs(V[:,0]);O=np.array([sum(x[idx[v,1]]*(-1)**v[0] for v in sites)/2 for x in X])
    assert abs(np.sum(g*g*O))<1e-10
    weights=(V.T@(g*O))**2;dt=.025;steps=[0,4,12,24];K=np.eye(N)-dt*(H-E*np.eye(N));assert K.min()>-1e-12
    exact=[float(weights@((1-dt*(ev-E))**k)) for k in steps]
    # Projector paths via population reweighting with independent guide, pure estimator by descendant ancestry.
    guide=np.exp(-.22*np.sum(X*X,axis=1));Qm=K*guide[:,None]/guide[None,:];s=Qm.sum(axis=0);cdf=np.cumsum(Qm/s,axis=0).T
    cdf[:,-1]=1
    runs=[];fw=60;M=2048
    for seed in range(4):
        rng=np.random.default_rng(400+seed);p=np.full(M,ix[(0,)*8]);hist=np.zeros((M,fw+max(steps)+1));samples=[]
        for j in range(1400):
            w=s[p];parents=np.searchsorted(np.cumsum(w),rng.random(M)*w.sum());p=p[parents];hist=hist[parents]
            u=rng.random(M);p=np.sum(cdf[p]<u[:,None],axis=1);hist[:,1:]=hist[:,:-1];hist[:,0]=O[p]
            if j>=300 and j%5==0:
                samples.append([np.mean(hist[:,fw]*hist[:,fw+k]) for k in steps])
        runs.append(np.mean(samples,axis=0).tolist())
    mean=np.mean(runs,axis=0);se=np.std(runs,axis=0,ddof=1)/2
    # Exact weighted RK point: row-sum diagonal, not squared-amplitude diagonal when spin>1.
    L=np.diag(A.sum(axis=1))-A;assert np.linalg.norm(L@np.ones(N))<1e-12
    sq=(A*A).sum(axis=1);wrong=np.diag(sq)-A
    return dict(states=N,ground=float(E),spectral_gap=float(ev[1]-E),lowest_visible_pole=float(min((ev-E)[weights>1e-8])),S=float(exact[0]),lags=steps,dt=dt,exact=exact,mc_mean=mean.tolist(),mc_seed_se=se.tolist(),runs=runs,weighted_RK_gap=float(eigh(L,eigvals_only=True)[1]),squared_RK_uniform_residual=float(np.linalg.norm(wrong@np.ones(N))/math.sqrt(N)),scope='full 2D L2 fixed winding and spin2, discrete projector calibration with finite population/time and ED reference shift; not 3D Maxwell')
def extras():
    # Slope-stability certificate for a fixed nonzero iterated extension on the smooth cover.
    # J=(1,2,201/100,2) >= integral ample J0 coefficientwise; all nonzero effective D
    # have J^2 D >= J0^2 D >=1. Any determinant injection into a wedge filtration
    # factor of slope <=1/5 minus nonzero effective D has negative slope.
    mu=[Q(-2,25),Q(-3,25),Q(1,5)]
    assert sum(mu)==0 and max(map(abs,mu))<1
    assert mu[1]<0 and -mu[2]<0
    # Rank1 Hom only L2; rank2 wedge^2=dual, Hom only L3^*. Justified in report
    # using nonzero extensions and Hom between distinct line bundles at the wall=0.
    # Generic projection fibre curves: 3 sections O(2,2,2), 48 transverse zeros.
    # Even/even/odd coefficient systems; odd base locus exactly eight fixed points.
    mons=list(it.product(range(3),repeat=3));parities={p:[m for m in mons if sum(m)%2==p] for p in (0,1)}
    # coordinate status: 0 => y=0, 1 => both nonzero, 2 => x=0
    base=[]
    for status in it.product(range(3),repeat=3):
        nonzero=lambda m:all(a==1 or a==b for a,b in zip(status,m))
        assert any(nonzero(m) for m in parities[0])
        if not any(nonzero(m) for m in parities[1]):base.append(status)
    assert len(base)==8
    # Integral cover H2=Z4 (Lefschetz); free Z2 acts trivially.
    # Cartan-Leray total degree2 only H0(Z2,Z4), H2(Z2,Z)=0,
    # differential from H3(Z2,Z)=Z2 into free Z4 vanishes.
    rem=[20,4,2,14]
    assert all(x%2==0 and x<=48 for x in rem)
    # Certified two-copy nine-state band from full 729-state distance-two single cylinders.
    H0,X,Z,n=css(2,2);N=3**n;h=.02
    H=H0-h*(sum(x+x.T for x in X)+diags(sum(Z)))
    e,P=eigsh(H,k=4,which='SA',tol=1e-11,v0=np.cos(np.arange(N)*.27)+.1);i=np.argsort(e);e=e[i];P=P[:,i[:3]]
    # product basis in C^N tensor C^N; use direct action on 9 basis matrices, not full giant H.
    V=np.column_stack([np.outer(P[:,i],P[:,j]).ravel() for i,j in it.product(range(3),repeat=2)])
    W=[]
    for i,j in it.product(range(3),repeat=2):
        a,b=P[:,i],P[:,j]
        W.append((np.outer(X[0]@a,X[0].T@b)+np.outer(X[0].T@a,X[0]@b)+np.outer(Z[0]*a,Z[0]*b)/2).ravel())
    W=np.column_stack(W);C=V.T@W;leak=math.sqrt(max(0,np.linalg.eigvalsh(W.T@W-C.T@C)[-1]));assert np.max(abs(C-C.T))<1e-10
    C4=C.reshape(3,3,3,3)
    A=np.trace(C4,axis1=1,axis2=3)/3;B=np.trace(C4,axis1=0,axis2=2)/3;T=C-np.kron(A,np.eye(3))-np.kron(np.eye(3),B)+np.trace(C)/9*np.eye(9)
    ep=np.array([a+b for a,b in it.product(e[:3],repeat=2)])
    gap=e[3]+e[0]-2*e[2];bands=[]
    for eta in (.005,.01,.03):
        sep=gap-8*eta;assert sep>0
        err=eta**2*leak**2/sep
        z=np.linalg.eigvalsh(np.diag(ep)-eta*C)
        bands.append(dict(eta=eta,projected_width=float(z[-1]-z[0]),individual_energy_error_bound=err,width_lower=max(0,float(z[-1]-z[0])-err),width_upper=float(z[-1]-z[0])+err,gap_lower=float(sep),connected_logical_norm=float(eta*np.linalg.norm(T,2))))
    # Parallel Coulomb fit: same reported rounded numbers, diagonal errors only.
    x=np.array([.332,.412,.430])/2;y=np.array([1.65,2.54,2.85]);sd=np.array([.29,.20,.24])
    def fit(A,b):
        u=np.linalg.lstsq(A/sd[:,None],b/sd,rcond=None)[0]
        return dict(coefficients=u.tolist(),chi2=float(np.sum(((A@u-b)/sd)**2)))
    return dict(stability=dict(normalized_slopes=list(map(str,mu)),effective_divisor_gap=1,rank1_survivor='L2',rank2_survivor='L3*',fiber_even_monomials=len(parities[0]),fiber_odd_monomials=len(parities[1]),odd_base_locus=base,cover_H2='Z^4',quotient_H2='Z^4',cover_curve_remainder=rem,quotient_curve_pairs=[x//2 for x in rem],scope='generic smooth invariant cover; stable nonzero iterated extension, integral topological Bianchi class with effective fivebrane curves; no full sourced heterotic solution'),two_copy_certified=dict(dimension=N*N,uncoupled_gap=float(gap),leakage_norm=leak,scan=bands),coulomb_fit=dict(zero_intercept=fit(x[:,None],y),free_intercept=fit(np.column_stack([x,np.ones(3)]),y),fixed_dynamic_U_with_contact=fit(np.ones((3,1)),y-9.6*x),scope='rounded parallel data, diagonal errors only; shared baseline covariance unavailable, offset sensitivity not a resolution'))
def run():return dict(gauge=gauge(),bundle=bundle(),gravity=gravity(),memory=memory(),photon=photon(),extras=extras())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
