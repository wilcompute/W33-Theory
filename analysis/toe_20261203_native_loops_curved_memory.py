"""Seven research controls: native syndrome loops, curved chiral bundles, local refinement counterterms,
restricted logical ribbons, adaptive gauge basis, and spectral/curvature checks."""
import itertools as it, collections as co, math, json, contextlib, io
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from toe_20261203_bulk_refinement_chiral_annulus import weighted
from toe_20261203_refinement_block_chiral_lines import subdivide
from toe_20261203_collective_curvature_global import inc,move,edges
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
def native():
    path=HERE/'explore_pass12777_twoblock.py'
    G={'__file__':str(path),'__name__':'audit'}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(path.read_text(encoding='utf-8-sig').split('codes = {')[0],G)
    GX,r,c=G['GX'],G['r'],G['c']
    SA=np.vstack([GX,r])%3
    SB=G['nullspace_mod'](np.vstack([SA,c])%3,3)%3
    RB={tuple(x) for x in G['rowspace'](SB)}
    classes=co.defaultdict(list)
    for i,x in enumerate(SA.T):classes[tuple(x)].append(i)
    assert all(any(k) for k in classes)
    for inds in classes.values():
        for i,j in it.product(inds,repeat=2):
            x=np.zeros(SA.shape[1],int);x[i]+=1;x[j]-=1
            assert tuple(x%3) in RB
    # Cyclic oriented plaquette: one positive microscopic shift on each edge.
    # Intermediate cost is number of vertices carrying nonzero syndrome times its weight.
    coeff=Q(0)
    for p in it.permutations(range(4)):
        v=[0]*4;den=1
        for e in p[:-1]:
            v[e]+=1;v[(e+1)%4]-=1
            den*=sum(x!=0 for x in v)
        coeff+=Q(1,den)
    assert coeff==Q(5,2)
    data=json.loads((ROOT/'data/explore_pass12779_holonomy.json').read_text(encoding='utf-8-sig'))
    k=np.array(data['pattern'],int);omega=np.exp(2j*np.pi/3)
    raw=sum(coeff*Q(len(ids)**4,sum(x!=0 for x in sy)**3) for sy,ids in classes.items())
    # For identical site phase pattern on each CYCLICALLY oriented link, the winding picks up 4theta_i.
    # On a square with axis-oriented uniform background phases, reverse edges conjugate: |sum phase|^4.
    rows=[]
    for pat in [np.zeros(len(k),int),k]:
        z=sum(float(coeff)/sum(x!=0 for x in sy)**3*sum(omega**pat[ids])**4 for sy,ids in classes.items())
        u=sum(float(coeff)/sum(x!=0 for x in sy)**3*abs(sum(omega**pat[ids]))**4 for sy,ids in classes.items())
        rows.append(dict(pattern=pat.tolist(),cyclic=[z.real,z.imag],axis_uniform=float(u)))
    return dict(SA=SA.tolist(),SB=SB.tolist(),syndrome_classes=[dict(syndrome=list(s),sites=ids) for s,ids in classes.items()],ordered_history_coefficient=str(coeff),unphased=str(raw),rows=rows,native_open_hopping_control=dict(unphased=data['unphased'],best=data['best_leading_CJ']),scope='exact fourth-order coefficient for one positive hop per edge around cyclic square in native balanced CSS shift model; external common U1 probe and prescribed site phases; not all matter loops or continuum photon')
def bundle():
    ts=(1,2,2,2)
    s=[sum(ts[j]*ts[k] for j,k in it.combinations([z for z in range(4) if z!=i],2)) for i in range(4)]
    def index(x):return 2*(sum(x)+sum(x[i]*x[j]*x[k] for i,j,k in it.combinations(range(4),3)))
    def c2(M):return [-2*sum(sum(x[j]*x[k] for j,k in it.combinations([z for z in range(4) if z!=i],2)) for x in M) for i in range(4)]
    v=[x for x in it.product(range(-4,5),repeat=4) if sum(a*b for a,b in zip(x,s))==0];S=set(v);ans=[]
    for a,b in it.combinations_with_replacement(v,2):
        c=tuple(-x-y for x,y in zip(a,b))
        if c not in S or c<b:continue
        M=[a,b,c]
        if sum(map(index,M))==6 and max(c2(M))<=24:ans.append((M,c2(M)))
    M=[(-2,-1,1,3),(0,0,1,-1),(2,1,-2,-2)]
    C=c2(M);assert (M,C) in ans and C==[4,20,22,10]
    def ambient(x):
        if -1 in x:return [0]*5
        d=math.prod(abs(k+1) for k in x);a=[0]*5;a[sum(k<-1 for k in x)]=d;return a
    cohom=[]
    for x in M:
        a=ambient(x);b=ambient(tuple(k-2 for k in x));assert not any(b)
        cohom.append(a[:4])
        assert sum((-1)**i*n for i,n in enumerate(a))==index(x)
    assert cohom==[[0,0,0,0],[0,0,0,0],[0,0,6,0]]
    # Simultaneous sign flip on second homogeneous coordinate of each P1.
    monomials=list(it.product(range(3),repeat=4))
    inv=[x for x in monomials if sum(x)%2==0]
    fixed=list(it.product((0,2),repeat=4))
    assert all(x in inv for x in fixed) and len(inv)==41
    # invariant monomials x_i^2/y_i^2 span basepoint-free system, fixed points avoided by nonzero coefficients.
    return dict(Kahler=ts,slope_weights=s,candidates=len(ans),bundle=M,indices=list(map(index,M)),c2=C,anomaly_remainder=[24-x for x in C],ambient_Koszul_cohomology=cohom,upstairs_h=[sum(x[i] for x in cohom) for i in range(4)],quotient_h=[0,0,3,0],invariant_monomials=len(inv),fixed_ambient_points=len(fixed),scope='generic smooth invariant tetraquadric and natural Z2 lift of ambient line bundles; numerical effective anomaly class, torsion and full heterotic solution unverified')
def gravity():
    rng=np.random.default_rng(2026);out=[]
    for i in range(4):
        v=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)*(1+rng.random((6,1)))
        fs=list(it.product((0,1),(2,3),(4,5)));c={j:j//2 for j in range(6)};row=[]
        for depth in range(2):
            D=inc(fs); V=np.array(v);A={};d=np.full(len(v),2*np.pi)
            for f in fs:
                p=V[list(f)];A[f]=np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]))/2
                for j,k in enumerate(f):
                    a=p[(j+1)%3]-p[j];b=p[(j+2)%3]-p[j];d[k]-=np.arctan2(np.linalg.norm(np.cross(a,b)),a@b)
            def area(f):
                if f not in A:
                    p=V[list(f)];A[f]=np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]))/2
                return A[f]
            def w(m):return sum(area(f) for f in m[0]|m[1])/6
            W={e:w(move(e,D)) for e in D};s=sum(W.values());local=[]
            # Evaluate connected motif counterterm without enumerating remote legal histories.
            opposite=co.defaultdict(list)
            for e in D:opposite[move(e,D)[2]].append(e)
            for e in D:
                r,a,n=move(e,D);ne={z for f in r for z in edges(f)}-{e};we=W[e]
                term=we**2+sum(we*W[f] for f in opposite[n] if f!=e)
                D1={z:set(y) for z,y in D.items()}
                for f in r:
                    for z in edges(f):
                        D1[z].remove(f)
                        if not D1[z]:del D1[z]
                for f in a:
                    for z in edges(f):D1.setdefault(z,set()).add(f)
                for f in ne:
                    m=move(f,D1);term+=we*(W[f]-(w(m) if m else 0))
                local.append(term)
            old=weighted(v,fs,c)
            assert abs(sum(local)-old['raw_C4'])<1e-8
            scale=old['area']/s;target=float(d@d)
            counter=target-sum(local)*scale**2
            row.append(dict(F=len(fs),bare=old['normalized_C4'],counterterm=counter,renormalized=old['normalized_C4']+counter,target=target))
            if depth==0:
                nv=len(v);v,fs=subdivide(v,fs);deg=co.Counter(x for e in inc(fs) for x in e);c={j:(0 if j<nv else 1 if deg[j]==4 else 2) for j in range(len(v))}
        assert abs(row[0]['renormalized']-row[1]['renormalized'])<1e-8
        out.append(row)
    return dict(rows=out,scope='explicit configuration-diagonal fourth-order counterterm, target prescribed sum deficits squared; local motifs apart from overall amplitude normalization; offdiagonal dynamics/constraints not fixed')
def ribbon():
    out=[]
    for n in range(2,9):
        # A rough-boundary radial string: error exponents on n edges, interior syndrome differences.
        st=np.array(list(it.product(range(3),repeat=n)),dtype=np.int8);N=len(st);powers=3**np.arange(n-1,-1,-1)
        E=np.count_nonzero(np.diff(st,axis=1),axis=1);ix=np.arange(N)
        rows=[];cols=[]
        for i in range(n):
            for d in (1,2):rows.extend(ix+(((st[:,i]+d)%3)-st[:,i])*powers[i]);cols.extend(ix)
        A=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(N,N)).tocsr()
        assert np.sum(E==0)==3
        # Count all minimal positive strings with exact denominators by subset recurrence.
        f={0:Q(1)}
        for m in range(1,1<<n):
            a=sum(f[m^(1<<i)] for i in range(n) if m>>i&1)
            walls=sum(((m>>i)^(m>>(i+1)))&1 for i in range(n-1))
            f[m]=a/walls if walls else a
        C=f[(1<<n)-1]
        assert C==2**(n-1)
        for h in (.05,.1,.2):
            H=diags(E)-h*A
            ev=np.sort(eigsh(H,k=4,which='SA',tol=1e-12,v0=np.cos(np.arange(N)*.7)+.17,return_eigenvectors=False))
            split=float((ev[1]+ev[2])/2-ev[0])
            assert abs(ev[1]-ev[2])<1e-8
            out.append(dict(length=n,dimension=N,h=h,splitting=split,leading=3*float(C)*h**n,ratio=split/(3*float(C)*h**n),gap_above_triplet=float(ev[3]-ev[2])))
    return dict(scan=out,scope='exact invariant error subspace for perturbation restricted to one rough-boundary radial string; two decoupled copies yield nine-state band, not generic exceptional microscopic interface')
def adaptive():
    sites=list(it.product(range(2),repeat=3));idx={(v,a):3*i+a for i,v in enumerate(sites) for a in range(3)}
    sh=lambda v,a:tuple((x+(i==a))%2 for i,x in enumerate(v))
    pla=[((idx[v,a],1),(idx[sh(v,a),b],1),(idx[sh(v,b),a],-1),(idx[v,b],-1)) for v in sites for a,b in it.combinations(range(3),2)]
    moves=[tuple((i,s*d) for i,d in p) for p in pla for s in (-1,1)]
    def adj(x):
        for mv in moves:
            if any(abs(x[i]+d)>2 for i,d in mv):continue
            t=list(x);a=1.;z=0
            for i,d in mv:
                a*=math.sqrt(1-x[i]*(x[i]+d)/6);t[i]+=d;z+=int(x[i]==0)+int(t[i]==0)
            yield tuple(t),a*(1-z/(324*64**2))
    st=[(0,)*24];ix={st[0]:0}
    # Start with all one-plaquette moves, then select by exact external residual.
    for t,a in adj(st[0]):
        if t not in ix:ix[t]=len(st);st.append(t)
    out=[]
    for count in (0,2000,6000,16000):
        if count:
            for x in sorted(ext,key=lambda x:(-abs(ext[x]),x))[:count]:
                ix[x]=len(st);st.append(x)
        rows=[];cols=[];vals=[];D=[]
        for k,x in enumerate(st):
            z=x.count(0);D.append(sum(a*a for a in x)/6-z/(27*64)+z/(486*64**2))
            for t,a in adj(x):
                if t in ix:rows.append(ix[t]);cols.append(k);vals.append(-a)
        H=diags(D)+coo_matrix((vals,(rows,cols)),shape=(len(st),len(st))).tocsr()
        ev,g=eigsh(H,k=1,which='SA',tol=1e-10,v0=np.ones(len(st)));E=ev[0];g=g[:,0]
        if g.sum()<0:g=-g
        ext=co.defaultdict(float)
        for x,p in zip(st,g):
            for t,a in adj(x):
                if t not in ix:ext[t]-=a*p
        resid=math.sqrt(sum(v*v for v in ext.values()))
        O=np.array([sum(x[idx[v,1]]*(-1)**v[0] for v in sites)/math.sqrt(8) for x in st]);v=O*g;v-=g*(g@v)
        S=v@v;cent=v@(H@v-E*v)/S
        out.append(dict(states=len(st),energy=float(E),external_residual=resid,external_states=len(ext),S=float(S),centroid=float(cent)))
        assert np.linalg.norm(H@g-E*g)<1e-7
    assert all(a['energy']>=b['energy']-1e-8 for a,b in zip(out,out[1:]))
    return dict(scan=out,scope='adaptive zero-winding selected basis, exact external residual for effective Hamiltonian through penalty order2; no ground-state error bound or full spectrum convergence')
def extra():
    # Fourier isolate the single-site oriented four-link loop, excluding shorter local Z3 cycles.
    st=list(it.product(range(3),repeat=3));ix={x:i for i,x in enumerate(st)}
    D=np.diag([sum(a!=0 for a in x)+int(sum(x)%3!=0) for x in st]);T=[]
    for e in range(4):
        A=np.zeros((27,27),complex)
        for i,x in enumerate(st):
            y=list(x)
            if e<3:y[e]=(y[e]+1)%3
            if (e+1)%4<3:y[(e+1)%4]=(y[(e+1)%4]-1)%3
            A[ix[tuple(y)],i]=1
        T.append(A)
    rows=[]
    for h in (.05,.025,.0125):
        c=0j
        for a in it.product(range(5),repeat=4):
            ph=np.exp(2j*np.pi*np.array(a)/5);B=sum(z*A for z,A in zip(ph,T))
            c+=np.linalg.eigvalsh(D-h*(B+B.conj().T))[0]*np.prod(ph.conj())/625
        rows.append(dict(h=h,coefficient=-c.real/h**4,imaginary=float(c.imag)))
    assert abs(rows[-1]['coefficient']-2.5)<.001
    # Generic invariant Koszul multiplication for the one nontrivial charged-singlet map.
    k=(-4,-2,3,5);src=tuple(x-2 for x in k)
    def basis(deg):return list(it.product(*(range(x+1) if x>=0 else range(x+1,0) for x in deg)))
    A=basis(src);B=basis(k);idx={x:i for i,x in enumerate(B)}
    rng=np.random.default_rng(100);mon=[x for x in it.product(range(3),repeat=4) if sum(x)%2==0]
    coeff=rng.integers(1,101,len(mon));M=np.zeros((len(B),len(A)),dtype=int)
    for j,a in enumerate(A):
        for b,c in zip(mon,coeff):
            x=tuple(i+l for i,l in zip(a,b))
            if x in idx:M[idx[x],j]+=c
    rank=0
    for j in range(M.shape[1]):
        ids=np.flatnonzero(M[rank:,j]%101)
        if not len(ids):continue
        i=rank+int(ids[0]);M[[i,rank]]=M[[rank,i]]
        M[rank]=M[rank]*pow(int(M[rank,j]%101),-1,101)%101
        M[rank+1:]=(M[rank+1:]-M[rank+1:,j,None]*M[rank,None,:])%101
        rank+=1
        if rank==len(B):break
    assert (len(A),len(B),rank)==(120,72,72)
    return dict(loop_fourier=rows,singlet_Koszul_rank=rank,source=len(A),target=len(B),invariant_polynomial_coefficients=[int(x) for x in coeff],invariant_monomials=mon,upstairs_singlets_h1={'L1/L3':48,'L2/L1':18},downstairs_singlets_h1={'L1/L3':24,'L2/L1':9},scope='generic rank certificate modulo 101 implies nonzero characteristic-zero minor; exact index/cohomology, not masses or full anomaly cancellation')
def run():
    return dict(native=native(),bundle=bundle(),gravity=gravity(),ribbon=ribbon(),adaptive=adaptive(),extra=extra())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=int))
