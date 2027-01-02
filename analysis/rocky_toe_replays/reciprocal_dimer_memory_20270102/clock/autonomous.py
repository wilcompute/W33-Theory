"""Correlated exchange clocks; exact slice obstruction and autonomous selector.
Run python autonomous.py, writes adjacent reproducible certificate.
"""
import itertools as it, json, math
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix, eye
from scipy.sparse.linalg import eigsh, cg, LinearOperator

def rank_mod(A,p=10007):
    a=np.array(A,dtype=np.int64)%p
    i=0
    for j in range(a.shape[1]):
        nz=np.flatnonzero(a[i:,j])
        if not len(nz): continue
        k=i+int(nz[0]); a[[i,k]]=a[[k,i]]
        a[i]=(a[i]*pow(int(a[i,j]),-1,p))%p
        a[i+1:]=(a[i+1:]-a[i+1:,j,None]*a[i])%p
        i+=1
        if i==a.shape[0]: break
    return i

def comp_info(n,edges):
    C=set(it.combinations(range(n),2))-set(edges)
    adj=[[] for _ in range(n)]
    for i,j in C: adj[i].append(j); adj[j].append(i)
    color={}; components=[]; bip=[]
    for u in range(n):
        if u in color: continue
        color[u]=0; q=[u]; ok=True
        for x in q:
            for y in adj[x]:
                if y not in color: color[y]=1-color[x]; q.append(y)
                elif color[y]==color[x]: ok=False
        components.append(q); bip.append(ok)
    return components,bip

def slice_obstruction():
    rng=np.random.default_rng(329)
    rows=[]; counts={}
    for n in [4,6,8,10,12,14]:
        es=list(it.combinations(range(n),2))
        # Include full graphs, complements bipartite and disconnected, sparse paths/rings,
        # all labelled graphs for n=4 and reproducible random controls.
        if n==4: Eset=[tuple(e for i,e in enumerate(es) if (s>>i)&1) for s in range(2**len(es))]
        else:
            Eset=[tuple(es),(),tuple((i,i+1) for i in range(n-1)),tuple((*[(i,i+1) for i in range(n-1)],(0,n-1))),
                tuple(e for e in es if (e[0]<n//2)==(e[1]<n//2))]
            Eset+= [tuple(e for e in es if rng.random()<p) for p in [.15,.35,.6,.85] for _ in range(8)]
        for k in (2,n//2,n-2):
            if not 2<=k<=n-2: continue
            occ=np.array([[int(i in s) for i in range(n)] for s in it.combinations(range(n),k)],np.int64)
            for E in Eset:
                X=np.hstack([occ,np.column_stack([occ[:,i]*occ[:,j] for i,j in E])]) if E else occ
                A=X[1:]-X[:1]
                rank=rank_mod(A)
                C,bip=comp_info(n,E)
                nullity=n+len(E)-rank
                # b_ij=u_i+u_j exactly; kernel parameter c plus one u per bipartite complement component.
                target=1+sum(bip)
                assert nullity==target,(n,k,E,nullity,target)
                counts[str(n)]=counts.get(str(n),0)+1
                if k==n//2 and E in Eset[:5] and n!=4:
                    rows.append(dict(n=n,k=k,edges=len(E),complement_components=len(C),bipartite_components=sum(bip),nullity=nullity))
    return dict(total=sum(counts.values()),counts=counts,controls=rows,prime=10007)

def construct_dicke():
    rows=[]
    for n in [4,6,8,10]:
        es=list(it.combinations(range(n),2)); k=n//2
        # Complement with unbalanced bipartite star (plus even components) or
        # one isolated vertex / dominating interaction site.
        comps=[[(0,i) for i in range(1,n)],[(0,i) for i in range(1,3)],
               [(0,i) for i in range(1,n-1)],[(i,i+1) for i in range(1,n-1)]]
        # include independent odd component with an isolated exact selecting vertex
        comps.append(list(it.combinations(range(1,n),2)))
        for C in comps:
            E=tuple(sorted(set(es)-set(C)))
            graph_adj=[set() for _ in range(n)]
            for i,j in E:graph_adj[i].add(j);graph_adj[j].add(i)
            seen={0}; q=[0]
            for i in q:
                for j in graph_adj[i]-seen:seen.add(j);q.append(j)
            if len(seen)!=n:continue
            cc,bip=comp_info(n,E); ca=[set() for _ in range(n)]
            for i,j in C:ca[i].add(j);ca[j].add(i)
            u=np.zeros(n)
            for vs,b in zip(cc,bip):
                if not b:continue
                signs={vs[0]:1}; q=[vs[0]]
                for i in q:
                    for j in ca[i]-signs.keys():signs[j]=-signs[i];q.append(j)
                a=sum(signs.values())
                if a:
                    for i,sig in signs.items():u[i]=sig*(1 if a>0 else -1)
                    break
            if np.sum(u)==0:continue
            U=float(np.mean(u)); c=-k*U
            sectors=[]; maxw=0.; gaps=[]
            for l in range(n+1):
                states=[sum(1<<i for i in s) for s in it.combinations(range(n),l)]
                ix={s:i for i,s in enumerate(states)}; L=np.zeros((len(states),len(states))); w=[]
                for a,s in enumerate(states):
                    occ=np.array([(s>>i)&1 for i in range(n)])
                    w.append(float(c*l+(l-k)*(occ@u)))
                    for i,j in E:
                        if occ[i]!=occ[j]:
                            L[a,a]+=1.;L[ix[s^((1<<i)|(1<<j))],a]-=1.
                if 0<l<n:gaps.append(float(np.linalg.eigvalsh(L)[1]))
                maxw=max(maxw,max(abs(x) for x in w))
                sectors.append((L,np.array(w)))
            gap=min(gaps); delta=min(gap/(8*maxw),gap*U/(8*maxw**2))
            energies=[]
            for l,(L,w) in enumerate(sectors):
                H=L+delta*np.diag(w); ev=np.linalg.eigvalsh(H);energies.append(float(ev[0]))
                if l==k:
                    assert np.max(w)-np.min(w)<1e-12
                    assert abs(ev[0]-delta*c*k)<1e-9
                else:assert ev[0]>delta*c*k+delta*U/2-1e-10
            rows.append(dict(n=n,edges=len(E),complement_edges=len(C),u=u.tolist(),delta=delta,
                exchange_gap=gap,mean_u=U,energies=energies,minimum_other_sector_gap=min(x-energies[k] for i,x in enumerate(energies) if i!=k)))
    return dict(cases=len(rows),controls=rows)

def selector(J,U,mu):
    # direct full ED in all sectors of five binary occupancy registers
    E=[]; V=[]; edges=[(0,i) for i in range(1,5)]
    for k in range(6):
        states=[sum(1<<i for i in s) for s in it.combinations(range(5),k)]
        ix={s:i for i,s in enumerate(states)}
        H=np.zeros((len(states),len(states)))
        for a,s in enumerate(states):
            for i,j in edges:
                bi=(s>>i)&1; bj=(s>>j)&1
                if bi!=bj:
                    H[a,a]+=J; H[ix[s^((1<<i)|(1<<j))],a]-=J
                H[a,a]+=U*bi*bj
            H[a,a]-=mu*k
        ev,v=np.linalg.eigh(H)
        E.append(float(ev[0])); V.append((states,v[:,0],ev))
    analytic=[0.,-mu]
    for k in range(2,5):
        tr=5*J+U*(k-1); det=k*J*U*(k-1)
        analytic.append(2*det/(tr+math.sqrt(tr*tr-4*det))-mu*k)
    analytic.append(4*U-5*mu)
    residual=float(np.max(np.abs(np.array(E)-analytic)))
    center=float(sum(abs(v)**2 for s,v in zip(V[1][0],V[1][1]) if s&1))
    unique=int(np.argmin(E))
    gap=min([x-E[1] for i,x in enumerate(E) if i!=1]+[float(V[1][2][1])-E[1]])
    return dict(J=J,U=U,mu=mu,sector_energies=E,analytic_residual=residual,ground_sector=unique,center=center,gap=gap)

def selector_tests():
    rows=[]
    for J,U in it.product([.2,1.,2.3],[.1,1.,3.]):
        lb=min(2*J*U/(5*J+U),4*J*U/(5*J+3*U),U)
        for p in [.1,.75,.99]:
            row=selector(J,U,p*lb)
            assert row["ground_sector"]==1 and abs(row["center"]-.2)<1e-12 and row["gap"]>0
            assert row["analytic_residual"]<1e-11
            rows.append(row)
    target=selector(1.,1.,.25)
    assert abs(target["gap"]-(3-math.sqrt(7)-.25))<1e-12
    return dict(cases=len(rows)+1,unit_example=target,min_gap=min(r["gap"] for r in rows),max_residual=max(r["analytic_residual"] for r in rows),controls=rows)

def lattice(shape):
    cs=list(it.product(*[range(d) for d in shape])); ix={v:i for i,v in enumerate(cs)}
    edges=[]
    for i,v in enumerate(cs):
        for a,d in enumerate(shape):
            if d==1:continue
            u=list(v);u[a]=(u[a]+1)%d
            edges.append((i,ix[tuple(u)],a))
    pairs=[]
    for i,v in enumerate(cs):
        if v[-1]%2==0:
            u=list(v);u[-1]+=1
            pairs.append((i,ix[tuple(u)],(-1)**sum(v)))
    eta=np.array([(-1)**sum(v) for v in cs])
    return cs,edges,pairs,eta

def af_case(shape,anis=1.):
    cs,edges,pairs,eta=lattice(shape); n=len(cs); M=len(pairs)
    # finite antiferromagnet H=sum J S_i dot S_j; periodic length-2 edges are doubled.
    d=2**n; basis=np.arange(d,dtype=np.int64)
    z=[1.-2.*((basis>>i)&1) for i in range(n)]
    Hdiag=np.zeros(d); rr=[]; cc=[]; vv=[]
    for i,j,a in edges:
        J=anis if a==len(shape)-1 else 1.
        Hdiag+=.25*J*z[i]*z[j]
        s=basis[z[i]!=z[j]]
        rr.append(s^((1<<i)|(1<<j))); cc.append(s); vv.append(np.full(len(s),.5*J))
    rr.append(basis);cc.append(basis);vv.append(Hdiag)
    H=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(d,d)).tocsr()
    sub=np.array([sum(1<<i for i in s) for s in it.combinations(range(n),n//2)],dtype=np.int64)
    hs=H[sub][:,sub]
    v0=np.cos(np.arange(len(sub))*.83412)
    ev,vec=eigsh(hs,k=2,which='SA',tol=2e-11,v0=v0)
    order=np.argsort(ev); E=float(ev[order[0]]); psi=np.zeros(d);psi[sub]=vec[:,order[0]]
    if psi[np.argmax(np.abs(psi))]<0:psi=-psi
    def X(i,v):return v[basis^(1<<i)]
    def Z(i,v):return z[i]*v
    # fixed normalised staggered and tensor sums
    Mz=sum(eta[i]*Z(i,psi) for i in range(n))
    Mx=sum(eta[i]*X(i,psi) for i in range(n))
    L=sum(e*(Z(i,psi)-X(j,psi)) for i,j,e in pairs)
    D=sum(e*(Z(i,psi)+Z(j,psi)-X(i,psi)-X(j,psi)) for i,j,e in pairs)
    T=sum(Z(i,X(j,psi)) for i,j,e in pairs)
    assert np.linalg.norm(L-(Mz+Mx+D)/2)<1e-9
    orth=max(abs(float((Mz+Mx)@D)),abs(float(Mz@Mx)),abs(float(L@T)),abs(float(L@(H@T-E*T))))
    assert orth<2e-7,orth
    # all axes agree, mean of one-qubit spins zero; total raising annihilates singlet
    Splus=sum((((basis>>i)&1)==0)*X(i,psi) for i in range(n))
    assert np.linalg.norm(Splus)<1e-6
    ro=[]; rp=[]
    for i,j,e in pairs:
        r=(psi+e*Z(i,psi)-e*X(j,psi)-Z(i,X(j,psi)))/4
        rpar=(psi+e*Z(i,psi)-e*Z(j,psi)-Z(i,Z(j,psi)))/4
        ro.append(float(psi@r));rp.append(float(psi@rpar))
    assert np.max(np.abs(np.array(ro)-.25))<1e-8
    # selector-ground projected fluctuating F=1/5+4/5 R. Normalise sum by sqrt(M).
    w=(L-T)/(5*math.sqrt(M)); w-=psi*(psi@w)
    v2=float(w@w); fs=float(w@(H@w-E*w))
    assert fs>0
    Aop=LinearOperator((d,d),matvec=lambda x:H@x-E*x+psi*(psi@x),dtype=float)
    g,info=cg(Aop,w,rtol=2e-9,atol=1e-12,maxiter=1000)
    assert info==0 and np.linalg.norm(Aop@g-w)<2e-6
    chi=2*float(w@g)
    lower=2*v2*v2/fs
    assert chi+1e-6>=lower
    # sum rule comparison: exact gate spectrum includes independent local selector fluctuations,
    # but projected weight already proves a low-energy contribution.
    return dict(shape=shape,anisotropy=anis,n=n,E_ground=E,sector_gap=float(ev[order[1]]-E),
        sumspin_residual=float(np.linalg.norm(Splus)),orthogonal_readiness=.2+.8*float(np.mean(ro)),
        parallel_readiness=.2+.8*float(np.mean(rp)),order_square=float(Mz@Mz)/n**2,
        L_square=float(L@L),M_z_square=float(Mz@Mz),decomposition_orthogonality_residual=orth,
        projected_gate_weight=v2,projected_gate_fsum=fs,weight_mean_energy=fs/v2,
        static_susceptibility=chi,cauchy_lower=lower,
        static_linear_piece_lower=2*(float(Mz@Mz)/(50*M))**2/fs)

def momentum_case(shape,h,axis):
    # Global spin rotation relative to prior notation: select z-order and use X_A,Y_B.
    cs,edges,pairs,eta=lattice(shape); n=len(cs); M=len(pairs)
    d=2**n; basis=np.arange(d,dtype=np.int64)
    z=[1.-2.*((basis>>i)&1) for i in range(n)]
    Hdiag=sum(-h*.5*eta[i]*z[i] for i in range(n))
    rr=[]; cc=[]; vv=[]
    for i,j,a in edges:
        Hdiag+=.25*z[i]*z[j]
        b=basis[z[i]!=z[j]]
        rr.append(b^((1<<i)|(1<<j)));cc.append(b);vv.append(np.full(len(b),.5))
    rr.append(basis);cc.append(basis);vv.append(Hdiag)
    H=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(d,d)).tocsr()
    ev,v=eigsh(H,k=1,which='SA',tol=2e-10,v0=np.cos(np.arange(d)*.4135))
    E=float(ev[0]); psi=v[:,0]
    assert abs(float(sum((psi*psi)@z[i] for i in range(n))))<1e-7
    def X(i,v):return v[basis^(1<<i)]
    def Y(i,v):return -1j*z[i]*X(i,v)
    readiness=[float(np.vdot(psi,.4*psi+.2*(e*X(i,psi)-e*Y(j,psi)-X(i,Y(j,psi)))).real) for i,j,e in pairs]
    assert max(abs(v-.4) for v in readiness)<1e-8
    k=np.zeros(len(shape));k[axis]=2*np.pi/shape[axis]
    modes=np.exp(1j*np.array(cs)@k)
    def A(sign):
        phases=modes if sign==1 else np.conjugate(modes)
        w=sum(phases[i]*(.4*psi+.2*(e*X(i,psi)-e*Y(j,psi)-X(i,Y(j,psi)))) for i,j,e in pairs)/math.sqrt(M)
        return w-psi*np.vdot(psi,w)
    def B(sign):
        phases=modes if sign==1 else np.conjugate(modes)
        w=sum(phases[i]*Y(i,psi)*.5 for i in range(n))/math.sqrt(n)
        return w-psi*np.vdot(psi,w)
    ap,am,bp,bm=A(1),A(-1),B(1),B(-1)
    C=np.vdot(am,bm)-np.vdot(bp,ap)
    m=float(sum(e*(psi*psi@z[i]) for i,j,e in pairs)/M)
    expected=1j*m/(5*math.sqrt(2))
    assert abs(C-expected)<2e-7,(C,expected)
    f=lambda v:float(np.vdot(v,H@v-E*v).real)
    fA=.5*(f(ap)+f(am)); fB=.5*(f(bp)+f(bm))
    lam=float(2*np.sum(1-np.cos(k)))
    fB_bound=3*lam/8+h/4
    fA_bound=36+2*h if len(shape)<=3 else 12*len(shape)+2*h
    assert fB<=fB_bound+1e-8 and fA<=fA_bound+1e-8
    Aop=LinearOperator((d,d),matvec=lambda x:H@x-E*x+psi*np.vdot(psi,x),dtype=complex)
    ainv=[]
    for w in [ap,am]:
        g,info=cg(Aop,w,rtol=1e-8,atol=1e-12,maxiter=2000)
        assert info==0,(shape,h,axis,info)
        ainv.append(float(np.vdot(w,g).real))
    chi=sum(ainv); lower=abs(C)**2/(2*fB)
    assert chi+1e-7>=lower
    return dict(shape=shape,h=h,axis=axis,lambda_k=lam,m_A=m,orthogonal_readiness=float(np.mean(readiness)),commutator_abs=abs(C),
         commutator_residual=abs(C-expected),fsum_A=fA,fsum_B=fB,fsum_B_upper=fB_bound,
         chi_A=chi,chi_lower=lower,min_supported_gap_upper=2*math.sqrt(fA*fB)/abs(C))

def nonlinear():
    rows=[]
    for phi in np.linspace(0,math.pi-.1,17):
        u=math.cos(phi/2)
        for theta in [-.2,-.1,.1,.2]:
            P=u*theta
            direct=(.2+.8*(1+u*math.sin(theta))**2/4)/.4
            form=1+u*math.sin(theta)+.5*u*u*math.sin(theta)**2
            assert abs(direct-form)<1e-13
        rows.append(dict(angle=float(phi),cubic=-1/(6*u*u),beta=1.,cubic_GR_difference=-1/(6*u*u)-.25))
    return dict(controls=len(rows)*4,orthogonal_cubic=-1/3,controls_by_angle=rows)

if __name__=='__main__':
    ans=dict(slice=slice_obstruction(),dicke_constructions=construct_dicke(),selector=selector_tests(),classical=nonlinear())
    ans["antiferromagnetic"]=[af_case(shape,a) for shape,a in [((4,),1.),((6,),1.),((8,),1.),((2,4),.35),((2,4),1.),((2,4),4.),((2,2,2),1.),((2,2,2),3.),((2,2,4),1.)]]
    ans['momentum_ward']=[momentum_case(shape,h,axis) for shape,h,axis in
        [((2,4),.1,1),((2,4),.6,1),((2,2,2),.1,0),((2,2,2),.6,2),((2,2,4),.1,2),((2,2,4),.6,2)]]
    p=Path(__file__).with_suffix('.json');p.write_text(json.dumps(ans,indent=2)+"\n")
    print(json.dumps(dict(slice_cases=ans['slice']['total'],selector=ans['selector']['unit_example'],af=ans['antiferromagnetic']),indent=2))
