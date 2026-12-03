"""Periodic collective-link pilot, weighted refinement, chiral flux, interface homology and global gauge checks."""
import itertools as it, collections as co, math, json
from fractions import Fraction as Q
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from toe_20261203_collective_curvature_global import inc,move,edges
from toe_20261203_refinement_block_chiral_lines import subdivide

def cube(cap,W,J=1):
    L=2; sites=list(it.product(range(L),repeat=3))
    idx={(v,a):3*i+a for i,v in enumerate(sites) for a in range(3)}
    shift=lambda v,a:tuple((x+(i==a))%L for i,x in enumerate(v))
    pla=[((idx[v,a],1),(idx[shift(v,a),b],1),(idx[shift(v,b),a],-1),(idx[v,b],-1)) for v in sites for a,b in it.combinations(range(3),2)]
    moves=[tuple((i,s*d) for i,d in p) for p in pla for s in (-1,1)]
    seed=[0]*24
    for y in range(W):
        for x in range(L):seed[idx[(x,y,0),0]]=1
    seed=tuple(seed);st=[seed];ix={seed:0};sq=[sum(x*x for x in seed)];rows=[];cols=[];vals=[]
    for k,x in enumerate(st):
        for mv in moves:
            en=sq[k]+sum(2*x[i]*d+1 for i,d in mv)
            if en>cap or any(abs(x[i]+d)>2 for i,d in mv):continue
            t=list(x);a=1.
            for i,d in mv:
                a*=math.sqrt(1-x[i]*(x[i]+d)/6);t[i]+=d
            t=tuple(t)
            if t not in ix:ix[t]=len(st);st.append(t);sq.append(en)
            rows.append(ix[t]);cols.append(k);vals.append(a)
    A=coo_matrix((vals,(rows,cols)),shape=(len(st),len(st))).tocsr()
    assert np.max(abs((A-A.T).data),initial=0)<1e-12
    X=np.array(st,dtype=np.int8);G=np.zeros((8,24),int)
    for k,v in enumerate(sites):
        for a in range(3):G[k,idx[v,a]]+=1;G[sites.index(shift(v,a)),idx[v,a]]-=1
    assert not np.any(X@G.T) and np.all(X[:,0::3].sum(axis=1)==2*W)
    assert not np.any(X[:,1::3].sum(axis=1)) and not np.any(X[:,2::3].sum(axis=1))
    # Omit identical projected electric constant 24/3. Leading penalty correction.
    D=np.array(sq)/6;Z=np.sum(X==0,axis=1);H=diags(D)-J*A
    ev,v=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(len(st)));g=v[:,0];E=ev[0]
    out=dict(cap=cap,W=W,states=len(st),energy=float(E),cutoff_probability=float(np.sum(g[np.array(sq)>=cap-1]**2)))
    ec=eigsh(H-diags(Z/(27*64)),k=1,which='SA',return_eigenvectors=False,tol=1e-10,v0=g)[0];out['corrected_energy']=float(ec)
    if W==0:
        O=sum(X[:,idx[v,1]]*(-1)**v[0] for v in sites)/math.sqrt(8)
        p=O*g;p-=g*(g@p);S=p@p;m1=p@(H@p-E*p);m2=np.linalg.norm(H@p-E*p)**2
        out.update(S=float(S),m1=float(m1),centroid=float(m1/S),relative_width=float(math.sqrt(max(0,m2/S-(m1/S)**2))/(m1/S)))
    return out
def periodic():
    rows=[cube(cap,w) for cap in (4,8,12) for w in ((0,1) if cap==4 else (0,1,2))]
    wind=[]
    for cap in (8,12):
        a,b,c=[x for x in rows if x['cap']==cap];d1=b['energy']-a['energy'];d2=c['energy']-a['energy']
        wind.append(dict(cap=cap,delta1=d1,delta2=d2,ratio=d2/d1))
    return dict(rows=rows,winding=wind,scope='reachable capped component only, not full sector or thermodynamic convergence')

def penalty():
    out=[]
    for lam in (4,16,64,256,1024):
        H=np.array([[1/3,math.sqrt(2)/3],[math.sqrt(2)/3,6*lam+2/3]])
        ev,V=np.linalg.eigh(H);e=ev[0]
        a=1/3-1/(27*lam);b=a+1/(486*lam**2)
        # One zero-flux endpoint loses overlap when dressed; local normalized raising annihilates singlet.
        exact=abs(V[0,0]);approx=1-1/(324*lam**2)
        assert abs(e-b)<abs(e-a)
        out.append(dict(lambda_penalty=lam,exact_energy=float(e),order1_error=abs(e-a),order2_error=abs(e-b),exact_overlap=float(exact),overlap_error=abs(exact-approx)))
    return dict(scan=out,diagonal_order2='N0/(486 lambda^2)',hop_factor='1 - n_changed_zero_endpoints/(324 lambda^2)',scope='fixed finite graph SW expansion; leading energy/hop corrections; exact local check, not complete bulk spectral test')

def weighted(v,fs,c):
    fs=set(fs);D=inc(fs);V=np.array(v,float);cache={}
    def area(f):
        if f not in cache:
            a,b,d=V[list(f)];cache[f]=np.linalg.norm(np.cross(b-a,d-a))/2
        return cache[f]
    def wt(r,a):return sum(area(f) for f in r|a)/6
    W={e:wt(*move(e,D)[:2]) for e in D}
    S=sum(W.values()); connected=sum(w*w for w in W.values())
    paths=co.defaultdict(float);cost={}
    for e in D:
        r,a,n=move(e,D);w=W[e];D1={x:set(y) for x,y in D.items()}
        for f in r:
            for z in edges(f):
                D1[z].remove(f)
                if not D1[z]:del D1[z]
        for f in a:
            for z in edges(f):D1.setdefault(z,set()).add(f)
        near={z for f in r for z in edges(f)}-{e}
        for f in D:
            if f==e:continue
            mv=move(f,D1)
            if mv is None:connected+=w*W[f];continue
            r2,a2,n2=mv;w2=wt(r2,a2)
            if f in near:connected+=w*(W[f]-w2)
            else:assert abs(w2-W[f])<1e-12
            k=((r|(r2-a))-a2,(a-r2)|(a2-r));d=1+int(c[n2[0]]==c[n2[1]])
            paths[k]+=math.sqrt(w*w2);assert cost.setdefault(k,d)==d
    direct=S*S-sum(x*x/cost[k] for k,x in paths.items())
    assert abs(direct-connected)<1e-8*max(1,abs(connected))
    A=sum(area(f) for f in fs)
    # Normalize t^2 globally to keep second order equal to -A at fixed J=1.
    return dict(F=len(fs),area=A,raw_S=S,raw_C4=direct,normalized_C4=direct*(A/S)**2,normalized_C4_over_area2=direct/S**2)
def geometry():
    rng=np.random.default_rng(71);out=[]
    for i in range(6):
        v=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)*(1+rng.random((6,1)))
        fs=list(it.product((0,1),(2,3),(4,5)));c={j:j//2 for j in range(6)}
        row=[weighted(v,fs,c)]
        for dep in range(2 if i==0 else 1):
            nv=len(v);oldE=len(inc(fs));v,fs=subdivide(v,fs)
            # subdivide allocates midpoint/face centers interleaved; use face incidence: midpoint valence 4, center 6.
            # Recover exactly via matching coordinates using old data not valence: old vertices color 0, every fine face includes one old vertex.
            # New midpoint has valence four, face center six.
            deg=co.Counter(x for e in inc(fs) for x in e)
            c={j:(0 if j<nv else 1 if deg[j]==4 else 2) for j in range(len(v))}
            assert all(len({c[x] for x in f})==3 for f in fs)
            row.append(weighted(v,fs,c))
        out.append(row)
    exact=[dict(F=F,C4_over_E2=str(Q(2,F)),relative_J_for_matching=str(Q(24,F))) for F in (24,144,864,5184)]
    return dict(weighted=out,uniform_area_normalized_barycentric=exact,scope='symmetric area-only local flip amplitude, embedding chord metric may change on flip; not continuum gravity')

def exceptional():
    r=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            x=[0]*8;x[i]=a;x[j]=b;r.append(tuple(x))
    r += [s for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0]
    r=np.array(r); e=r[(r[:,0]==r[:,1])&(r[:,1]==r[:,2])]
    # canonical D4 in four coordinates (the frame from preceding embedding).
    f=np.zeros((4,8),int);f[0,3:5]=[2,-2];f[1,3:5]=[2,2];f[2,5:7]=[2,-2];f[3,5:7]=[2,2]
    weights=r@f.T//4;assert np.all(r@f.T%4==0)
    patt=co.Counter(tuple(int(x)%2 for x in w) for w in weights)
    assert all(sum(k)%2==0 for k in patt)
    # D4 vector/spinor three eight-dimensional weight sets in standard coordinates, doubled.
    W=[]
    for parity in (None,0,1):
        if parity is None:
            w=[tuple(2*s*int(i==j) for i in range(4)) for j in range(4) for s in (-1,1)]
        else:w=[x for x in it.product((-1,1),repeat=4) if x.count(-1)%2==parity]
        # SU2 frame e1-e2,e1+e2,e3-e4,e3+e4.
        u=[((a-b)//2,(a+b)//2,(c-d)//2,(c+d)//2) for a,b,c,d in w]
        h=co.Counter(tuple(i for i,x in enumerate(t) if x%2) for t in u)
        assert len(h)==2 and set(h.values())=={4}
        # lock pairs (0,1),(2,3); no odd total half-spin.
        diag=co.Counter((sum(t[:2]),sum(t[2:])) for t in u)
        W.append(dict(parity=parity,pairs=[list(x) for x in h],diagonal_weights={str(k):v for k,v in diag.items()}))
    A=np.array([[-3,-3,3],[-1,1,0],[4,2,-3]])
    w=np.array([1,1,2]);assert np.all(A.sum(axis=0)==0) and np.all(A@w==0)
    indices=np.prod(A,axis=1);assert indices.sum()==3
    c2={(i,j):-sum(int(a[i]*a[j]) for a in A) for i,j in it.combinations(range(3),2)}
    areas=[2,2,1];integral=sum(n*areas[3-i-j] for (i,j),n in c2.items())
    assert integral==56
    # bounded search: integer rank-3 traceless split bundle on product of three elliptic curves.
    vec=[a for a in it.product(range(-4,5),repeat=3) if np.dot(a,w)==0];S=set(vec);candidates=set()
    for a,b in it.combinations_with_replacement(vec,2):
        c=tuple(-x-y for x,y in zip(a,b))
        if c in S and sum(map(math.prod,(a,b,c)))==3:candidates.add(tuple(sorted((a,b,c))))
    assert tuple(sorted(map(tuple,A))) in candidates
    return dict(triality=W,E8_center_parities={str(k):v for k,v in patt.items()},flux=A.tolist(),slope_weights=w.tolist(),indices=indices.tolist(),c2={str(k):v for k,v in c2.items()},c2_Kahler_pairing=integral,bounded_index3_candidates=len(candidates),scope='index comparator on flat product torus; Bianchi obstruction; not consistent compactification')

def rank3(M):
    A=np.array(M,dtype=int)%3;i=0
    for j in range(A.shape[1]):
        p=next((p for p in range(i,A.shape[0]) if A[p,j]),None)
        if p is None:continue
        A[[i,p]]=A[[p,i]];A[i]=A[i]*int(A[i,j])%3
        for k in range(A.shape[0]):
            if k!=i:A[k]=(A[k]-A[k,j]*A[i])%3
        i+=1
    return i
def cylinder(L,H,rough):
    vs=list(it.product(range(L),range(H+1)))
    ee=[('x',x,y) for x,y in vs]+[('y',x,y) for x in range(L) for y in range(H)]
    ff=list(it.product(range(L),range(H)))
    rv={v for v in vs if (v[1]==0 and rough[0]) or (v[1]==H and rough[1])}
    re={e for e in ee if e[0]=='x' and ((e[2]==0 and rough[0]) or (e[2]==H and rough[1]))}
    vs=[v for v in vs if v not in rv];ee=[e for e in ee if e not in re]
    B=np.zeros((len(vs),len(ee)),int);C=np.zeros((len(ee),len(ff)),int)
    for j,(a,x,y) in enumerate(ee):
        for v,s in [((x,y),-1),(((x+1)%L,y) if a=='x' else (x,y+1),1)]:
            if v in vs:B[vs.index(v),j]+=s
    for j,(x,y) in enumerate(ff):
        for e,s in [(('x',x,y),1),(('y',(x+1)%L,y),1),(('x',x,y+1),-1),(('y',x,y),-1)]:
            if e in ee:C[ee.index(e),j]+=s
    assert not np.any(B@C%3)
    k=len(ee)-rank3(B)-rank3(C);assert k==int(rough[0]==rough[1])
    witness=None
    if k:
        z=np.zeros(len(ee),int);x=z.copy()
        if rough[0]:
            for y in range(H):z[ee.index(('y',0,y))]=1
            for a in range(L):x[ee.index(('y',a,0))]=1
        else:
            for a in range(L):z[ee.index(('x',a,0))]=1
            for y in range(H+1):x[ee.index(('x',0,y))]=1
        assert not np.any(B@z%3) and not np.any(C.T@x%3) and x@z%3==1
        witness=dict(Z_weight=int(z.sum()),X_weight=int(x.sum()),intersection=int(x@z%3))
    return dict(L=L,H=H,rough=list(rough),links=len(ee),k=k,dimension=3**k,logical_witness=witness)
def interface():
    P=list(it.product(range(3),repeat=4));q=lambda x:(2*x[0]**2+x[1]**2-x[2]*x[3])%3
    add=lambda x,y:tuple((a+b)%3 for a,b in zip(x,y))
    bil=lambda x,y:(q(add(x,y))-q(x)-q(y))%3
    L=[]
    for swap,s in it.product(range(2),(1,-1)):
        l=set()
        for a,b in it.product(range(3),repeat=2):
            u,v=(a+b)%3,2*(a-b)%3
            if swap:u,v=v,u
            l.add((a,b,s*u%3,s*v%3))
        assert all(q(x)==0 for x in l) and {x for x in P if all(bil(x,y)==0 for y in l)}==l
        L.append(l)
    rows=[]
    for i,j in it.product(range(4),repeat=2):
        I=L[i]&L[j];S={add(x,y) for x in L[i] for y in L[j]}
        reps=[];seen=set()
        for x in P:
            if x not in seen:reps.append(x);seen|={add(x,y) for y in S}
        assert len(reps)==len(I) and all(bil(x,y)==0 for x in I for y in S)
        omega=np.exp(2j*np.pi/3);F=np.array([[omega**bil(x,y) for y in reps] for x in sorted(I)])
        assert np.max(abs(F@F.conj().T-len(I)*np.eye(len(I))))<1e-10
        rows.append(dict(i=i,j=j,dimension=len(I),intersection=sorted(I),quotient_representatives=reps))
    return dict(annulus=rows,dimension_matrix=[[len(x&y) for y in L] for x in L],cylinder=[cylinder(L,H,r) for L,H in [(3,2),(4,3),(5,4)] for r in it.product((False,True),repeat=2)],scope='topological annulus algebra and relative CSS cylinder control, not physical microscopic exceptional interface splitting')

def global_group():
    # SU5 embedding of 16 = 10 + 5bar + 1. Fundamental weights y=-2,-2,-2,3,3.
    y=(-2,-2,-2,3,3);reps=[(sum(i<3 for i in p)%3,sum(i>=3 for i in p)%2,sum(y[i] for i in p)) for p in it.combinations(range(5),2)]
    reps += [(2,0,2)]*3+[(0,1,-3)]*2+[(0,0,0)]
    assert all((2*t+3*s+q)%6==0 for t,s,q in reps)
    assert sum(q for t,s,q in reps)==sum(q**3 for t,s,q in reps)==0
    # Dirac cocharacter lift endpoint gamma = (omega3,-1,exp(i pi/3)).
    # Lie algebra path has integral pairing after combining color, weak and Abelian.
    h=[Q(1,3),Q(1,3),Q(-2,3),Q(1,2),Q(-1,2)]
    k=[a+Q(b,6) for a,b in zip(h,y)]
    assert k==[0,0,-1,1,0] and sum(k)==0
    pairs=[sum(k[i] for i in p) for p in it.combinations(range(5),2)]+[-x for x in k]+[Q(0)]
    assert all(x.denominator==1 for x in pairs)
    # SU5 block map kernel: all six hypercharge phases precisely cancel both centers.
    kernels=[(a,b,u) for a,b,u in it.product(range(3),range(2),range(6)) if (2*a-2*u)%6==0 and (3*b+3*u)%6==0]
    assert len(kernels)==6
    return dict(kernel=kernels,monopole_fundamental_pairings=[str(x) for x in k],family_pairings=[str(x) for x in pairs],SU5_pi2='Z',Spin10_combined_H_pi1_vacuum='Z2',Spin10_combined_H_pi2_vacuum='Z',scope='specified SU5/Spin10 embedding and central parity stabilizer, not code-derived or cosmological monopole/string dynamics')
def matter_loop():
    # A localized heavy charged particle on a four-link loop, with external U1 flux.
    # This is a virtual-hopping counterexample to exact matter/pure-link decoupling.
    out=[]
    for t in (.1,.05,.025,.0125):
        def ground(phi):
            H=np.diag([0.,1.,1.,1.]).astype(complex)
            for i in range(4):
                j=(i+1)%4;H[i,j]=-t*np.exp(1j*phi/4);H[j,i]=H[i,j].conjugate()
            return float(np.linalg.eigvalsh(H)[0])
        a,b,c=[ground(phi) for phi in (0,math.pi/2,math.pi)]
        out.append(dict(t=t,E0=a,E90=b,E180=c,normalized_flux_difference=(c-a)/(4*t**4)))
    assert abs(out[-1]['normalized_flux_difference']-1)<.001
    return dict(scan=out,scope='single-particle static flux comparator, not relativistic dynamical matter vacuum or code-specific backreaction')
def run():return dict(periodic=periodic(),penalty=penalty(),geometry=geometry(),exceptional=exceptional(),interface=interface(),global_group=global_group(),matter_loop=matter_loop())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
