"""Independent seven-front follow-up; requires NumPy/SciPy/SymPy and previous null-interface audit."""
import itertools as it, collections as co, math, json
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from scipy.sparse import csr_matrix, coo_matrix, kron, eye, block_diag, diags
from scipy.sparse.linalg import eigsh
from scipy.linalg import eigh_tridiagonal
from toe_20261203_collective_curvature_global import interface as previous_interface

def metric(v,fs):
    v=np.array(v,float); area=[]; deficit=np.full(len(v),2*math.pi); deg=co.Counter()
    for f in fs:
        p=v[list(f)];area.append(np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]))/2)
        for i,k in enumerate(f):
            a=p[(i+1)%3]-p[i];b=p[(i+2)%3]-p[i]
            deficit[k]-=math.atan2(np.linalg.norm(np.cross(a,b)),a@b)
            deg[k]+=1
    e=co.defaultdict(list)
    for i,f in enumerate(fs):
        for pair in it.combinations(sorted(f),2):e[pair].append(i)
    assert all(len(x)==2 for x in e.values())
    A=sum(area); D=sum(deficit**2); dual=np.zeros(len(v))
    for a,f in zip(area,fs):
        for k in f:dual[k]+=a/3
    # Uniform positive weights depend only on old proper endpoint state; J=1.
    weights=[(sum(area[i] for i in ls)/3+sum(deficit[k]**2/deg[k] for k in pair)) for pair,ls in e.items()]
    assert abs(sum(weights)-A-D)<1e-10 and min(weights)>0
    return dict(V=len(v),F=len(fs),area=A,deficits=deficit.tolist(),deficit2=D,integrated_curvature2_proxy=float(sum(deficit**2/dual)),weighted_second_order=-sum(weights),uniform_second_order=-len(e))
def subdivide(v,fs):
    v=list(map(np.array,v)); ep={};fp=[];new=[]
    for f in fs:
        for e in it.combinations(sorted(f),2):
            if e not in ep:ep[e]=len(v);v.append((v[e[0]]+v[e[1]])/2)
        c=len(v);v.append(sum(v[k] for k in f)/3);fp.append(c)
        for e in it.combinations(sorted(f),2):
            for k in e:new.append(tuple(sorted((k,ep[e],c))))
    return v,new
def geometry():
    rng=np.random.default_rng(20261203);out=[]
    for i in range(12):
        v=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)*(1+rng.random((6,1)))
        fs=list(it.product((0,1),(2,3),(4,5))); a=metric(v,fs); row=[a]
        for depth in range(2):
            old=len(v);v,fs=subdivide(v,fs);b=metric(v,fs)
            assert np.max(abs(np.array(b['deficits'][:old])-a['deficits']))<1e-12
            assert max(abs(x) for x in b['deficits'][old:])<1e-12
            assert abs(b['weighted_second_order']-a['weighted_second_order'])<1e-10
            assert abs(b['integrated_curvature2_proxy']/a['integrated_curvature2_proxy']-3)<1e-9
            row.append(b);a=b
        out.append([{k:v for k,v in x.items() if k!='deficits'} for x in row])
    return dict(cases=out,scope='metric-preserving barycentric geometry, prescribed weighted edge-flip second order only; no diffeomorphism constraint or fourth-order matching')

def block_data():
    states={m:[x for x in it.product((-1,0,1),repeat=2) if sum(x)==m] for m in range(-2,3)}
    H={};pen={};vec={};up={};cor={}
    for m,ss in states.items():
        d=len(ss); Z=np.diag([sum(x*x for x in s)/2 for s in ss]); C=np.diag([4+2*s[0]*s[1] for s in ss]).astype(float)
        for i,s in enumerate(ss):
            for a in (0,1):
                t=list(s);t[a]+=1;t[1-a]-=1
                if tuple(t) in ss:C[ss.index(tuple(t)),i]+=2
        K=6*np.eye(d)-C
        p=np.array([math.sqrt(math.prod(math.comb(2,1+x) for x in s)/math.comb(4,2+m)) for s in ss])
        assert np.linalg.norm(K@p)<1e-12 and np.allclose(p@Z@p,(2+m*m)/6)
        H[m]=csr_matrix(Z);pen[m]=csr_matrix(K);vec[m]=p
        cor[m]=float(p@Z@np.linalg.pinv(K,hermitian=True,rcond=1e-12)@Z@p)
        if m<2:
            U=np.zeros((len(states[m+1]),d))
            for i,s in enumerate(ss):
                for a in (0,1):
                    t=list(s);t[a]+=1
                    if tuple(t) in states[m+1]:U[states[m+1].index(tuple(t)),i]+=math.sqrt(2/6)
            up[m]=csr_matrix(U)
    return states,H,pen,vec,up,cor
def prodmat(ms):
    A=csr_matrix([[1.]])
    for m in ms:A=kron(A,m,format='csr')
    return A
def network():
    st,Z,K,V,U,cor=block_data()
    flux=lambda m,n:[m]*3+[n]*3+[m-n]
    sectors=[(m,n) for m,n in it.product(range(-2,3),repeat=2) if abs(m-n)<=2]
    offsets={};blocks=[];pens=[];pcols=[];cs=[];size=0
    for s in sectors:
        f=flux(*s);ds=[len(st[m]) for m in f];d=math.prod(ds);offsets[s]=size;size+=d
        a=csr_matrix((d,d));b=a.copy();p=np.array([1.])
        for i,m in enumerate(f):
            matrices=[eye(j,format='csr') for j in ds]; matrices[i]=Z[m];a+=prodmat(matrices)
            matrices[i]=K[m];b+=prodmat(matrices);p=np.kron(p,V[m])
        blocks.append(a);pens.append(b);pcols.append(csr_matrix(p[:,None]));cs.append(sum(cor[m] for m in f))
    diag=block_diag(blocks,format='csr');P=block_diag(pcols,format='csr');pen=block_diag(pens,format='csr')
    rows=[];cols=[];values=[]
    for s in sectors:
        f=flux(*s)
        for t in [(s[0]+1,s[1]),(s[0],s[1]+1)]:
            if t not in offsets:continue
            g=flux(*t);ms=[]
            for a,b in zip(f,g):
                ms.append(eye(len(st[a]),format='csr') if b==a else U[a] if b==a+1 else U[b].T)
            a=prodmat(ms).tocoo();rows.extend(a.row+offsets[t]);cols.extend(a.col+offsets[s]);values.extend(a.data)
    A=coo_matrix((values,(rows,cols)),shape=(size,size)).tocsr();A=A+A.T
    assert np.max(abs((pen@P).data),initial=0)<1e-12
    assert np.max(abs((P.T@P-eye(len(sectors))).data),initial=0)<1e-12
    out=[]
    for J in (.5,2,8):
        H=diag-J*A; Hp=(P.T@H@P).toarray()
        projected=np.linalg.eigvalsh(Hp)[:4]; leakage=H@P-P@csr_matrix(Hp)
        assert np.max(abs((A@P-P@(P.T@A@P)).data),initial=0)<1e-12
        for lam in (1,4,16,64,256):
            e,w=eigsh(H+lam*pen,k=4,which='SA',tol=1e-10,v0=np.cos(np.arange(size)*.71)+.11)
            ix=np.argsort(e);e=e[ix];w=w[:,ix]
            corr=np.linalg.eigvalsh(Hp-np.diag(cs)/lam)[:4]
            out.append(dict(J=J,lambda_penalty=lam,ground=float(e[0]),gap=float(e[1]-e[0]),projection_error=float(max(abs(e-projected))),corrected_error=float(max(abs(e-corr))),ground_leakage=float(1-np.linalg.norm(P.T@w[:,0])**2),projected_gap=float(projected[1]-projected[0])))
        assert out[-1]['corrected_error']<out[-1]['projection_error']
    return dict(full_dimension=size,projected_dimension=len(sectors),one_block_second_order=cor,scan=out,scope='two adjacent plaquettes, gauge-invariant flux sectors; no bulk Maxwell limit')

def exceptional():
    r=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            x=[0]*8;x[i]=a;x[j]=b;r.append(tuple(x))
    r += [s for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0]
    r=np.array(r); e=r[(r[:,0]==r[:,1])&(r[:,1]==r[:,2])]
    lines=np.array([x for x in e if next(y for y in x if y)>0]);n=0;bad=0;frames=co.Counter();rootset=set(map(tuple,r))
    for t in it.combinations(lines,4):
        a=np.array(t)
        if not np.array_equal(a@a.T,8*np.eye(4)):continue
        n+=1;v=r@a.sum(axis=0)
        assert np.all(v%4==0)
        if np.all(v%8==0):bad+=1
        for signs in it.product((-1,1),repeat=4):
            z=np.array(signs)@a
            assert np.all(z%2==0) and tuple(z//2) in rootset
        subsystem=tuple(sorted(map(tuple,e[np.all(e@a.T@a==8*e,axis=1)])))
        assert len(subsystem)==24
        frames[subsystem]+=1
    assert (len(e),len(lines),n,bad)==(72,36,135,135)
    assert len(frames)==45 and set(frames.values())=={3}
    weights=r[((r[:,0]-r[:,1])==0)&((r[:,1]-r[:,2])==2)]
    q=weights[:,:3].sum(axis=1);counts=co.Counter(q.tolist());assert counts=={1:16,-2:10,4:1}
    y=weights[:,3:]@np.array([-2,-2,-2,3,3])//2
    assert np.all((weights[:,3:]@np.array([-2,-2,-2,3,3]))%2==0)
    spin=co.Counter(y[q==1].tolist());vec=co.Counter(y[q==-2].tolist())
    assert spin=={1:6,-4:3,2:3,-3:2,6:1,0:1}
    assert vec=={-2:3,2:3,3:2,-3:2}
    # Check SU3/2 weights by actual Dynkin label differences.
    records=co.Counter()
    for w,qi,yi in zip(weights,q,y):
        a,b=(w[3]-w[4])//2,(w[4]-w[5])//2;s=(w[6]-w[7])//2
        records[(int(qi),int(yi),int(a),int(b),int(s))]+=1
    return dict(D4_subsystems=len(frames),frames_per_D4=3,orthogonal_quartets=n,all_four_center_kernel=bad,branch_counts={str(k):v for k,v in counts.items()},spinor_y={str(k):v for k,v in spin.items()},vector_y={str(k):v for k,v in vec.items()},SM_weights={str(k):v for k,v in records.items()},scope='fixed regular A2 centralizer; chiral 27 is a complex representation, not net chirality of E8 adjoint')

def cartan(n,es):
    A=2*sp.eye(n)
    for i,j in es:A[i,j]=A[j,i]=-1
    return A
def edge():
    old=previous_interface();V=sp.Matrix(old['primitive_null_vectors']);l=sp.Matrix(old['local_cosine_vectors'])
    K=sp.diag(cartan(6,[(0,1),(1,2),(2,3),(3,4),(2,5)]),cartan(2,[(0,1)]));D=sp.Matrix([[0,3],[3,0]])
    B=sp.eye(8);B[:,7]=K.inv()*(sp.eye(8)[:,0]+sp.eye(8)[:,6]);E=B.T*K*B
    F=sp.diag(K,-D,-E);W=sp.Matrix([[sp.Rational(x) for x in row] for row in old['canonical_complement']]);P=V.row_join(W)
    assert l.T*P==sp.zeros(9).row_join(sp.eye(9))
    sn=smith_normal_form(l,domain=ZZ);inv=[abs(int(sn[i,i])) for i in range(9)]
    assert math.prod(inv)==9
    # Compact classical minima on original phi torus have finite component group of order nine.
    # Gaussian action K_hyp, positive Vdiag=(a,b): Delta(theta)=.5 sqrt(a/b).
    scans=[]
    for a,b in [(1,16),(1,4),(1,1),(4,1),(16,1),(64,1)]:
        vel=np.diag([a]*9+[b]*9);G=np.array(P.inv(),float).T@vel@np.array(P.inv(),float)
        assert np.linalg.eigvalsh(G)[0]>0
        delta=.5*math.sqrt(a/b)
        scans.append(dict(a=a,b=b,dimension=delta,relevant=delta<2,small_fluctuation_gap=math.sqrt(a)))
    # Uniform compact mode in a single chosen canonical pair, not full compactification lattice.
    rot=[]
    for L in (1,2,4,8,16):
        # Chosen compact zero-mode normalization I=L, potential L*(1-cos theta).
        m=np.arange(-80,81,dtype=float);ev=eigh_tridiagonal(m*m/(2*L)+L,-np.ones(160)*L/2,select='i',select_range=(0,2),eigvals_only=True)
        rot.append(dict(L=L,gap=float(ev[1]-ev[0]),second_gap=float(ev[2]-ev[0])))
    return dict(local_cosine_SNF=inv,compact_minimum_components=math.prod(inv),scaling=scans,compact_rotor=rot,scope='Gaussian dimensions and single-pair compact rotor comparator; no full edge tunneling or physical ninefold degeneracy claim')

def lines():
    P=set(it.product(range(6),repeat=2));pair=lambda x,y:(x[0]*y[1]-x[1]*y[0])%6
    groups=[]
    for d in (1,2,3,6):
        for p in range(d):
            L={((d*a+p*b)%6,(6//d*b)%6) for a,b in it.product(range(6//d),range(d))}
            assert len(L)==6 and {x for x in P if all(pair(x,y)==0 for y in L)}==L
            groups.append(dict(d=d,p=p,lines=sorted(L)))
    assert len({frozenset(x['lines']) for x in groups})==12
    # Explicit Weyl matrices XZ=omega^-1 ZX, commutator phase omega^(e*m'-m*e').
    omega=np.exp(2j*np.pi/6);X=np.roll(np.eye(6),1,axis=0);Z=np.diag(omega**np.arange(6))
    M={(e,m):np.linalg.matrix_power(Z,e)@np.linalg.matrix_power(X,m) for e,m in P}
    for x,y in it.product(P,repeat=2):assert np.max(abs(M[x]@M[y]-omega**pair(x,y)*M[y]@M[x]))<1e-12
    # commuting Weyl operators span a six-dimensional algebra and six joint eigenspaces.
    bases=[]
    for g in groups:
        mats=[M[x] for x in g['lines']];assert np.linalg.matrix_rank(np.stack([a.ravel() for a in mats]))==6
        H=sum((i+1)*((a+a.conj().T)/2+math.sqrt(2)*(a-a.conj().T)/(2j)) for i,a in enumerate(mats))
        ev,basis=np.linalg.eigh(H)
        # The chosen coefficients may accidentally degenerate; add a deterministic generic perturbation in the same algebra.
        if np.min(np.diff(ev))<1e-8:
            rng=np.random.default_rng(33)
            H=sum(c*((a+a.conj().T)/2)+d*((a-a.conj().T)/(2j)) for a,c,d in zip(mats,rng.normal(size=6),rng.normal(size=6)))
            ev,basis=np.linalg.eigh(H)
        assert np.min(np.diff(ev))>1e-8
        for a in mats:assert np.max(abs(basis.conj().T@a@basis-np.diag(np.diag(basis.conj().T@a@basis))))<1e-8
        bases.append(basis);g['generic_joint_spectrum']=ev.tolist();g['joint_rank']=6
    paircounts=co.Counter()
    for i,j in it.combinations(range(12),2):
        k=len(set(groups[i]['lines'])&set(groups[j]['lines']))
        p=abs(bases[i].conj().T@bases[j])**2
        assert np.max(np.minimum(abs(p),abs(p-k/6)))<1e-8
        assert np.all(np.count_nonzero(p>1e-8,axis=1)==6//k)
        paircounts[k]+=1
    assert paircounts=={1:36,2:18,3:12}
    # CRT decomposition: project each line subgroup to Z2^2 and Z3^2.
    crt={(frozenset((e%2,m%2) for e,m in g['lines']),frozenset((e%3,m%3) for e,m in g['lines'])) for g in groups}
    assert len(crt)==12 and len({x for x,y in crt})==3 and len({y for x,y in crt})==4

    # Z2 electric/magnetic Aharonov-Bohm pair; three spatial cycles on T3.
    X2=np.array([[0,1],[1,0]]);Z2=np.diag([1,-1]);W=[];T=[]
    for i in range(3):
        W.append(prodmat([csr_matrix(Z2 if j==i else np.eye(2)) for j in range(3)]).toarray())
        T.append(prodmat([csr_matrix(X2 if j==i else np.eye(2)) for j in range(3)]).toarray())
    assert all(np.array_equal(W[i]@T[j],(-1 if i==j else 1)*T[j]@W[i]) for i,j in it.product(range(3),repeat=2))
    return dict(maximal_isotropic_subgroups=groups,basis_intersection_counts=dict(paircounts),basis_overlap_checks=66,CRT_factor_counts=[3,4],pairing_checks=1296,binary_T3_dimension=8,scope='finite Z6 center pairing toy; not all physical SM dyon lattices or theta parameters; binary BF comparator assumes deconfined parity')
def topology():
    # Lift torus into SU2_L x SU2_R x R_B; beta real, angles mod 2pi.
    # theta_R=3beta+pi*k, theta_L=theta_R modulo 2pi, k mod2.
    # For beta arbitrary, two contractible lines in the lifted stabilizer.
    # Neutral lepton phase exp(i(theta_R-3beta))=(-1)^k.
    for b in (0,.1,1,7):
        for k in (0,1):
            th=3*b+math.pi*k
            assert abs(np.exp(1j*(-2*th+6*b))-1)<1e-12
            assert abs(np.exp(1j*(th-3*b))-(-1)**k)<1e-12
    return dict(lifted_stabilizer_components=2,pi1_vacuum='Z2',pi2_vacuum=0,scope='generic aligned nonzero triplet plus bidoublet VEVs in specified connected LR group; central quotients in H leave G/H unchanged; no string tension or DM stability result')
def run():return dict(geometry=geometry(),network=network(),exceptional=exceptional(),edge=edge(),lines=lines(),topology=topology())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
