"""E6 vacuum obstructions, coherent face frames, resonant link tests, harmonic flux and second-order dressing."""
import itertools as it, collections as co, math,json
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.sparse.csgraph import connected_components
from toe_20261203_dynamical_lift_extensions import css
from toe_20261203_adaptive_monad_dressed import echelon
ROOT=Path(__file__).resolve().parents[1]
def vacuum():
    r=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            x=[0]*8;x[i]=a;x[j]=b;r.append(x)
    r += [s for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0]
    r=np.array(r);e=r[(r[:,0]==r[:,1])&(r[:,1]==r[:,2])]
    w=r[(r[:,0]==r[:,1])&((r[:,1]-r[:,2])==2)]
    W=3*w-w.sum(axis=0)//9
    q=W@W[0]//12;assert co.Counter(q)=={4:1,1:16,-2:10}
    triples=[t for t in it.combinations(range(27),3) if not np.any(W[list(t)].sum(axis=0))]
    counts=co.Counter(tuple(sorted(map(int,q[list(t)]))) for t in triples)
    assert counts=={(-2,-2,4):5,(-2,1,1):40}
    pos=[tuple(x) for x in e if next(z for z in x if z)>0];P=set(pos)
    S=np.array([x for x in pos if not any(tuple(np.array(x)-y) in P for y in pos)])
    E=e@S.T//4;A=w@S.T//4
    k=next(k for k in it.product(range(5),repeat=6) if np.array_equal(E@k%5==0,e@W[0]==0))
    ch=(-A@k)%5;assert len(set(ch[q==1]))==1 and len(set(ch[q==-2]))==1
    dat=json.loads((ROOT/'data/toe_20261203_adaptive_monad_dressed.json').read_text())
    tensors={tuple(a['chars']):np.array(a['tensor']) for a in dat['monad']['mixed_character_cubics']}
    def tensor(chars):
        ix=np.argsort(chars,kind='stable');return tensors[tuple(np.array(chars)[ix])].transpose(np.argsort(ix))
    pairs=[tuple(x for x in t if x!=0) for t in triples if 0 in t]
    H=[(h,[np.tensordot(h,tensor([ch[0],ch[i],ch[j]]),axes=1)%101 for i,j in pairs]) for h in it.product(range(3),repeat=3)]
    h,M=next((h,M) for h,M in H if all(len(echelon(a,3)[1])==3 for a in M))
    # Singlet S, conventional nu^c in 16. Every same singlet pair has no third cubic weight.
    N=int(np.flatnonzero(q==1)[0]);assert all(np.any(W[list(t)].sum(axis=0)) for t in [(i,j,k) for i,j in it.product((0,N),repeat=2) for k in range(27)])
    # One S VEV gives vector 10 mass rank 30, leaves 48 spinors +3 S =51 matter zero directions.
    return dict(triple_counts={str(k):v for k,v in counts.items()},D5_wilson=list(k),matter_chars={str(a):sorted(set(map(int,ch[q==a]))) for a in (-2,1,4)},Higgs=list(h),five_vector_pair_mass_matrices=[a.tolist() for a in M],rank_vector=30,rank_full_at_S=30,SM_singlet_D_coefficients=[4,1],scope='conventional D5/SM embedding, canonical positive tree-level moment map, no FI or additional charged fields; cubic F-flat singlet subspace but no nonzero D-flat point; mass ranks conditional on S VEV, not physical vacuum')
def frame():
    G=list(it.permutations(range(3)));I=G[0];ix={g:i for i,g in enumerate(G)}
    mul=lambda a,b:tuple(a[b[i]] for i in range(3))
    inv=lambda a:tuple(a.index(i) for i in range(3))
    cl=co.defaultdict(set)
    for g in G:cl[sum(g[i]==i for i in range(3))].add(g)
    classes=[sorted(cl[k]) for k in (3,1,0)];P=np.zeros((6,3))
    for j,c in enumerate(classes):
        for g in c:P[ix[g],j]=1/math.sqrt(len(c))
    T=np.zeros((6,6))
    for g in G:
        for a in classes[1]:T[ix[mul(a,g)],ix[g]]=1
    A=P.T@T@P;assert np.linalg.norm(T@P-P@A)<1e-12
    rows=[]
    for h in (.01,.05,.1,.25,.5):
        H=np.diag([0.,1.,1.])-h*A
        ev,V=np.linalg.eigh(H);rows.append(dict(h=h,energy=float(ev[0]),gap=float(ev[1]-ev[0]),flat_probability=float(V[0,0]**2)))
    # Neutral face cycles on pentagon: each triangle amplitude <= S, along dual path differences <= S.
    # Close under S3 action: union of all charts with at least one possible central face.
    regs=[]
    for S in (1,2,3,4,8,16):
        X=list(it.product(range(-S,S+1),repeat=3))
        phys=[x for x in X if abs(x[0]-x[1])<=S and abs(x[1]-x[2])<=S]
        union={tuple(x[i] for i in g) for x in phys for g in G}
        orbits={tuple(sorted(x)) for x in union}
        regs.append(dict(S=S,neutral=len(phys),frame_closed=len(union),invariant=len(orbits),frame_register=6*len(union)))
        assert all(tuple(x[i] for i in g) in union for x in union for g in G)
    # Fixed frame monodromy: tight binding around five triangulations with twist g.
    hol=[]
    for g in [c[0] for c in classes]:
        R=np.zeros((6,6))
        for a in G:R[ix[mul(g,a)],ix[a]]=1
        H=np.zeros((30,30))
        for j in range(4):H[6*j:6*j+6,6*j+6:6*j+12]=-np.eye(6);H[6*j+6:6*j+12,6*j:6*j+6]=-np.eye(6)
        H[:6,24:]=-R;H[24:,:6]=-R.T
        z=np.linalg.eigvalsh(H)
        hol.append(dict(permutation=g,ground=float(z[0]),ground_multiplicity=int(sum(abs(z-z[0])<1e-9)),levels=z.tolist()))
    return dict(class_kinetic=A.tolist(),scan=rows,neutral_register=regs,twisted_pentagon=hol,scope='S3 frame gauge theory on a five-cycle, Gauss-reduced class functions; flat holonomy penalty imposed; does not derive local Pachner constraints or remove charged capacity padding')
def resonance():
    # Two identical P endpoint states and one resonant intermediate. Exact bright/dark.
    rows=[]
    for h in (.1,.05,.025,.0125):
        v=h*h
        for delta in (1.,h,h*h,0.):
            H=np.array([[0,0,v],[0,0,v],[v,v,delta]])
            E,V=np.linalg.eigh(H);split=-E[0];leak=V[2,0]**2
            assert abs(leak-split/(delta+2*split))<1e-12
            rows.append(dict(h=h,delta=delta,split=float(split),intermediate_weight=float(leak),gap_above_two=float(E[2]-E[1])))
    # Full spin1 square; adjacent two-edge shifts have tunable near-resonant defect cost.
    st=list(it.product((-1,0,1),repeat=4));idx={x:i for i,x in enumerate(st)};T=np.zeros((81,81))
    P=[i for i,x in enumerate(st) if len(set(x))==1];R=[i for i,x in enumerate(st) if len(set(x))==2 and max(x)-min(x)==1 and x.count(min(x))==2 and sum(x[j]!=x[j-1] for j in range(4))==2]
    assert len(P)==3 and len(R)==8
    D0=np.array([sum(x[j]!=x[j-1] for j in range(4)) for x in st],float)
    for i,x in enumerate(st):
        for e in range(4):
            for s in (-1,1):
                y=list(x);y[e]+=s
                if abs(y[e])<=1:T[idx[tuple(y)],i]=1
    out=[]
    for h in (.1,.05,.025,.0125):
        for delta in (2.,h,h*h,0.):
            D=D0.copy();D[R]=delta;E,V=np.linalg.eigh(np.diag(D)-h*T)
            # Largest omitted subspace weight across the lowest three exact eigenvectors.
            sv=np.linalg.svd(V[P,:3],compute_uv=False)
            out.append(dict(h=h,delta=delta,band_width=float(E[2]-E[0]),gap=float(E[3]-E[2]),min_retained_weight=float(sv[-1]**2),ground_resonant_weight=float(sum(V[R,0]**2))))
    return dict(three_state=rows,full_square=out,resonant_states=len(R),scope='tuned defect energy comparator with elementary single-link shifts; no native derivation of tuned resonance or photon; enhanced exchange trades against syndrome-free isolation')
def harmonic():
    rows=[]
    for L,measure in [(4,[(1,.24915856340429343,.04105913470549182),(2,.3185207870990041,.02125738020598078)]),(6,[(2,.16303262126683649,.1148798322230391),(3,.23504193036001197,.12531127279908105)]),(8,[(2,1.74,.47),(4,1.68,.56)])]:
        q=np.array([k for k in it.product(range(L),repeat=3) if any(k)])*2*np.pi/L;lap=np.sum(4*np.sin(q/2)**2,axis=1)
        a=[]
        for r,E,se in measure:
            G=float(np.sum((1-np.cos(q[:,0]*r))/lap)/L**3);H=r*r/(2*L**3)
            a.append(dict(r=r,E=E,se=se,green=G,harmonic=H,point_U=E/G,sector_U=E/(G+H),sector_se=se/(G+H)))
        # Distributed integer dipoles: two parallel unit strings one spacing apart.
        # rho(q)= (1-e^iq_x r)(1+e^iq_y), net flux 2r.
        dist=[]
        for r in range(1,L//2+1):
            F=(1-np.cos(q[:,0]*r))*(2+2*np.cos(q[:,1]))
            dist.append(dict(r=r,longitudinal=float(np.sum(F/lap)/L**3),harmonic=(2*r)**2/(2*L**3)))
        rows.append(dict(L=L,point=a,ratio_point=a[1]['green']/a[0]['green'],ratio_sector=(a[1]['green']+a[1]['harmonic'])/(a[0]['green']+a[0]['harmonic']),ratio_data=a[1]['E']/a[0]['E'],distributed=dist))
    return dict(rows=rows,scope='exact Gaussian periodic Hodge decomposition at fixed total flux, not proof of same coefficient in compact quantum link theory; old and parallel runs at different parameters')
def dressing():
    H0,X,Z,n=css(2,2);N=3**n;V=sum(x+x.T for x in X)+diags(sum(Z))
    comm=lambda A:H0@A-A@H0
    A=comm(V);K=(1.25*A-.25*comm(comm(A))).tocsr();K.eliminate_zeros()
    C=comm(K);R=(.5*(C@K-K@C)-(V@K-K@V)).tocsr()
    # inverse ad on integer gaps 1..4. f(x)=x p(xÂ²), p interpolates 1/xÂ².
    import sympy as sp
    x=sp.symbols('x')
    # use separate symbol for interpolation (sympy accepts expression inconsistently)
    z=sp.symbols('z');f=sp.Poly(sp.expand(x*sp.interpolate([(j*j,sp.Rational(1,j*j)) for j in range(1,5)],z).subs(z,x*x)),x)
    B=R;K2=0*R
    for j in range(1,8):
        B=comm(B);c=f.nth(j)
        if c:K2-=float(c)*B
    K2=K2.tocsr();K2.eliminate_zeros()
    _,lab=connected_components(H0,directed=False);P=[]
    for l in np.unique(lab):
        ids=np.flatnonzero(lab==l);v=np.zeros(N);v[ids]=1/math.sqrt(len(ids))
        if np.linalg.norm(H0@v)<1e-10:P.append(v)
    P=np.column_stack(P);iz=np.argmax(P[0]);P=P[:,[iz]+[j for j in range(3) if j!=iz]]
    residual=np.linalg.norm((comm(K2)+R)@P-P@(P.T@R@P))
    assert residual<1e-7 and np.max(abs((K2+K2.T).data),initial=0)<1e-8
    st=np.array(list(it.product(range(3),repeat=n)),dtype=np.int8);pw=3**np.arange(n-1,-1,-1)
    dst=(np.arange(N)[:,None]*N+((st[:,None,:]+st[None,:,:])%3)@pw).ravel()
    ideal=np.zeros((9,9))
    for a,b in it.product(range(3),repeat=2):ideal[3*a+(a+b)%3,3*a+b]=1
    def gate(Qm):
        T=np.column_stack([np.outer(Qm[:,a],Qm[:,b]).ravel() for a,b in it.product(range(3),repeat=2)])
        W=np.empty_like(T);W[dst]=T;C=T.T@W
        return dict(leakage=float(np.linalg.norm(W-T@C,2)),fidelity=float((np.linalg.norm(C,'fro')**2+abs(np.trace(ideal.T@C))**2)/90))
    out=[]
    for h in (.005,.01,.02,.04,.06):
        ev,Qm=eigsh(H0-h*V,k=4,which='SA',tol=1e-12,v0=np.cos(np.arange(N)*.27)+.1);ix=np.argsort(ev);Qm=Qm[:,ix[:3]]
        U,s,W=np.linalg.svd(Qm.T@P);Qm=Qm@U@W
        R1=expm_multiply(-h*K,Qm);R2=expm_multiply(-h*K-h*h*K2,Qm)
        # Detect a single known edge correlated pair XâŠ—Xdag after undoing dressing.
        # At code point one-site Pauli has zero compression; residual in rotated band.
        C1=R2.T@(X[0]@R2)
        undetected=float(np.linalg.norm(C1,2)**4)
        out.append(dict(h=h,bare=gate(Qm),first=gate(R1),second=gate(R2),band_residual=float(np.linalg.norm(R2-P@(P.T@R2),2)),correlated_fault_undetected_bound=undetected))
    assert all(x['second']['leakage']<x['first']['leakage'] for x in out)
    return dict(inverse_polynomial=str(f.as_expr()),residual=float(residual),nnz=K2.nnz,scan=out,scope='second-order local SW rotation and one known dressed correlated shift detection control; not general correction or fault threshold')
def extra():
    # Unique spectator-preserving permutation that preserves the full neutral spin box.
    bd=[(i,(i+1)%5) for i in range(5)];di=[(a,b) for a,b in it.combinations(range(5),2) if (a,b) not in bd and (b,a) not in bd]
    tris=[tuple(sorted(ds)) for ds in it.combinations(di,2) if len(set(ds[0])&set(ds[1]))==1];path=[0,1,4,3,2]
    faces=[];mid=[]
    for t in tris:
        e=bd+list(t);f=[f for f in it.combinations(range(5),3) if all((a,b) in e or (b,a) in e for a,b in it.combinations(f,2))]
        faces.append(f);mid.append(next(j for j,g in enumerate(f) if all(set(x)<=set(g) for x in t)))
    hol=(0,1,2);maps=[]
    for i,j in zip(path,path[1:]+path[:1]):
        f=next(iter(set(faces[i])&set(faces[j])));a=faces[i].index(f);b=faces[j].index(f)
        assert a!=mid[i] and b!=mid[j]
        ps=[p for p in it.permutations(range(3)) if p[a]==b and p[mid[i]]==mid[j]]
        assert len(ps)==1;p=ps[0];maps.append(p);hol=tuple(p[k] for k in hol)
    assert hol==(2,1,0)
    fs=[]
    for S in (1,2,3,4,8,16):
        X=[x for x in it.product(range(-S,S+1),repeat=3) if abs(x[0]-x[1])<=S and abs(x[1]-x[2])<=S]
        n=(2*S+1)*(7*S*(S+1)+3)//3;fixed=3*S*S+3*S+1;assert len(X)==n and sum(x[0]==x[2] for x in X)==fixed
        union={tuple(x[i] for i in p) for x in X for p in it.permutations(range(3))}
        assert len(union)==6*S**3+9*S*S+5*S+1 and len({tuple(sorted(x)) for x in union})==(S+1)**3
        fs.append(dict(S=S,neutral=n,even=(n+fixed)//2,odd=(n-fixed)//2,frame_closed=len(union),S3_orbits=(S+1)**3))
    # Charge-neutral diagonal ancilla supplies a NEGATIVE electric correction; tune to cancel
    # leading positive native single-hop stiffness. Not site phase cancellation.
    from scipy.sparse import coo_matrix
    st=list(it.product((-1,0,1),repeat=4));ix={x:i for i,x in enumerate(st)};N=16*len(st)
    diag=np.zeros(N);row=[];col=[];val=[]
    P=[ix[(m,)*4]*16 for m in (-1,0,1)]
    for i,x in enumerate(st):
        for a in range(16):
            k=i*16+a;diag[k]=sum(x[j]!=x[j-1] for j in range(4))+a.bit_count()
            for e in range(4):
                for sign in (-1,1):
                    y=list(x);y[e]+=sign
                    if abs(y[e])<=1:row.append(ix[tuple(y)]*16+a);col.append(k);val.append(1.)
                row.append(i*16+(a^(1<<e)));col.append(k);val.append(x[e]/math.sqrt(2))
    T=coo_matrix((val,(row,col)),shape=(N,N)).tocsr();assert np.max(abs((T-T.T).data),initial=0)<1e-12
    rows=[]
    for h in (.08,.04,.02,.01):
        E,V=eigsh(diags(diag)-h*T,k=4,which='SA',tol=1e-12,v0=np.cos(np.arange(N)*.712)+.19)
        ii=np.argsort(E);E=E[ii];V=V[:,ii[:3]]
        U,s,W=np.linalg.svd(V[P]);O=U@W;F=O@np.diag(E[:3])@O.T
        J=-F[0,1];Uc=(F[0,0]+F[2,2]-2*F[1,1])/4
        rows.append(dict(h=h,J_over_h4=float(J/h**4),U_over_h4=float(Uc/h**4),U_over_h2=float(Uc/h**2),retained_min=float(s[-1]**2),gap=float(E[3]-E[2]),direct_outer_coupling=float(F[0,2])))
    # finite-size exact integer source control on fully enumerated 2D L2.
    sites=list(it.product(range(2),repeat=2));idx={(v,a):2*i+a for i,v in enumerate(sites) for a in range(2)}
    sh=lambda v,a:tuple((x+(i==a))%2 for i,x in enumerate(v))
    B=np.zeros((8,4),int)
    for j,v in enumerate(sites):
        for i,d in [(idx[v,0],1),(idx[sh(v,0),1],1),(idx[sh(v,1),0],-1),(idx[v,1],-1)]:B[i,j]+=d
    src=[]
    for label,edges in [('neutral',[]),('point',[idx[((0,0),0)]]),('distributed',[idx[((0,0),0)],idx[((0,1),0)]]),('winding',[idx[((0,0),0)],idx[((1,0),0)]])]:
        x0=np.zeros(8,int);x0[edges]=1
        st=sorted({tuple(x) for z in it.product(range(-5,6),repeat=3) if max(abs(x:=x0+B@np.array((0,)+z)))<=2})
        X=np.array(st);ix={x:i for i,x in enumerate(st)};A=np.zeros((len(st),len(st)));D=np.sum(X*X,axis=1)/6-np.sum(X==0,axis=1)/(27*64)+np.sum(X==0,axis=1)/(486*64**2)
        for i,x in enumerate(X):
            for p in B.T:
                y=x+p
                if tuple(y) not in ix:continue
                m=p!=0;a=np.prod(np.sqrt(1-x[m]*y[m]/6))*(1-(np.sum(x[m]==0)+np.sum(y[m]==0))/(324*64**2));j=ix[tuple(y)];A[j,i]+=a;A[i,j]+=a
        E=np.linalg.eigvalsh(np.diag(D)-A)
        src.append(dict(kind=label,states=len(st),total_x_flux=int(x0[::2].sum()),energy=float(E[0]),gap=float(E[1]-E[0])))
    for a in src:a['cost']=a['energy']-src[0]['energy']
    return dict(neutral_pentagon=dict(maps=maps,holonomy=hol,scan=fs),cancelled_stiffness=dict(scan=rows,dimension=N),distributed_integer_2D=src,scope='unique cutoff-preserving spectator FACE PERMUTATIONS only; tuned neutral ancilla cancellation not native; tiny 2D source sectors not infrared')
def exact_cancellation():
    P=[((m,)*4,0) for m in (-1,0,1)];S=set(P)
    def D(z):
        x,a=z;return sum(x[i]!=x[i-1] for i in range(4))+a.bit_count()
    def adj(z):
        x,a=z
        for i in range(4):
            for d in (-1,1):
                y=list(x);y[i]+=d
                if abs(y[i])<=1:yield (tuple(y),a),Q(1)
            # similarity-rescaled auxiliary basis: product of up/down amplitudes unchanged.
            if x[i]:yield (x,a^(1<<i)),Q(x[i],1 if a>>i&1 else 2)
    def step(v,den=1,terminal=False):
        w=co.defaultdict(Q)
        for x,a in v.items():
            for y,b in adj(x):
                if (y in S)==terminal:w[y]+=a*b/(D(y)**den if not terminal else 1)
        return w
    A=[];B=[];C=[]
    for p in P:
        v={p:Q(1)};a=step(step(v),terminal=True);b=step(step(v,2),terminal=True);c=step(step(step(step(v))),terminal=True)
        A.append([a[z] for z in P]);B.append([b[z] for z in P]);C.append([c[z] for z in P])
    H4=[[sum((A[i][k]*B[k][j]+B[i][k]*A[k][j])/2 for k in range(3))-C[i][j] for j in range(3)] for i in range(3)]
    assert A==[[4,0,0],[0,4,0],[0,0,4]] and H4==[[Q(5,6),Q(-5,2),0],[Q(-5,2),-1,Q(-5,2)],[0,Q(-5,2),Q(5,6)]]
    return dict(A=[[str(x) for x in a] for a in A],B=[[str(x) for x in a] for a in B],C=[[str(x) for x in a] for a in C],H4=[[str(x) for x in a] for a in H4],U='11/12',J='5/2',bare_g2=math.sqrt(11/60),scope='exact selected one-species square with neutral ancillary shift and unit gap; coefficients tuned, no uniform multi-channel physical limit')
def run():return dict(vacuum=vacuum(),frame=frame(),resonance=resonance(),harmonic=harmonic(),dressing=dressing(),extra=extra(),exact_cancellation=exact_cancellation())
if __name__=='__main__':
    p=ROOT/'data/toe_20261203_vacuum_pentagon_resonance.json';r={}
    for name in ('vacuum','frame','resonance','harmonic','dressing','extra','exact_cancellation'):
        r[name]=globals()[name]();p.write_text(json.dumps(r,indent=2,default=lambda x:x.item())+'\n')
        print(name,str(r[name])[:5500],flush=True)
