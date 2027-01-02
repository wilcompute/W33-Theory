"""Regular signed multigraph trion lift, microscopic Gauss control and native cone.

All energies are dimensionless model energies. No measured masses or couplings.
"""
import itertools as it, json, math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.linalg import eigh

HERE=Path(__file__).resolve().parent
ZERO=(0,0,0)

def canonical(i,j,d,a):
    # oriented edge (i at cell x -> j at x+d), hopping matrix entry A[j,i]
    if (i,j,d)>(j,i,tuple(-x for x in d)):
        return j,i,tuple(-x for x in d),complex(a).conjugate()
    return i,j,d,complex(a)

def collect(raw,N):
    weights={}
    for i,j,d,a in raw:
        assert i!=j or d!=ZERO
        i,j,d,a=canonical(i,j,d,a)
        weights[i,j,d]=weights.get((i,j,d),0)+a
    clean={}
    for e,a in weights.items():
        assert int(a.real)==a.real and int(a.imag)==a.imag
        if a:clean[e]=complex(a)
    return clean

def lift(weights,N):
    """Duplicate each Gaussian-integer component, then degree-balance by cancelling pairs."""
    edges=[];degree=np.zeros(N,dtype=int)
    def append(i,j,d,u):
        edges.append((i,j,d,complex(u)));degree[i]+=1;degree[j]+=1
    for (i,j,d),a in sorted(weights.items()):
        for component,u in [(int(a.real),1),(int(a.imag),1j)]:
            if not component:continue
            # actual third order -6 t^3 u^3/K^2, duplicate gives +12 a.
            wanted=complex(np.sign(component))*u
            root=(-wanted)**3
            assert root**3==-wanted
            for _ in range(2*abs(component)):append(i,j,d,root)
    initial=degree.copy()
    D=int(max(degree))
    # deficits counted in pairs. A loop is allowed only with nonzero spatial displacement.
    # Increase D until a loop-free multigraph completion is possible; parity total must be even.
    while True:
        deficits=(D-degree)//2
        if deficits.sum()%2==0 and max(deficits)<=deficits.sum()/2:break
        D+=2
        if D>max(degree)+2*N+2:raise ValueError("completion parity")
    # greedily pair largest deficits, preserves max<=sum/2 and even sum
    deficits=list(map(int,(D-degree)//2)); cancellations=[]
    while sum(deficits):
        i,j=sorted(range(N),key=lambda i:(-deficits[i],i))[:2]
        assert deficits[j]>0
        deficits[i]-=1;deficits[j]-=1
        append(i,j,ZERO,1);append(i,j,ZERO,-1);cancellations.append((i,j))
    assert np.all(degree==D)
    return edges,initial,D,cancellations

def symbol(W,N,k):
    M=np.zeros((N,N),complex)
    for (i,j,d),a in W.items():
        z=a*np.exp(-1j*np.dot(k,d));M[j,i]+=z;M[i,j]+=z.conjugate()
    return M

def lifted_symbol(edges,N,k):
    M=np.zeros((N,N),complex)
    for i,j,d,u in edges:
        z=(-u**3/2)*np.exp(-1j*np.dot(k,d));M[j,i]+=z;M[i,j]+=z.conjugate()
    return M

def native(h=1,dim=3):
    # Local marked edge is bits 0,1; complementary bits 2,3.
    # First complementary recording swaps endpoint bits; fSWAP minus if both occupied.
    R=16;spin=2;N=2*R*spin;raw=[];A=np.zeros((R,R))
    for s in range(R):
        for x in range(4):
            if s>>x&1:continue
            q=s|(1<<x);sign=1
            if x>=2 and not(s&12):
                b=s&3;q=(q&~3)|((b&1)<<1)|((b&2)>>1)
                sign=-1 if b==3 else 1
            A[q,s]+=sign
    assert np.max(abs(np.linalg.matrix_power(A,5)))==0
    def ix(flag,s,j):return (flag*R+s)*spin+j
    for s,j in it.product(range(R),range(spin)):
        # D upper-right: h+W(k) where W=4 sum (1-cos)^2
        raw.append((ix(1,s,j),ix(0,s,j),ZERO,h+6*dim))
        for q in range(R):
            if A[q,s]:raw.append((ix(1,s,j),ix(0,q,j),ZERO,3*A[q,s]))
        for a in range(dim):
            e=tuple(int(i==a)for i in range(3))
            for v,c in [(-1,-4),(1,-4),(-2,1),(2,1)]:
                raw.append((ix(1,s,j),ix(0,s,j),tuple(v*x for x in e),c))
    # With exp(-ikd) convention, coefficient i sigma_j yields +2 sin k sigma_j.
    P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
    for f,s,a in it.product(range(2),range(R),range(dim)):
        e=tuple(int(i==a)for i in range(3))
        for i,j in it.product(range(2),repeat=2):
            z=1j*(-1)**f*P[a][j,i]
            if z:raw.append((ix(f,s,i),ix(f,s,j),e,z))
    W=collect(raw,N)
    # invariant S2 x S2 count projection
    C=np.zeros((16,9))
    for s in range(16):C[s,(s&3).bit_count()*3+(s&12).bit_count()]=1
    C/=np.linalg.norm(C,axis=0)[None,:]
    proj=np.kron(np.eye(2),np.kron(C,np.eye(2)))
    D=C.T@(h*np.eye(R)+3*A)@C
    return W,N,A,P,proj,D

def parallel_stats(edges,N):
    from collections import Counter
    neighbors=[Counter()for _ in range(N)]
    for i,j,d,u in edges:
        neighbors[i][j,d]+=1
        neighbors[j][i,tuple(-x for x in d)]+=1
    deg=[sum(c.values())for c in neighbors]
    P=[sum(m*(m-1)//2 for m in c.values())for c in neighbors]
    q4=[(12*deg[i]+12*(deg[i]*(deg[i]-1)//2)+21*P[i]+
         1.5*sum(m*(deg[j]-m)for (j,d),m in neighbors[i].items()))for i in range(N)]
    return deg,P,q4

def local_fourth(edges,N):
    # Finite graph, no translations. Compute all two-hop states reachable
    # from an intact trion with first link electric cost 1.
    from collections import defaultdict
    adjacency=[[]for _ in range(N)]
    for e,(i,j,d,u)in enumerate(edges):
        assert d==ZERO
        adjacency[i].append((j,e,-1,u));adjacency[j].append((i,e,1,u.conjugate()))
    def hops(p,eta):
        for f,x in enumerate(p):
            for y,e,step,u in adjacency[x]:
                q=list(p);q[f]=y;E=list(eta);E[e]=(E[e]+step)%3
                yield tuple(q),tuple(E),u
    results=[]
    for x in range(N):
        Q=defaultdict(complex)
        for p,e,u in hops((x,x,x),(0,)*len(edges)):
            assert sum(a!=0 for a in e)==1
            for q,f,v in hops(p,e):
                if any(f):Q[q,f]+=u*v
        results.append(sum(abs(a)**2/sum(e!=0 for e in eta)for (p,eta),a in Q.items()))
    deg,Pa,pred=parallel_stats(edges,N)
    assert max(abs(a-b)for a,b in zip(results,pred))<1e-10
    return dict(degrees=deg,parallel_pairs=Pa,exact_local_path_values=results,formula=pred)

def fourth_controls():
    # All nodes degree four, but parallel pairs only at vertices 0 and 1.
    miss={(0,1),(0,2),(0,3),(1,4),(1,5)}
    E=[(i,j,ZERO,1)for i,j in it.combinations(range(6),2) if (i,j)not in miss]
    E.extend([(0,1,ZERO,1),(0,1,ZERO,1j)])
    ctrl=local_fourth(E,6)
    assert ctrl['degrees']==[4]*6 and ctrl['parallel_pairs']==[1,1,0,0,0,0]
    assert ctrl['formula']==[156,156,138,138,138,138]
    # Irregular simple and multigraph controls.
    ctrl2=local_fourth([(0,1,ZERO,1),(0,1,ZERO,-1),(0,2,ZERO,1j),(1,3,ZERO,-1j),(1,2,ZERO,1)],4)
    return [ctrl,ctrl2]

def balanced_native_lift(W,N):
    generic,d0,d,c=lift(W,N)
    base=generic[:-2*len(c)] if c else generic[:]
    # Complete the four marked/unmarked bit histories: for each occupied bit,
    # add a six-link cancellation bundle from flag1 to the lower-grade flag0.
    # Nothing overlaps the positively represented grade-raising mass routes.
    def ix(flag,s,j):return (flag*16+s)*2+j
    balanced=base[:];repair=[]
    for s,j in it.product(range(16),range(2)):
        for i in range(4):
            if s>>i&1:
                a,b=ix(1,s,j),ix(0,s^(1<<i),j)
                for _ in range(3):balanced.extend([(a,b,ZERO,1),(a,b,ZERO,-1)])
                repair.append((a,b))
    deg,P,q4=parallel_stats(balanced,N)
    assert len(set(deg))==len(set(P))==len(set(q4))==1
    assert deg[0]==d and len(balanced)==len(generic)
    _,Pold,q4old=parallel_stats(generic,N)
    return balanced,d0,d,repair,Pold,q4old

def symmetry_certificate(edges):
    from collections import Counter
    def permute(i,p):
        f,sj=divmod(i,32);s,j=divmod(sj,2)
        ss=sum(((s>>a)&1)<<p[a] for a in range(4))
        return (16*f+ss)*2+j
    def counts(perm):
        return Counter(canonical(permute(i,perm),permute(j,perm),d,u)for i,j,d,u in edges)
    ident=counts((0,1,2,3));n=0
    for marked in [(0,1),(1,0)]:
        for other in [(2,3),(3,2)]:
            assert counts(marked+other)==ident;n+=len(edges)
    return n

def gravity_exponents():
    out=[]
    # exact integer exponent identities including signed rescue; no coefficients fitted.
    for a,b in [(1,1),(1,2),(2,4),(0,0),(-1,-2),(2,1)]:
        A=2*a-b;B=3*a-2*b
        for n in (.9,1.1):
            t=.03*n**a;K=2*n**b
            assert abs((t*t/K)/(.03**2/2)-n**A)<1e-12
            assert abs((t**3/K**2)/(.03**3/4)-n**B)<1e-12
        out.append(dict(a=a,b=b,self_energy_exponent=A,composite_exponent=B))
    assert out[4]['self_energy_exponent']==0 and out[4]['composite_exponent']==1
    return dict(power_law_scaling=out,scope='If both elementary rates are monotone in lapse then cancellation of dominant binding shift makes gap response nonpositive. Independent vacuum counterterm or nonmonotone microphysics needed.')

def cone():
    W,N,A,P,C,D=native();edges,d0,d,c,oldP,oldQ4=balanced_native_lift(W,N)
    symchecks=symmetry_certificate(edges)
    g=np.linalg.svd(D,compute_uv=False)[::-1]
    expected=np.array([.000744908134518,.0840213150677117,.405202322096088])
    assert np.max(abs(g[:3]-expected))<1e-10
    rng=np.random.default_rng(20270102);test=[]
    for k in [np.zeros(3),*rng.uniform(-np.pi,np.pi,(32,3))]:
        H=symbol(W,N,k);He=lifted_symbol(edges,N,k);Hp=C.T@H@C
        assert np.max(abs(H-He))<2e-12
        wl=4*sum((1-np.cos(k))**2)
        K=sum((2*np.sin(k[j])*P[j] for j in range(3)),np.zeros((2,2),complex))
        T=np.kron(np.eye(16),K);DD=np.kron((1+wl)*np.eye(16)+3*A,np.eye(2))
        HH=np.block([[T,DD],[DD.T,-T]])
        assert np.max(abs(H-HH))<1e-12 and np.max(abs(H@C-C@Hp))<2e-12
        gp=np.linalg.svd(D+wl*np.eye(9),compute_uv=False)
        es=np.sqrt(gp**2+4*sum(np.sin(k)**2))
        target=np.sort(np.repeat(np.r_[-es,es],2));ev=np.linalg.eigvalsh(Hp)
        err=float(np.max(abs(ev-target)));assert err<1e-11
        test.append(dict(momentum=k.tolist(),spectral_error=err,lift_error=float(np.max(abs(H-He)))))
    slopes=[]
    for dk in [.04,.02,.01,.005,.002,.001,.0005]:
        Wk=4*(1-np.cos(dk))**2
        gk=np.linalg.svd(D+Wk*np.eye(9),compute_uv=False)[::-1]
        gaps=np.sqrt(gk[:3]**2+4*np.sin(dk)**2)
        c2=(gaps*gaps-g[:3]**2)/dk**2
        ratio=2*g[:3]*(gaps-g[:3])/dk**2
        slopes.append(dict(k=dk,c_squared=c2.tolist(),twice_mass_times_energy_curvature=ratio.tolist()))
    assert np.max(abs(np.array(slopes[-1]['c_squared'])-4))<2e-6
    W0,N0,A0,P0,C0,D0=native(h=0)
    corners=[]
    for k in it.product((0.,np.pi),repeat=3):
        Hp=C0.T@symbol(W0,N0,k)@C0
        ev=np.linalg.eigvalsh(Hp)
        corners.append(dict(momentum=list(k),minimum_absolute_energy=float(min(abs(ev))),zeros=int(sum(abs(ev)<1e-9))))
    assert corners[0]['zeros']==12 and all(c['zeros']==0 for c in corners[1:])
    # Uniform one-trion Feshbach spectral bound in dimensionless K=1.
    # Low P space diagonal shift, exact third-order graph, remainder E and two insertions.
    bounds=[]
    for t in [1e-4,1e-6,1e-8,1e-10,1e-12]:
        v=3*d*t; w2=3*d*t*t
        eb=w2/(1-v);s=v+eb
        B=w2*eb+w2*s*s/(1-s)
        B5=w2*(2*v*eb+eb*eb+s**3/(1-s))
        bounds.append(dict(t=t,bound=B,bound_over_composite_hop=B/(12*t**3),bound_over_smallest_gap=B/(12*t**3*g[0]),fourth_balanced_bound=B5,fourth_balanced_bound_over_composite_hop=B5/(12*t**3),fourth_balanced_bound_over_smallest_gap=B5/(12*t**3*g[0])))
    _,Pa,q4=parallel_stats(edges,N)
    fourth_centered=[9*d*d-z for z in q4]
    return dict(full_raw_singular_values=np.linalg.svd(np.eye(16)+3*A,compute_uv=False)[::-1].tolist(),full_microscopic_symmetry_link_checks=symchecks,generic_padding_parallel_pair_range=[min(oldP),max(oldP)],generic_padding_fourth_spread=max(oldQ4)-min(oldQ4),parallel_pairs=Pa,fourth_irreducible=q4,fourth_centered=fourth_centered,fourth_centered_spread=max(fourth_centered)-min(fourth_centered),raw_orbitals=N,degree_before=d0.tolist(),degree_after=d,physical_edges_per_cell=len(edges),cancelling_six_link_bundles=len(c),cancelling_pairs=3*len(c),light_gaps=g[:3].tolist(),full_count_gaps=g.tolist(),full_symbol_controls=test,curvatures=slopes,massless_corners=corners,uniform_feshbach_bounds=bounds)

def finite_graph():
    weights=collect([(0,1,ZERO,1),(1,2,ZERO,1j),(2,3,ZERO,-1)],4)
    edges,d0,D,pairs=lift(weights,4)
    assert len(edges)==8 and D==4 and pairs==[(0,3)]
    V=4;E=len(edges)
    # spanning tree first copy of consecutive edges 
    tree=[]
    for i in range(3):tree.append(next(k for k,(a,b,d,u)in enumerate(edges) if a==i and b==i+1))
    free=[k for k in range(E)if k not in tree]
    incidence=np.zeros((V,E),int)
    for k,(a,b,d,u)in enumerate(edges):incidence[a,k]+=1;incidence[b,k]-=1
    F=np.asarray(list(it.product(range(3),repeat=len(free))),int)
    inv=np.rint(np.linalg.inv(incidence[:-1,tree])).astype(int)
    assert np.array_equal(incidence[:-1,tree]@inv,np.eye(V-1,dtype=int))
    S=[]
    for pos in it.product(range(V),repeat=3):
        n=np.bincount(pos,minlength=V);eta=np.zeros((len(F),E),int);eta[:,free]=F
        eta[:,tree]=(n[:-1][None,:]-F@incidence[:-1,free].T)@inv.T%3
        assert np.all((eta@incidence.T-n[None,:])%3==0)
        S.extend((pos,tuple(map(int,e)))for e in eta)
    ix={x:i for i,x in enumerate(S)};nstate=len(S)
    ee=np.array([e for p,e in S]);posn=np.array([p for p,e in S])
    degree=np.count_nonzero(ee,axis=1)
    rows=[];cols=[];vals=[];elabel=[]
    for j,(p,e)in enumerate(S):
        for k,(a,b,d,u)in enumerate(edges):
            for flavor,x in enumerate(p):
                if x==a:y=b;step=-1;phase=u
                elif x==b:y=a;step=1;phase=u.conjugate()
                else:continue
                pp=list(p);pp[flavor]=y;ep=list(e);ep[k]=(ep[k]+step)%3
                i=ix[tuple(pp),tuple(ep)];rows.append(i);cols.append(j);vals.append(phase);elabel.append(k)
    T=coo_matrix((vals,(rows,cols)),shape=(nstate,nstate)).tocsr()
    assert (T-T.getH()).nnz==0
    P0=np.flatnonzero(degree==0);Q0=np.flatnonzero(degree!=0)
    assert np.array_equal(posn[P0,:],np.repeat(np.arange(V)[:,None],3,axis=1))
    C=T[Q0,:][:,P0].toarray();Q=T[Q0,:][:,Q0];Dq=degree[Q0];R=C/Dq[:,None]
    S2=C.conj().T@R;S3=R.conj().T@(Q@R);X=Q@R;S4=X.conj().T@(X/Dq[:,None])
    A=symbol(weights,4,np.zeros(3));assert np.max(abs(S2-12*np.eye(V)))<1e-12;assert np.max(abs(S3+12*A))<1e-12
    tcontrols=[]
    for t in [.02,.01,.005,.002]:
        # solve actual full sparse Feshbach band by convergent Neumann resolvent.
        est=np.linalg.eigvalsh(-t*t*S2-t**3*S3)
        def eff(e):
            diag=Dq-e
            v=C/diag[:,None];r=v.copy()
            for k in range(60):
                v=t*(Q@v)/diag[:,None];r+=v
                if max(abs(v.ravel()))<1e-17:break
            assert max(abs((diag[:,None]*r-t*(Q@r)-C).ravel()))<1e-12
            return -t*t*C.conj().T@r
        actual=[]
        for j,e in enumerate(est):
            for k in range(20):
                p=np.linalg.eigvalsh(eff(e))[j]
                if abs(e-p)<1e-14:e=p;break
                e=p
            actual.append(float(e))
        actual=np.asarray(actual)
        err=float(max(abs(actual-est)))
        # fourth-order corrections use E-dependent Feshbach term +12 t^2 E.
        corrected=np.linalg.eigvalsh((-t*t*S2-t**3*S3-t**4*S4)/(1+12*t*t))
        err4=float(max(abs(actual-corrected)))
        assert err/t**4<2000 and err4/t**5<2000
        tcontrols.append(dict(t=t,actual=actual.tolist(),third_order=est.tolist(),fourth_order=corrected.tolist(),error_over_t4=err/t**4,error4_over_t5=err4/t**5))
    # Check a nonuniform midpoint lapse: scale microscopic penalties and hops by same edge factor.
    n=np.array([1.,1.2,.8,1.05])
    lapse=np.array([(n[a]+n[b])/2 for a,b,d,u in edges])
    Eweighted=(ee!=0)@lapse
    TL=coo_matrix((np.array(vals)*lapse[elabel],(rows,cols)),shape=(nstate,nstate)).tocsr()
    CL=TL[Q0,:][:,P0].toarray();QL=TL[Q0,:][:,Q0];RL=CL/Eweighted[Q0,None]
    S2L=CL.conj().T@RL;S3L=RL.conj().T@(QL@RL)
    predicted2=np.zeros(V)
    predicted3=np.zeros((V,V),complex)
    for (i,j,d,u),le in zip(edges,lapse):
        predicted2[i]+=3*le;predicted2[j]+=3*le
        predicted3[j,i]+=6*le*u**3;predicted3[i,j]+=6*le*u.conjugate()**3
    assert np.max(abs(S2L-np.diag(predicted2)))<1e-12
    assert np.max(abs(S3L-predicted3))<1e-12
    return dict(states=nstate,physical_edges=len(edges),original_degree=d0.tolist(),regular_degree=D,cancellation_pairs=pairs,second_order_diagonal=S2.diagonal().real.tolist(),third_order_matrix_real=S3.real.tolist(),third_order_matrix_imag=S3.imag.tolist(),fourth_order_diagonal=S4.diagonal().real.tolist(),fourth_order_offdiagonal_max=float(np.max(abs(S4-np.diag(S4.diagonal())))),microscopic_eigenvalues=tcontrols,
                lapse=dict(site=n.tolist(),edge=lapse.tolist(),second_order_diagonal=S2L.diagonal().real.tolist(),third_order_matrix_real=S3L.real.tolist(),third_order_matrix_imag=S3L.imag.tolist()))

def main():
    out={'scope':'Regular graph lifts chosen finite-range signed integer adjacency with neutral Z3 trion exchanges. Common cone only centered strong-coupling one-trion sector. No physical mass fit, vacuum, or gravity theory.','native':cone(),'finite_gauss':finite_graph(),'fourth_local_controls':fourth_controls(),'gravity_exponents':gravity_exponents()}
    (HERE/'equal_exchange.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS native regular graph, exact momentum identities, actual microscopic Gauss spectrum and lapse response')
if __name__=='__main__':main()
