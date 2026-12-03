"""Geometry census, collective qutrit links, exceptional embeddings, null interface and global charge checks."""
import itertools as it, collections as co, random, math, json
from fractions import Fraction as Q
import numpy as np
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from scipy.linalg import eigh_tridiagonal

def edges(f):return tuple(it.combinations(f,2))
def inc(fs):
    D=co.defaultdict(set)
    for f in fs:
        for e in edges(f):D[e].add(f)
    return D
def move(e,D):
    a,b=e; f,g=D[e];p=next(x for x in f if x not in e);q=next(x for x in g if x not in e);n=tuple(sorted((p,q)))
    if p==q or n in D:return None
    return frozenset((f,g)),frozenset(tuple(sorted(t)) for t in [(a,p,q),(b,p,q)]),n
def census(fs,c):
    D=inc(fs); n=len(D); m=co.Counter(); costs={}; blocked=0; near_blocked=0; far_blocked=0
    for e in D:
        r,a,new=move(e,D); assert c[new[0]]==c[new[1]]
        D1={x:set(y) for x,y in D.items()}
        for f in r:
            for x in edges(f):
                D1[x].remove(f)
                if not D1[x]:del D1[x]
        for f in a:
            for x in edges(f):D1.setdefault(x,set()).add(f)
        near={x for f in r for x in edges(f)}-{e}
        for e2 in D1:
            if e2==new:continue
            v=move(e2,D1)
            if v is None:
                blocked+=1
                if e2 in near:near_blocked+=1
                else:
                    far_blocked+=1;assert move(e2,D)[2]==new
                continue
            r2,a2,new2=v
            key=((r|(r2-a))-a2,(a-r2)|(a2-r)); d=1+int(c[new2[0]]==c[new2[1]])
            m[key]+=1; assert costs.setdefault(key,d)==d
    h=co.Counter((costs[k],v) for k,v in m.items())
    value=n*n-sum(Q(v*v,costs[k]) for k,v in m.items())
    collision=sum(Q(v*v,costs[k])-v for k,v in m.items())
    assert value==n+blocked-collision
    deg=co.Counter(v for e in D for v in e)
    adj=sum((6-deg[a])*(6-deg[b]) for a,b in D)
    opp=co.Counter(move(e,D)[2] for e in D)
    repeated=sum(k*(k-1) for k in opp.values())
    assert far_blocked==repeated and blocked==near_blocked+far_blocked
    return dict(near_blocked=near_blocked,far_blocked=far_blocked,F=len(fs),E=n,coefficient=str(value),valences=dict(sorted(co.Counter(deg.values()).items())),adjacent_deficit_product=adj,repeated_opposite_ordered=repeated,blocked=blocked,collision_correction=str(collision),hist={str(k):v for k,v in sorted(h.items())})
def insert(fs,c,f):
    a,b,d=sorted(f,key=c.get);z=len(c);c=dict(c);c.update({z:0,z+1:1,z+2:2})
    return (fs-{f})|{tuple(sorted(x)) for x in it.product((a,z),(b,z+1),(d,z+2)) if x!=(a,b,d)},c
def geometry():
    rng=random.Random(33)
    base={tuple(sorted(x)) for x in it.product((0,3),(1,4),(2,5))};c={i:i%3 for i in range(6)}
    rows=[]; seen=set(); witnesses={}; counter=None
    for trial in range(200):
        fs=base; cc=c
        for _ in range(1+trial%7):fs,cc=insert(fs,cc,rng.choice(sorted(fs)))
        x=census(fs,cc);x['trial']=trial;rows.append(x);seen.add(frozenset(fs))
        key=(x['F'],tuple(x['valences'].items()))
        if key in witnesses and witnesses[key][0]['coefficient']!=x['coefficient'] and counter is None:
            old,oldfs=witnesses[key];counter=[dict(old,faces=oldfs),dict(x,faces=sorted(fs))]
        witnesses.setdefault(key,(x,sorted(fs)))
    assert counter is not None and all(x['collision_correction']=='0' for x in rows)
    X=sp.Matrix([[x['F'],1]+[x['valences'].get(k,0) for k in range(4,24,2)] for x in rows]);Y=sp.Matrix([int(x['coefficient']) for x in rows])
    X2=X.row_join(sp.Matrix([[x['adjacent_deficit_product'],x['repeated_opposite_ordered']] for x in rows]))
    assert X.row_join(Y).rank()>X.rank()
    tor=[]
    for L in (3,6):
        v=lambda i,j:(i%L)*L+j%L
        f={tuple(sorted(t)) for i,j in it.product(range(L),repeat=2) for t in [(v(i,j),v(i+1,j),v(i+1,j+1)),(v(i,j),v(i+1,j+1),v(i,j+1))]}
        tor.append(census(f,{v(i,j):(i+j)%3 for i,j in it.product(range(L),repeat=2)}))
    return dict(samples=len(rows),distinct_labeled=len(seen),counterexample=counter,fit_rank=[X.rank(),X.row_join(Y).rank()],adjacency_fit_rank=[X2.rank(),X2.row_join(Y).rank()],torus=tor,rows=rows)

def collective():
    out=[]; explicit=[]
    for N in (1,2,3,4,8,16,32,64):
        comb=lambda n,k:math.comb(n,k) if 0<=k<=n else 0
        for M in range(-N,N+1):
            den=comb(2*N,N+M)
            ex=sum(Q(N*m*m*comb(2,1+m)*comb(2*N-2,N+M-1-m),den) for m in (-1,0,1))
            assert ex==Q(N*(N-1)+M*M,2*N-1)
        if N<=4:
            states=list(it.product((-1,0,1),repeat=N)); ix={s:i for i,s in enumerate(states)}
            V=np.zeros((len(states),2*N+1)); A=np.zeros((len(states),len(states)))
            for i,s in enumerate(states):
                V[i,sum(s)+N]=math.sqrt(math.prod(comb(2,1+m) for m in s)/comb(2*N,N+sum(s)))
                for k,m in enumerate(s):
                    if m<1:
                        t=list(s);t[k]+=1;A[ix[tuple(t)],i]=math.sqrt(2)
            Z=np.diag([sum(m*m for m in s) for s in states])
            Jp=np.diag(np.sqrt([N*(N+1)-m*(m+1) for m in range(-N,N)]),-1)
            assert np.allclose(V.T@V,np.eye(2*N+1)) and np.allclose(A@V,V@Jp)
            assert np.allclose(V.T@Z@V,np.diag([(N*(N-1)+m*m)/(2*N-1) for m in range(-N,N+1)]))
            explicit.append(dict(N=N,dimension=len(states),leakage_norm=float(np.linalg.norm(Z@V-V@(V.T@Z@V),2))))
        # Four parallel-edge blocks form a single plaquette; projected microscopic electric term U=1.
        for J in (1,10,100):
            m=np.arange(-N,N+1,dtype=float); a=(1-m[:-1]*(m[:-1]+1)/(N*(N+1)))**2
            e=eigh_tridiagonal(2*m*m/(2*N-1),-J*a,select='i',select_range=(0,1),eigvals_only=True)
            mr=np.arange(-160,161,dtype=float)
            er=eigh_tridiagonal(2*mr*mr/(2*N-1),-J*np.ones(320),select='i',select_range=(0,1),eigvals_only=True)
            out.append(dict(N=N,J=J,effective_electric=1/(2*N-1),gap=float(e[1]-e[0]),rotor_gap=float(er[1]-er[0]),relative_error=float(abs((e[1]-e[0])/(er[1]-er[0])-1))))
    scaling=[]
    for N in (32,64,128,256,512,1024):
        for rho in (.25,1,4):
            J=rho*N;m=np.arange(-N,N+1,dtype=float);a=(1-m[:-1]*(m[:-1]+1)/(N*(N+1)))**2
            e=eigh_tridiagonal(2*m*m/(2*N-1),-J*a,select='i',select_range=(0,1),eigvals_only=True)
            er=eigh_tridiagonal(2*m*m/(2*N-1),-J*np.ones(2*N),select='i',select_range=(0,1),eigvals_only=True)
            scaling.append(dict(N=N,rho=rho,gap_ratio=float((e[1]-e[0])/(er[1]-er[0])),predicted=math.sqrt(1+4*rho)))
    assert all(abs(x['gap_ratio']-x['predicted'])<.03 for x in scaling[-3:])
    return dict(double_scaling=scaling,exact_flux_windows= sum(2*N+1 for N in (1,2,3,4,8,16,32,64)),explicit=explicit,scan=out,scope='engineered parallel-link max-spin projection, not Wilsonian blocking of cubic lattice')

def exceptional():
    roots=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            v=[0]*8;v[i]=a;v[j]=b;roots.append(tuple(v))
    roots += [s for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0]
    assert len(set(roots))==240
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    def rt(i,j,s=-1):
        v=[0]*8;v[i]=2;v[j]=2*s;return tuple(v)
    A=[rt(0,1),rt(1,2)]; weak=[rt(3,4),rt(3,4,1),rt(5,6),rt(5,6,1)]
    assert dot(*A)==-4 and all(dot(x,y)==0 for x in A for y in weak) and all(dot(x,y)==0 for x,y in it.combinations(weak,2))
    E6=[r for r in roots if all(dot(r,a)==0 for a in A)]; assert len(E6)==72
    central=[r for r in roots if all(dot(r,a)==0 for a in A+weak)]
    inside=[rt(3,4),rt(4,5)]; cen6=[r for r in E6 if all(dot(r,a)==0 for a in inside)]
    assert len(cen6)==12
    orth2=[p for p in it.combinations(cen6,2) if dot(*p)==0]
    assert orth2 and not any(all(dot(x,y)==0 for x,y in it.combinations(p,2)) for p in it.combinations(cen6,3))
    weights=[]
    for r in roots:
        w=[dot(r,a)//4 for a in A+weak]; assert all(dot(r,a)%4==0 for a in A+weak)
        weights.append(((w[0]+2*w[1])%3,*(x%2 for x in w[2:]),r[7]))
    kernel=[]
    for a,*z in it.product(range(3),*(range(2) for _ in range(4)),range(6)):
        b=z[:4];u=z[4]
        if all((2*a*w[0]+3*sum(x*y for x,y in zip(b,w[1:5]))+u*w[5])%6==0 for w in weights):kernel.append([a,*b,u])
    assert all(tuple(-x for x in r) in roots for r in roots)
    assert [0,1,1,1,1,0] in kernel
    return dict(previous_single_doublet_descends=False,E8_root_count=240,E6_centralizer_roots=72,E6_regular_color_centralizer_roots=len(cen6),E6_example_max_orthogonal_A1=2,E8_regular_color_plus_A1_four_root_centralizer=len(central),E8_Cartan_centralizer_rank=2,root_generators=A+weak,center_kernel=kernel,scope='specific regular root embedding, adjoint real, no chiral family or Higgs dynamics')

def cartan(n,es):
    A=2*sp.eye(n)
    for i,j in es:A[i,j]=A[j,i]=-1
    return A
def modkernel(M,p):
    a=[[int(x)%p for x in row] for row in M.tolist()]; piv=[]; i=0
    for j in range(M.cols):
        k=next((k for k in range(i,M.rows) if a[k][j]),None)
        if k is None:continue
        a[i],a[k]=a[k],a[i]; z=pow(a[i][j],-1,p); a[i]=[x*z%p for x in a[i]]
        for k in range(M.rows):
            if k!=i and a[k][j]:
                z=a[k][j];a[k]=[(x-z*y)%p for x,y in zip(a[k],a[i])]
        piv.append(j);i+=1
    j=next(j for j in range(M.cols) if j not in piv); v=[0]*M.cols;v[j]=1
    for i,k in enumerate(piv):v[k]=-a[i][j]%p
    return v,j
def saturate(M):
    steps=[]
    while True:
        D=smith_normal_form(M,domain=ZZ); idx=math.prod(abs(int(D[i,i])) for i in range(M.cols))
        if idx==1:return M,steps
        p=int(next(iter(sp.factorint(idx))));v,j=modkernel(M,p); col=M*sp.Matrix(v)/p
        assert all(x.is_Integer for x in col); M[:,j]=col;steps.append(p)
def interface():
    K=sp.diag(cartan(6,[(0,1),(1,2),(2,3),(3,4),(2,5)]),cartan(2,[(0,1)]));D=sp.Matrix([[0,3],[3,0]])
    a,b=[K.inv()*sp.eye(8)[:,i] for i in (0,6)]
    B=sp.eye(8);B[:,7]=a+b;E=B.T*K*B;M=B.inv()
    assert E.det()==1 and all(x.is_Integer for x in M)
    F=sp.diag(K,-D,-E)
    g=a.col_join(D.inv()*sp.Matrix([1,-1])).col_join(sp.eye(8)[:,0])
    h=b.col_join(D.inv()*sp.Matrix([1,1])).col_join(sp.zeros(8,1))
    T=g.row_join(h); assert T.T*F*T==sp.zeros(2) and all(x.is_Integer for x in F*T)
    N=sp.eye(8).col_join(sp.zeros(2,8)).col_join(M)
    N=N.row_join(sp.zeros(8,1).col_join(sp.Matrix([1,0])).col_join(sp.zeros(8,1)))
    assert N.T*F*N==sp.zeros(9)
    for v in ((g.row_join(h)).T*F*N).nullspace():
        x=N*v
        if T.row_join(x).rank()>T.rank():T=T.row_join(x)
    assert T.cols==9 and T.T*F*T==sp.zeros(9)
    V=sp.Matrix.hstack(*[x*sp.ilcm(*[z.q for z in x]) for x in [T[:,j] for j in range(9)]])
    V,steps=saturate(V); assert V.T*F*V==sp.zeros(9) and V.rank()==9
    l=F*V; assert l.T*F.inv()*l==sp.zeros(9)
    assert V.row_join(3*g).rank()==V.row_join(3*h).rank()==9
    # Exact integer coordinates in primitive local lattice.
    coords=[V.gauss_jordan_solve(3*x)[0] for x in (g,h)];assert all(z.is_Integer for x in coords for z in x)
    W=sp.Matrix.hstack(*[(V.T*F).gauss_jordan_solve(sp.eye(9)[:,i])[0].subs({x:0 for x in (V.T*F).gauss_jordan_solve(sp.eye(9)[:,i])[1]}) for i in range(9)])
    W=W-V*(W.T*F*W)/2
    P=V.row_join(W); hyper=sp.zeros(9).row_join(sp.eye(9)).col_join(sp.eye(9).row_join(sp.zeros(9)))
    assert P.T*F*P==hyper
    # Canonical velocity I and harmonic pinning m^2=1 for second half give nine relativistic harmonic pairs.
    pin=sp.diag(*([0]*9+[1]*9)); harmonic=[]
    for q in (Q(1,16),Q(1,8),Q(1,2),Q(1)):
        q=sp.Rational(q.numerator,q.denominator); A=hyper*(q*q*sp.eye(18)+pin)/q
        assert A*A==(1+q*q)*sp.eye(18)
        harmonic.append(dict(q=str(q),omega_squared=str(1+q*q),multiplicity=9))
    return dict(canonical_complement=[[str(z) for z in row] for row in W.tolist()],harmonic_controls=harmonic,primitive_null_vectors=V.tolist(),local_cosine_vectors=l.tolist(),saturation_primes=steps,graph_generator_triples=[list(x) for x in coords],rank=9,graph_glue_dual_vectors=[[str(z) for z in x] for x in (g,h)],scope='commuting local edge interactions and graph condensation candidates; harmonic gap in chosen velocity comparator; interacting relevance not simulated')

def global_lines():
    matter=[(1,1,1),(2,0,-4),(2,0,2),(0,1,-3),(0,0,6),(0,0,0),(0,1,3)]
    labels=list(it.product(range(3),range(2),range(6)))
    k=lambda x:(2*x[0]+3*x[1]+x[2])%6
    assert all(k(x)==0 for x in matter)
    screen={(0,0,0)}
    for a in matter:screen={((x[0]+i*a[0])%3,(x[1]+i*a[1])%2,(x[2]+i*a[2])%6) for x in screen for i in range(6)}
    assert screen=={x for x in labels if k(x)==0}
    out=[]
    for d in (1,2,3,6):
        allowed=[x for x in labels if k(x)%d==0]; assert len(allowed)//len(screen)==6//d
        out.append(dict(quotient=d,allowed_labels=len(allowed),screened_classes=len(allowed)//len(screen),one_form_order=6//d,min_hypercharge_magnetic_flux=str(Q(1,d)),minimal_center_magnetic_twist=[(6//d)%3,(6//d)%2]))
    return out
def higgs():
    H=sp.Matrix([[0,-2,6],[1,-1,0]])
    D=smith_normal_form(H,domain=ZZ)
    assert [abs(D[i,i]) for i in range(2)]==[1,2]
    # Quotient by any central element invisible to matter cannot remove parity:
    # a neutral lepton has charge (0,1,-3), the primitive half of first Higgs row.
    nu=sp.Matrix([[0,1,-3]])
    assert H[0,:]==-2*nu
    return dict(Higgs_integer_charge_matrix=H.tolist(),smith_invariants=[1,2],unbroken_continuous_generator=[3,3,1],neutral_lepton_charge=nu.tolist(),scope='specified maximal Abelian torus and triplet/bidoublet VEVs; not spin-gauge or full topological phase classification')

def barycentric_tests():
    def subdivide(fs):
        D=inc(fs); vs=sorted({v for f in fs for v in f});c={v:0 for v in vs}
        ei={e:i+len(vs) for i,e in enumerate(sorted(D))}
        fi={f:i+len(vs)+len(D) for i,f in enumerate(sorted(fs))}
        c.update({v:1 for v in ei.values()});c.update({v:2 for v in fi.values()})
        return {tuple(sorted((v,ei[e],fi[f]))) for f in fs for e in edges(f) for v in e},c
    def direct_motifs(fs):
        D=inc(fs); opp=co.Counter(move(e,D)[2] for e in D); near=0
        for e in D:
            r,_,new=move(e,D)
            for be in {x for f in r for x in edges(f)}-{e}:
                y=next(x for x in be if x in new); yp=next(x for x in new if x!=y)
                other=next(f for f in D[be] if f not in r);z=next(x for x in other if x not in be)
                near+=int(tuple(sorted((yp,z))) in D)
        return near,sum(k*(k-1) for k in opp.values())
    rng=random.Random(128); fs=set(it.combinations(range(4),3)); out=[]
    for i in range(6):
        f,c=subdivide(fs); x=census(f,c);near,far=direct_motifs(f)
        assert near==2*len(f) and far==len(f) and x['near_blocked']==near and x['far_blocked']==far
        assert Q(x['coefficient'])==Q(9*len(f),2)
        out.append(dict(F=len(f),coefficient=x['coefficient'],near=near,far=far))
        face=rng.choice(sorted(fs));new=4+i;fs=(fs-{face})|{tuple(sorted(e+(new,))) for e in edges(face)}
    return out

def run():return dict(barycentric=barycentric_tests(),geometry=geometry(),collective=collective(),exceptional=exceptional(),interface=interface(),global_lines=global_lines(),higgs=higgs())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
