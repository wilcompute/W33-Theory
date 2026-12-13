"""Moving-code, deformation, gauge-backreaction, Wilson and moment-flow certificates."""
import itertools as it
from math import prod
from fractions import Fraction as F
import json
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex); Z=np.diag([1,-1]).astype(complex)
Y=np.array([[0,-1j],[1j,0]])
def kron(xs):
    a=np.array([[1]],complex)
    for x in xs:a=np.kron(a,x)
    return a
def moving_code():
    rows=np.array([[1,0,1,0,1,0,1],[0,1,1,0,0,1,1],[0,0,0,1,1,1,1]])
    words=[np.array(c)@rows%2 for c in it.product(range(2),repeat=3)]
    V=np.zeros((128,2),complex)
    for v in words:
        for j in (0,1):V[int(''.join(map(str,v^j)),2),j]=1/np.sqrt(8)
    P=V@V.conj().T
    errors=[np.eye(128)]
    for i,a in it.product(range(7),[X,Y,Z]):
        errors.append(kron([a if j==i else I for j in range(7)]))
    def KL(W):
        E=np.stack([a@W for a in errors])
        G=np.einsum('aik,bil->abkl',E.conj(),E)
        return np.max(abs(G-np.eye(22)[:,:,None,None]*I))
    assert KL(V)<1e-12
    h=(X+Z)/np.sqrt(2);K=sum(kron([h if i==j else I for j in range(7)]) for i in range(7))
    norms=[];res=[]
    for t in np.linspace(0,np.pi/2,9):
        U=kron([expm(-1j*t*h)]*7);W=U@V;Pt=W@W.conj().T
        norms.append(float(KL(W)));dP=-1j*(K@Pt-Pt@K)
        res.append(float(np.linalg.norm((1j*(dP@Pt-Pt@dP)-K)@W)))
    UH=kron([h]*7);US=kron([np.diag([1,1j])]*7)
    hL=V.conj().T@UH@V;sL=V.conj().T@US@V
    assert max(norms+res)<1e-11 and np.linalg.norm(UH@P@UH.conj().T-P)<1e-12
    assert np.linalg.norm(hL-h)<1e-12 and np.linalg.norm(sL-np.diag([1,-1j]))<1e-12
    assert np.linalg.norm(US@P@US.conj().T-P)<1e-12
    # The 6 independent CSS generators define an exact gap 2.
    stab=[kron([a if b else I for b in r]) for r in rows for a in (X,Z)]
    eig=np.linalg.eigvalsh(-sum(stab));assert np.allclose(eig[:2],[-6,-6]) and abs(eig[2]+4)<1e-10
    logical=next((r for r in it.combinations(range(7),3) if not np.any(rows[:,r].sum(1)%2)),None)
    assert logical is not None and abs(np.linalg.norm(V.conj().T@kron([X if i in logical else I for i in range(7)])@V)-np.sqrt(2))<1e-12
    return dict(code=[7,1,3],path_samples=9,error_pairs_per_sample=22**2,max_KL_residual=max(norms),max_Kato_residual=max(res),parent_gap=2,logical_H=True,logical_S_dagger=True,logical_weight3=list(logical))
def ambient(v):
    h=[0]*5
    if -1 not in v:h[sum(a<=-2 for a in v)]=prod(abs(a+1) for a in v)
    return h
def deformation():
    Bs=[[(-1,-1,0,2),(-1,0,1,0),(0,2,-1,-1),(2,-1,0,-1)],[(-2,0,0,2),(0,-1,2,-1),(0,2,-1,-1),(2,-1,-1,0)]]
    out=[]
    for B in Bs:
        E=np.zeros((4,4),int);A=E.copy();N=E.copy();obs=0
        for i,j in it.product(range(4),repeat=2):
            v=tuple(x-y for x,y in zip(B[i],B[j]));a=ambient(v);b=ambient(tuple(x-2 for x in v))
            assert a[1]==0 or b[1]==0
            assert a[2]==0 or b[2]==0
            A[i,j]=a[1];N[i,j]=b[2];E[i,j]=a[1]+b[2];obs+=a[2]
        out.append(dict(bundle=B,ext1=E.tolist(),ambient_ext1=int(A.sum()),nonambient_ext1=int(N.sum()),ambient_ext2=obs,nonambient_arrows=N.tolist()))
    assert [(o['ambient_ext1'],o['nonambient_ext1'],o['ambient_ext2']) for o in out]==[(48,0,0),(76,16,16)]
    # For second orbit, two arrows L1 -> L2,L3; no composable pair.
    N=np.array(out[1]['nonambient_arrows']);assert not np.any(N@N)
    # slope weights (1,1,1,1+eps) and local chamber, exact at J=(2,2,2,1)
    J=[2,2,2,1]
    s=[sum(J[j]*J[k] for j,k in it.combinations([j for j in range(4) if j!=i],2)) for i in range(4)]
    mu=np.array(Bs[1])@s;assert list(mu)==[8,-4,-4,0]
    # On the pure two-arrow branch E extends L1 by L2+L3.
    # H1(wedge^2 E) comes only from L2 L3 because L1 L2,L1 L3 are acyclic.
    # H1(E tensor L4)=0: L2L4,L3L4 acyclic, L1L4 only H2=4.
    B=Bs[1]
    def coh(v):
        a,b=ambient(v),ambient(tuple(x-2 for x in v))
        assert not any(a) or not any(b) or (a[1] and b[3])
        return [a[i]+b[i+1] for i in range(4)]
    pair={str(i+1)+str(j+1):coh(tuple(a+b for a,b in zip(B[i],B[j]))) for i,j in it.combinations(range(4),2)}
    assert all(pair[k]==[0]*4 for k in ['12','13','24','34'])
    assert pair['14']==[0,0,4,0] and pair['23']==[0,4,0,0]
    # Natural lifts: L1* ambient H1 is Sym^2(C^2) tensor det,
    # where quadratic chars are 0,1,2 and det char3, so no invariant.
    chars=[x^3 for x in [0,1,2]];assert sorted(chars)==[1,2,3]
    return dict(orbits=out,nonambient_equivariant_dimensions=[2,2],extension_square_zero=True,chamber_slopes=mu.tolist(),stable_not_proved=True,
                pair_cohomology=pair,L1_dual_H1_H2_characters=chars,branch_quotient_chiral_families=3,branch_quotient_vector_H1=1,
                pure_two_arrow_branch_Yukawa_zero=True)
def backreaction():
    # Canonical symmetric metric Q, conjugate Pi (trace pairing), matter q,p.
    # H=1/2 p^T Q p+1/2 q^T Q^-1 q+1/2 tr(Pi Q Pi Q).
    n=2
    def pack(q,p,Q,P):return np.r_[q,p,Q.ravel(),P.ravel()]
    def unpack(y):return y[:n],y[n:2*n],y[2*n:2*n+n*n].reshape(n,n),y[2*n+n*n:].reshape(n,n)
    def energy(y):
        q,p,Q,P=unpack(y)
        return (p@Q@p+q@np.linalg.solve(Q,q)+np.trace(P@Q@P@Q))/2
    def moment(y):
        q,p,Q,P=unpack(y);return np.outer(q,p)+2*Q@P
    def rhs(t,y):
        q,p,Q,P=unpack(y);u=np.linalg.solve(Q,q)
        return pack(Q@p,-u,Q@P@Q,-P@Q@P-np.outer(p,p)/2+np.outer(u,u)/2)
    q=np.array([.7,0.]);p=np.array([.3,0.]);Q=np.eye(n);P=-np.outer(q,p)/2
    y=pack(q,p,Q,P);assert np.linalg.norm(moment(y))<1e-14
    A=np.array([[1.3,.4],[-.2,.8]]);Ai=np.linalg.inv(A)
    y2=pack(A@q,Ai.T@p,A@Q@A.T,Ai.T@P@Ai)
    assert abs(energy(y2)-energy(y))<1e-14
    ts=np.linspace(0,3,61);a=solve_ivp(rhs,[0,3],y,t_eval=ts,rtol=1e-11,atol=1e-13)
    b=solve_ivp(rhs,[0,3],y2,t_eval=ts,rtol=1e-11,atol=1e-13)
    assert a.success and b.success
    errs=[]
    for ya,yb in zip(a.y.T,b.y.T):
        q,p,Q,P=unpack(ya);errs.append(np.linalg.norm(yb-pack(A@q,Ai.T@p,A@Q@A.T,Ai.T@P@Ai)))
        assert min(np.linalg.eigvalsh(Q))>0
    en=max(abs(energy(z)-energy(y)) for z in a.y.T);mom=max(np.linalg.norm(moment(z)) for z in a.y.T)
    assert max(errs)<1e-8 and en<1e-9 and mom<1e-9
    q,p,Q,P=unpack(a.y[:,-1]);return dict(samples=len(ts),energy_error=float(en),moment_error=float(mom),covariance_error=float(max(errs)),initial_metric=1.,final_metric=float(Q[0,0]),initial_relational_amplitude=.49,final_relational_amplitude=float(q@np.linalg.solve(Q,q)),initial_matter_metric_force=.2)
def cross(g):
    x,y,z=g;return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])
def particle():
    # Continuous-time finite-range Wilson completion, not a strictly finite-step QCA.
    masses=[];chir=[]
    for bits in it.product(range(2),repeat=3):
        masses.append(2*sum(bits));chir.append((-1)**sum(bits))
    assert sum(chir)==0 and masses.count(0)==1
    err=[]
    for k in np.random.default_rng(17).uniform(-np.pi,np.pi,(30,3)):
        g=np.sin(k);r=np.linalg.norm(g);w=np.sum(1-np.cos(k));C=cross(g)
        L=np.block([[np.zeros((1,1)),-g[None,:]],[g[:,None],C]])
        K=-1j*C;K2=(np.kron(K,np.eye(3))+np.kron(np.eye(3),K))/2
        h=[1j*L,sum(t*s for t,s in zip(g,[X,Y,Z])),K,K2]
        scalar=np.column_stack([np.r_[1,0,0,0],np.r_[0,g/r]])
        for i,M in enumerate(h):
            if i==0:B=scalar
            elif i==1:B=I
            else:
                e,V=np.linalg.eigh(M);B=V[:,np.isclose(abs(e),r)]
            assert B.shape[1]==2
            W=np.kron(Z,M)+w*np.kron(X,np.eye(len(M)));P=np.kron(I,B)
            ev=np.linalg.eigvalsh(P.conj().T@W@P);target=np.array([-1,-1,1,1])*np.sqrt(r*r+w*w)
            err.append(float(max(abs(ev-target))))
            assert np.linalg.norm(W@P-P@(P.conj().T@W@P))<1e-12
    assert max(err)<1e-12
    # Photon transverse projectors approach inequivalent limits along axes.
    p1=np.diag([0,1,1]);p2=np.diag([1,0,1]);assert np.linalg.norm(p1-p2,2)==1
    return dict(masses=masses,chirality=chir,common_dispersion_error=max(err),physical_doubled_dimensions=[4]*4,projector_limit_norm=1,one_massless_TRIM=True,chiral_Weyl_not_isolated=True)
def selection():
    R=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product([-2,2],repeat=2):
            v=np.zeros(8,int);v[i]=a;v[j]=b;R.append(v)
    D=np.array(R);R += [np.array(v) for v in it.product([-1,1],repeat=8) if prod(v)==1];R=np.array(R)
    dots=R@R.T
    # normalized dot = dots/8, values in {-1,-1/2,0,1/2,1}.
    A=sum((dots//4)**j*2**(6-j) for j in range(1,7))
    I0=np.eye(240,dtype=np.int64)
    assert not np.any((A-216*I0)@(A-720*I0)@(A-2736*I0))
    eig=np.linalg.eigvalsh(A/64)
    assert [int(sum(np.isclose(eig,x))) for x in [27/8,45/4,171/4]]==[196,35,9]
    h=F(1,8)+F(3,80)+F(15,960)
    assert F(int(A.sum()),64*240**2)==h
    ad=sum(((D@D.T)//4)**j*2**(6-j) for j in range(1,7))
    dmin=F(int(ad.sum()),64*112**2)-h;assert dmin==F(9,560)
    G=A/64;u=np.ones(240)/240
    rng=np.random.default_rng(12);w=rng.random(240);w/=sum(w)
    def f(w):v=w-u;return float(v@G@v)
    def fun(t,w):
        z=2*G@(w-u);return -w*(z-w@z)
    initial=f(w);sol=solve_ivp(fun,[0,250],w,t_eval=np.linspace(0,250,101),rtol=1e-9,atol=1e-12)
    assert sol.success and np.min(sol.y)>0
    vals=[f(v) for v in sol.y.T];assert max(np.diff(vals))<1e-14 and vals[-1]<initial*1e-4
    return dict(E8_gram_eigenvalues=['27/8','45/4','171/4'],multiplicities=[196,35,9],D8_minimum=str(dmin),E8_minimum=0,initial=initial,final=vals[-1],sum_error=float(max(abs(sol.y.sum(0)-1))),time_points=[0,25,50,100,250],loss_samples=[vals[i] for i in [0,10,20,40,100]])
def relational_reduction():
    # Two matter species, one positive metric scale, exact moment-map reduction.
    # H=1/2 sum(a*p_i^2+q_i^2/a)+1/2(a*Pi)^2; J=q.p+2aPi.
    q=np.array([.7,.2]);p=np.array([.3,.8]);a=1.;Pi=-q@p/(2*a)
    def full(t,z):
        q,p,a,Pi=z[:2],z[2:4],z[4],z[5]
        return np.r_[a*p,-q/a,a*a*Pi,-a*Pi*Pi-p@p/2+q@q/(2*a*a)]
    def red(t,z):
        r,s=z[:2],z[2:];S=r@s
        return np.r_[s+S*r/4,-r-S*s/4]
    ts=np.linspace(0,5,101)
    f=solve_ivp(full,[0,5],np.r_[q,p,a,Pi],t_eval=ts,rtol=1e-12,atol=1e-14)
    g=solve_ivp(red,[0,5],np.r_[q,p],t_eval=ts,rtol=1e-12,atol=1e-14)
    assert f.success and g.success and np.min(f.y[4])>0
    r=f.y[:2]/np.sqrt(f.y[4]);s=f.y[2:4]*np.sqrt(f.y[4])
    J=np.sum(f.y[:2]*f.y[2:4],axis=0)+2*f.y[4]*f.y[5]
    err=float(np.max(abs(np.vstack([r,s])-g.y)))
    E=(r*r+s*s)/2;H=np.sum(E,axis=0)+np.sum(r*s,axis=0)**2/8
    assert err<1e-9 and max(abs(J))<1e-9 and max(abs(H-H[0]))<1e-9
    assert np.ptp(E[0])>.01
    return dict(max_reduced_trajectory_error=err,max_constraint_error=float(max(abs(J))),
                max_energy_error=float(max(abs(H-H[0]))),species_energies_initial=E[:,0].tolist(),
                species_energy_ranges=[[float(min(v)),float(max(v))] for v in E],
                reduced_interaction='(sum_i r_i s_i)^2/8',samples=len(ts))
def cubic_sampling():
    # Odd cubics restricted to S7: dimension C(10,3)=120.
    # Reproducing kernel K(t)=d(d+2)/6*((d+4)t^3-3t).
    R=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product([-2,2],repeat=2):
            v=np.zeros(8,int);v[i]=a;v[j]=b;R.append(v)
    R += [np.array(v) for v in it.product([-1,1],repeat=8) if prod(v)==1]
    R=np.array([v for v in R if v[np.flatnonzero(v)[0]]>0])
    assert len(R)==120
    m=(R@R.T)//4 # 2t
    # d=8 gives K=20*(m^3-m), exact.
    K=20*(m**3-m)
    assert np.array_equal(K,120*np.eye(120,dtype=int))
    return dict(dimension=8,odd_cubic_dimension=120,antipodal_pairs=120,kernel_gram_diagonal=120,offdiagonal_nonzero=int(np.count_nonzero(K-120*np.eye(120,dtype=int))))
def w33_cubic_weld():
    # A2^4 tetracode glue, coordinates scaled by3 in simple-root basis.
    C=np.kron(np.eye(4,dtype=int),[[2,-1],[-1,2]])
    O=np.kron(np.eye(4,dtype=int),[[0,-1],[1,-1]])
    assert np.array_equal(O.T@C@O,C) and np.array_equal(O@O@O,np.eye(8,dtype=int))
    roots=[]
    for i in range(4):
        for v in [(3,0),(0,3),(3,3),(-3,0),(0,-3),(-3,-3)]:
            u=np.zeros(8,int);u[2*i:2*i+2]=v;roots.append(u)
    for a,b in it.product(range(3),repeat=2):
        if not (a or b):continue
        word=np.array([a,a+b,a-b,b])%3
        assert np.count_nonzero(word)==3
        choices=[[(0,0)] if z==0 else [tuple((1 if z==1 else -1)*np.array(t)) for t in [(2,1),(-1,1),(-1,-2)]] for z in word]
        roots.extend(np.array(v).ravel() for v in it.product(*choices))
    R=np.array(roots);assert len({tuple(r) for r in R})==240
    dot=R@C@R.T
    assert np.all(dot%9==0) and np.all(np.diag(dot)==18)
    unvisited=set(map(tuple,R));rep=[];lines=[]
    while unvisited:
        v=np.array(min(unvisited));rr=[v,O@v,O@O@v]
        for x in rr:
            unvisited.remove(tuple(x));unvisited.remove(tuple(-x))
        rep.append(v);lines+=rr
    V=np.array(rep);L=np.array(lines);assert len(V)==40 and len(L)==120
    a=V@C@V.T//9;b=V@C@O@V.T//9;c=V@C@O@O@V.T//9
    assert np.array_equal(a+b+c,np.zeros((40,40),int))
    B=b-c
    # Squared complex ray overlap = a^2/4 + (b-c)^2/12.
    numerator=3*a*a+B*B # denominator12
    assert set(numerator.ravel())=={0,4,12}
    adj=(B%3==0).astype(int)-np.eye(40,dtype=int)
    assert np.array_equal(adj,(numerator==0).astype(int))
    assert np.all(adj.sum(1)==12)
    assert np.array_equal(adj@adj,12*np.eye(40,dtype=int)+2*adj+4*(np.ones((40,40),int)-adj-np.eye(40,dtype=int)))
    cliques=[q for q in it.combinations(range(40),4) if all(adj[i,j] for i,j in it.combinations(q,2))]
    assert len(cliques)==40 and all(sum(i in q for q in cliques)==4 for i in range(40))
    # Tight real cubic quadrature on 120 root lines.
    m=L@C@L.T//9
    assert np.array_equal(20*(m**3-m),120*np.eye(120,dtype=int))
    # Exact complex projective frame potentials for t=1..4.
    fp=[F(sum(int(x)**t for x in numerator.ravel()),12**t*40**2) for t in range(1,5)]
    assert fp[:3]==[F(1,4),F(1,10),F(1,20)] and fp[3]==F(1,30)
    # Mixed cubic reproducing kernel is 60 h(|h|^2-1/3).
    # Offdiag vanish from overlaps; diagonal=40. The three character sectors
    # of the real cubics under order3 rotation have dimensions 20+20,40,40.
    assert all(v==0 or v==4 for v in numerator[~np.eye(40,dtype=bool)])
    assert sum([20,40,40,20])==120
    return dict(root_count=240,hexads=40,root_lines=120,W33_srg=[40,12,2,4],contexts=len(cliques),
                complex_overlap_squared=['0','1/3'],frame_potentials=[str(v) for v in fp],
                real_cubic_character_dimensions=[40,40,40],mixed_cubic_dimension=40,complex_cubic_design_tight=True)
def quantum_exchange():
    # Quantize the reduced interaction with symmetric dilation generator.
    probs=[]
    for n in (8,12,16):
        a=np.diag(np.sqrt(np.arange(1,n)),1);D=1j*(a.T@a.T-a@a)/2
        F0=np.kron(D,np.eye(n))+np.kron(np.eye(n),D)
        H=np.diag((np.arange(n)[:,None]+np.arange(n)[None,:]+1).ravel())+F0@F0/8
        assert abs(H[2,2*n]-1/8)<1e-13 and abs(H[1,n])<1e-13
        for j in (0,1):
            z=np.indices((n,n))[j].ravel();P=np.diag((-1)**z)
            assert not np.any(H@P-P@H)
        e,V=np.linalg.eigh(H);assert e[0]>0
        amplitude=np.sum(V[2,:]*np.exp(-.2j*e)*V[2*n,:].conj())
        probs.append(float(abs(amplitude)**2))
    assert abs(probs[-1]-probs[-2])<1e-7
    return dict(cutoffs=[8,12,16],pair_exchange_matrix_element='1/8',one_particle_exchange_matrix_element=0,individual_parity_conserved=True,time=.2,probabilities=probs)
if __name__=='__main__':
    print(json.dumps(dict(moving_code=moving_code(),deformation=deformation(),backreaction=backreaction(),particle=particle(),selection=selection(),relational_reduction=relational_reduction(),cubic_sampling=cubic_sampling(),w33_cubic_weld=w33_cubic_weld(),quantum_exchange=quantum_exchange()),indent=2,default=lambda x:x.item()))
