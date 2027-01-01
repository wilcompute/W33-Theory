"""Exact Gauss gauge-clock comparator and finite-dimensional obstructions."""
import itertools as it, json,pathlib
import numpy as np
from scipy.linalg import block_diag,expm,eig
w=np.exp(2j*np.pi/3);I=np.eye(2)
V=np.array([[1/np.sqrt(2),0]]+[[1/np.sqrt(6),w**j/np.sqrt(3)] for j in range(3)])
C=2*V@V.conj().T-np.eye(4)
sym=np.array([[1,0,0],[0,1/np.sqrt(2),0],[0,1/np.sqrt(2),0],[0,0,1]])
sg=np.array([0,1,-1,0])/np.sqrt(2)
V3=np.kron(V,I)@sym
C3=2*V3@V3.conj().T-np.eye(8)
def rankmod(a,p):
    a=np.array(a,dtype=np.int64)%p;r=0
    for j in range(a.shape[1]):
        ids=np.flatnonzero(a[r:,j])
        if len(ids)==0:continue
        i=r+ids[0];a[[i,r]]=a[[r,i]]
        a[r]=a[r]*pow(int(a[r,j]),-1,p)%p
        col=a[:,j].copy();col[r]=0;a=(a-col[:,None]*a[r])%p
        r+=1
        if r==a.shape[0]:break
    return r
def mod_cert(p):
    sq=lambda n:next(i for i in range(1,p) if i*i%p==n%p)
    r2,r3=sq(2),sq(3)
    z=next(i for i in range(2,p) if i**3%p==1)
    VV=np.array([[pow(r2,-1,p),0]]+[[pow(r2*r3,-1,p),(pow(z,j,p)*pow(r3,-1,p))%p] for j in range(3)])
    VB=np.array([[pow(r2,-1,p),0]]+[[pow(r2*r3,-1,p),(pow(z,-j,p)*pow(r3,-1,p))%p] for j in range(3)])
    swap=np.zeros((4,4),int)
    for a,b in it.product(range(2),repeat=2):swap[2*b+a,2*a+b]=1
    A=np.kron(VV,np.eye(2,dtype=int));B=np.kron(VB.T,np.eye(2,dtype=int))
    c=(A@(np.eye(4,dtype=int)+swap)@B-np.eye(8,dtype=int))%p
    cols=[]
    for i,a,b in it.product(range(4),range(2),range(2)):
        X=np.zeros((8,8),int);X[2*i+a,2*i+b]=1
        cols.append((X@c-c@X).reshape(-1))
    r=rankmod(np.array(cols).T,p);assert r==15
    # exact non-Abelian obstruction: one algebraic set of four rational SU(2) quaternions
    ii=(2*z+1)*pow(r3,-1,p)%p
    assert ii*ii%p==p-1
    sigx=np.array([[0,1],[1,0]],dtype=np.int64)
    sigy=np.array([[0,-ii],[ii,0]],dtype=np.int64)
    sigz=np.diag([1,-1])
    vv=[(1,2,3),(2,-1,1),(-3,1,2),(1,1,-2)]
    mats=[]
    for x in vv:
        r2=sum(t*t for t in x);den=pow(1+r2,-1,p)
        mats.append(((1-r2)*np.eye(2,dtype=np.int64)+2*ii*sum(t*s for t,s in zip(x,[sigx,sigy,sigz])))*den%p)
    Sx=block_diag(*mats)
    cc=(2*VV@VB.T-np.eye(4,dtype=np.int64))%p
    u=Sx@np.kron(cc,np.eye(2,dtype=np.int64))%p
    perm=np.eye(16,dtype=np.int64).reshape(4,2,2,16).transpose(0,2,1,3).reshape(16,16)
    w=np.kron(Sx,np.eye(2,dtype=np.int64))@perm@np.kron(c,np.eye(2,dtype=np.int64))@perm.T%p
    from sympy import Matrix,Poly,Symbol,gcd
    lam=Symbol('lambda')
    polu=Poly(Matrix(u).charpoly(lam).as_expr(),lam,modulus=p)
    polw=Poly(Matrix(w).charpoly(lam).as_expr(),lam,modulus=p)
    degree=gcd(polu,polw).degree()
    assert degree==0,degree
    return r,degree
certs={str(p):mod_cert(p) for p in [97,193]}
ranks={p:v[0] for p,v in certs.items()}
exactgcd={p:v[1] for p,v in certs.items()}
rng=np.random.default_rng(13179)
sig=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def su2(v):
    norm=np.linalg.norm(v);return np.cos(norm)*I+1j*np.sin(norm)*np.einsum('j,jab->ab',v/norm,sig)
def nearest(a,b):
    return np.min(abs(a[:,None]-b[None,:]),axis=1)
static=[]
for scale in [0.01,.03,.1,.3,1.0]:
    dist=[];schmidt=[];com=[]
    for _ in range(10):
        phases=rng.uniform(-1.,1.,4)*scale;phases-=phases.mean()
        mats=[np.exp(1j*p)*su2(scale*x) for p,x in zip(phases,rng.normal(size=(4,3)))]
        T=block_diag(*mats);U=T@np.kron(C,I)
        # ordering direction, color, spectator. C3 acts on direction,spectator
        SW=np.eye(16).reshape(4,2,2,16).transpose(0,2,1,3).reshape(16,16)
        W=np.kron(T,I)@SW@np.kron(C3,I)@SW.T
        vals,X=eig(U);b=np.linalg.eigvals(W)
        dist.extend(nearest(vals,b))
        for x in X.T:
            proj=V.conj().T@x.reshape(4,2)
            schmidt.append(np.linalg.svd(proj,compute_uv=False)[-1])
        com.extend(np.linalg.norm(a@b-b@a) for a,b in it.combinations(mats,2))
    static.append(dict(scale=scale,min_distance=min(dist),median_distance=float(np.median(dist)),max_distance=max(dist),min_schmidt_singular=min(schmidt),max_commutator=max(com),shared_within_1e_9=int(sum(np.array(dist)<1e-9))))
assert static[-1]['shared_within_1e_9']==0
# two vertices, four parallel oriented quantum links. One mobile charge and static opposite at 0.
q=3
states=[(x,e) for x in range(2) for e in it.product(range(q),repeat=4) if sum(e)%q==x]
M=len(states);idx={x:i for i,x in enumerate(states)}
assert M==54
T=[];B=[]
for i in range(4):
    a=np.zeros((M,M))
    for j,(x,e) in enumerate(states):
        f=list(e);f[i]=(f[i]+1-2*x)%q
        assert sum(f)%q==1-x
        a[idx[1-x,tuple(f)],j]=1
    assert np.array_equal(a@a,np.eye(M));T.append(a)
for i,j in it.combinations(range(4),2):
    a=np.zeros((M,M))
    for l,(x,e) in enumerate(states):
        f=list(e);f[i]=(f[i]+1)%q;f[j]=(f[j]-1)%q
        assert sum(f)%q==x
        a[idx[x,tuple(f)],l]=1
    B.append(a)
# electric energy assigns cost to nonzero residues, with unequal link coefficients to test broad case
en=np.array([sum((1.+.17*i)*(e[i]!=0) for i in range(4)) for x,e in states])
Hm=sum(a+a.T for a in B)
# environment first, direction second, spectator last
S2=sum(np.kron(a,np.diag(np.eye(4)[i])) for i,a in enumerate(T))
S3=np.kron(S2,I)
assert np.array_equal(S2@S2,np.eye(4*M))
def model(g,k):
    F=expm(-1j*k*Hm)@np.diag(np.exp(-1j*g*en))
    U=np.kron(F,np.eye(4))@S2@np.kron(np.eye(M),C)
    W=np.kron(F,np.eye(8))@S3@np.kron(np.eye(M),C3)
    return U,W
env=np.eye(M)[idx[0,(0,0,0,0)]]
x0=np.kron(env,V[:,0]);z0=np.kron(env,V3[:,0])
rows=[]
for g,k in [(0,0),(.03,.07),(.14,.23),(.37,.4)]:
    U,W=model(g,k)
    res=max(np.linalg.norm(U.conj().T@U-np.eye(len(U))),np.linalg.norm(W.conj().T@W-np.eye(len(W))))
    assert res<1e-10
    d=nearest(np.linalg.eigvals(U),np.linalg.eigvals(W))
    x=x0.copy();z=z0.copy();track=[]
    for t in range(1,9):
        x=U@x;z=W@z
        p=np.sum(abs(x.reshape(M,4))**2,axis=1);r=np.sum(abs(z.reshape(M,8))**2,axis=1)
        assert abs(p.sum()-1)<1e-12 and abs(r.sum()-1)<1e-12
        track.append(dict(t=t,electric_spinor=float(p@en),electric_spinone=float(r@en),flux_position_TV=float(abs(p-r).sum()/2)))
    rows.append(dict(g=g,k=k,max_unitarity=res,nearest_max=max(d),nearest_median=float(np.median(d)),shared_within_1e_9=int(sum(d<1e-9)),states=len(U),track=track))
# repair: dynamic auxiliary unflip, common gauge spectrum exact at cost of unresolved SU2 spectator.
U,W=model(.14,.23)
repair=np.kron(U,I)
flip=np.kron(np.eye(M),np.eye(8)-2*np.outer(np.kron(V,I)@sg,(np.kron(V,I)@sg).conj()))
assert np.linalg.norm(W-repair@flip)<1e-11
a=np.linalg.eigvals(U);b=np.linalg.eigvals(repair)
dr=nearest(a,b);assert max(dr)<1e-10
# flat Wilson sector plus gauge-invariant symmetric echo repair
Fflat=np.array([[1/np.sqrt(q**3) if x==y else 0 for y in range(2)] for x,e in states])
Pflat=Fflat@Fflat.T;Pperp=np.eye(M)-Pflat;R=2*Pflat-np.eye(M)
flatres=max([np.linalg.norm((np.eye(M)-Pflat)@a@Fflat) for a in T+B])
assert flatres<1e-12
assert np.linalg.norm(Fflat.T@Hm@Fflat-12*np.eye(2))<1e-12
assert np.linalg.norm(Fflat.T@np.diag(en)@Fflat-np.mean(en)*np.eye(2))<1e-12
flat=[]
for g in [.001,.002,.004,.008,.016,.032]:
    e=lambda h:np.diag(np.exp(-1j*h*en))
    direct=e(g)
    echo=e(g/4)@R@e(g/2)@R@e(g/4)
    l0=np.linalg.norm(Pperp@direct@Fflat,2);l1=np.linalg.norm(Pperp@echo@Fflat,2)
    # gauge-invariant exact unitary; suppressed off-block amplitude no measurement
    assert np.linalg.norm(echo.conj().T@echo-np.eye(M))<1e-12
    assert l1<l0
    flat.append(dict(g=g,ordinary_amplitude=l0,echo_amplitude=l1,ordinary_over_g=l0/g,echo_over_g3=l1/g**3))
assert max(x['echo_over_g3'] for x in flat)<1
# Exact 3-kick average of additive electric potential using a charge-conserving loop
L=np.zeros((M,M))
for j,(x,e) in enumerate(states):
    ee=tuple((v+d)%q for v,d in zip(e,[1,1,-1,-1]))
    L[idx[x,ee],j]=1
assert np.array_equal(L@L@L,np.eye(M))
twirl=[]
for g in [.14,.37,1.]:
    step=np.diag(np.exp(-1j*g*en/3))
    U=np.eye(M,dtype=complex)
    for j in range(3):
        Lj=np.linalg.matrix_power(L,j)
        U=Lj@step@Lj.T@U
    res=np.linalg.norm(U-np.exp(-1j*g*np.mean(en))*np.eye(M))
    assert res<1e-12
    twirl.append(dict(g=g,scalar_residual=res,leakage_amplitude=np.linalg.norm(Pperp@U@Fflat)))
result=dict(status='PASS',centralizer_ranks=ranks,nonabelian_exact_charpoly_gcd_degree=exactgcd,flat_echo=flat,exact_three_kick_average=twirl,flat_shift_residual=flatres,static_nonabelian=static,gauge_physical_env_dimension=M,gauge_spinor_dimension=4*M,gauge_spinone_dimension=8*M,gauge_shift_checks=4*M,gauge_loop_checks=6*M,gauge_rows=rows,spectator_unflip_repair_max_distance=max(dr),gauge_shift_max_commutator=max(np.linalg.norm(a@b-b@a) for a,b in it.combinations(T,2)))
print(json.dumps(result,indent=2))
pathlib.Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
