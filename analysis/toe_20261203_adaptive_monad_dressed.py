"""Explicit equivariant monad Yukawa certificate, adaptive charge registers, mediated native paths,
local dressed CSS SUM, and infrared controls."""
import itertools as it, collections as co, math, json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.sparse import diags,eye
from scipy.sparse.linalg import eigsh,expm_multiply
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from toe_20261203_dynamical_lift_extensions import css
from numba import njit
ROOT=Path(__file__).resolve().parents[1]
def comps(d,n):
    if n==1:return [(d,)]
    return [(i,)+x for i in range(d+1) for x in comps(d-i,n-1)]
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def unit(n,i):return tuple(int(i==j) for j in range(n))
def echelon(rows,n,p=101):
    A=np.array(rows,dtype=np.int64).reshape(-1,n)%p;r=0;pv=[]
    for j in range(n):
        ids=np.flatnonzero(A[r:,j])
        if not len(ids):continue
        k=r+int(ids[0]);A[[r,k]]=A[[k,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        A[r+1:]=(A[r+1:]-A[r+1:,j,None]*A[r,None,:])%p
        pv.append(j);r+=1
        if r==len(A):break
    return A[:r],pv
def rem(v,A,pv,p=101):
    v=v.copy()%p
    for a,j in zip(A,pv):v=(v-v[j]*a)%p
    return v
def monad():
    # Fermat quintic and free diagonal Z5. Character conventions include fiber twists.
    B=[0,1,2,3,4,3];C=[0,1,2];p=101
    rng=np.random.default_rng(314159);coef=rng.integers(1,p,(3,6))
    F=[[((b-c)%5,int(coef[i,j])) for j,b in enumerate(B)] for i,c in enumerate(C)]
    assert (sum(B)-sum(C))%5==0
    minors=[]
    for js in it.combinations(range(6),3):
        pol=co.Counter()
        for perm in it.permutations(range(3)):
            es=[0]*5;a=(-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))
            for i,j in enumerate(perm):
                k,c=F[i][js[j]];es[k]+=1;a*=c
            pol[tuple(es)]+=a
        minors.append(dict(pol))
    fermat={tuple(5*x for x in unit(5,j)):1 for j in range(5)}
    cert=[]
    for d in (6,7,8):
        basis=comps(d,5);idx={x:i for i,x in enumerate(basis)};rows=[]
        for pol,degree in [(f,3) for f in minors]+[(fermat,5)]:
            for x in comps(d-degree,5):
                v=np.zeros(len(basis),int)
                for y,c in pol.items():v[idx[add(x,y)]]+=c
                rows.append(v)
        A,pv=echelon(rows,len(basis));cert.append([d,len(basis),len(pv)])
        if len(pv)==len(basis):break
    assert len(pv)==len(basis)
    wt=lambda x:sum(i*a for i,a in enumerate(x))
    chars=[];family=None;families=[]
    for ch in range(5):
        target=[(x,unit(3,i)) for i,c in enumerate(C) for x in comps(2,5) if (wt(x)+c)%5==ch]
        idx={x:i for i,x in enumerate(target)};rows=[]
        for j,b in enumerate(B):
            for k in range(5):
                if (b+k)%5!=ch:continue
                v=np.zeros(len(target),int)
                for i in range(3):
                    l,c=F[i][j];v[idx[add(unit(5,k),unit(5,l)),unit(3,i)]]=c
                rows.append(v)
        A,pv=echelon(rows,len(target));assert len(pv)==6 and len(target)==9
        chars.append(dict(character=ch,source=6,target=9,rank=6))
        families.append([target[j] for j in range(9) if j not in pv])
        if ch==0:family=families[-1]
    # invariant degree-(6,3) polynomials, relations f_j times degree-(5,2), plus Fermat.
    tar=[(x,y) for x in comps(6,5) for y in comps(3,3) if (wt(x)+wt(y))%5==0]
    idx={x:i for i,x in enumerate(tar)};rows=[]
    for j,b in enumerate(B):
        for x in comps(5,5):
            for y in comps(2,3):
                if (wt(x)+wt(y)+b)%5:continue
                v=np.zeros(len(tar),int)
                for i in range(3):
                    l,c=F[i][j];v[idx[add(x,unit(5,l)),add(y,unit(3,i))]]+=c
                rows.append(v)
    for x in comps(1,5):
        for y in comps(3,3):
            if (wt(x)+wt(y))%5:continue
            v=np.zeros(len(tar),int)
            for z,c in fermat.items():v[idx[add(x,z),y]]+=c
            rows.append(v)
    A,pv=echelon(rows,len(tar));free=[j for j in range(len(tar)) if j not in pv]
    assert len(free)==1
    Y=np.zeros((3,3,3),int)
    for i,j,k in it.product(range(3),repeat=3):
        x=add(add(family[i][0],family[j][0]),family[k][0]);y=add(add(family[i][1],family[j][1]),family[k][1])
        v=np.zeros(len(tar),int);v[idx[x,y]]=1;Y[i,j,k]=rem(v,A,pv)[free[0]]
    candidates=[]
    for h in it.product(range(5),repeat=3):
        M=np.tensordot(h,Y,axes=1)%p;rank=len(echelon(M,3)[1])
        if rank==3:candidates.append((h,M.tolist()))
    assert candidates
    mixed=[]
    for a,b,c in it.combinations_with_replacement(range(5),3):
        if (a+b+c)%5:continue
        YY=np.zeros((3,3,3),int)
        for i,j,k in it.product(range(3),repeat=3):
            u,v,w=families[a][i],families[b][j],families[c][k]
            x=add(add(u[0],v[0]),w[0]);y=add(add(u[1],v[1]),w[1])
            z=np.zeros(len(tar),int);z[idx[x,y]]=1;YY[i,j,k]=rem(z,A,pv)[free[0]]
        ranks=[len(echelon(np.tensordot(h,YY,axes=(0,2)),3)[1]) for h in it.product(range(3),repeat=3)]
        mixed.append(dict(chars=[a,b,c],tensor=YY.tolist(),max_rank=max(ranks)))
    assert all(x['max_rank']==3 for x in mixed)
    return dict(mixed_character_cubics=mixed,all_family_representatives=families,prime=p,Bchars=B,Cchars=C,coefficients=coef.tolist(),map=F,rank_drop_Macaulay=cert,cohomology_characters=chars,family_representatives=family,cubic_target=len(tar),relations=len(rows),relation_rank=len(pv),normalization_monomial=tar[free[0]],Y=Y.tolist(),full_rank_higgs=candidates[0],full_rank_count=len(candidates),cover_index=-15,quotient_index=-3,c2_coefficient=3,c2_remainder=7,scope='explicit characteristic-zero lift certified by modular nonzero minors; known monad topology, not a realistic low-energy SM, numerical Yukawa normalization or native derivation')

def registers():
    n=5;bd=[(i,(i+1)%n) for i in range(n)];di=[(a,b) for a,b in it.combinations(range(n),2) if (a,b) not in bd and (b,a) not in bd]
    # pentagon triangulations: two noncrossing diagonals sharing endpoint
    tris=[tuple(sorted(ds)) for ds in it.combinations(di,2) if len(set(ds[0])&set(ds[1]))==1]
    assert len(tris)==5
    adj={i:[j for j in range(5) if len(set(tris[i])&set(tris[j]))==1] for i in range(5)}
    path=[0,adj[0][0]]
    while len(path)<5:path.append(next(j for j in adj[path[-1]] if j not in path))
    assert path[0] in adj[path[-1]]
    def mats(ds):
        es=bd+list(ds);D=np.zeros((5,7),int)
        for j,(a,b) in enumerate(es):D[a,j]=-1;D[b,j]=1
        fs=[f for f in it.combinations(range(5),3) if all((a,b) in es or (b,a) in es for a,b in [(f[0],f[1]),(f[1],f[2]),(f[2],f[0])])]
        C=np.zeros((7,3),int)
        for j,(a,b,c) in enumerate(fs):
            for e in [(a,b),(b,c),(c,a)]:
                if e in es:C[es.index(e),j]=1
                else:C[es.index(e[::-1]),j]=-1
        # chart [boundary spanning tree, three oriented face cycles] unimodular
        M=np.column_stack([np.eye(7,dtype=int)[:,:4],C]);I=np.rint(np.linalg.inv(M)).astype(int)
        assert np.array_equal(M@I,np.eye(7)) and not np.any(D@C)
        return D,C,M,I,fs
    ms=[mats(t) for t in tris];scan=[]
    for S in (1,2,3):
        X=np.array(list(it.product(range(-S,S+1),repeat=7)),dtype=np.int16)
        ds=[];neutral=[];charts=[]
        for D,C,M,I,fs in ms:
            q=X@D.T;d=co.Counter(map(tuple,q));ds.append(d);neutral.append(d[(0,)*5])
            if S<=2:charts.append(set(map(tuple,X@I.T)))
        keys=set().union(*(d.keys() for d in ds));mins=sum(max(d[k] for d in ds) for k in keys)
        # capacity for one common rank-per-charge register, chart union is stronger natural coordinate requirement
        row=dict(S=S,physical=len(X),minimal_capacity=mins,padding=mins-len(X),charge_sectors=len(keys),neutral=neutral,max_sector=max(max(d.values()) for d in ds))
        if S<=2:
            U=set.union(*charts);row['common_chart_capacity']=len(U)
            # Each chart consists of exact integer coordinates; direct transport around pentagon closes identically.
            for i,j in zip(path,path[1:]+path[:1]):
                assert np.array_equal(ms[j][0]@ms[j][2]@ms[i][3],ms[i][0])
            row['common_chart_union_is_reversible']=True
        scan.append(row)
    # Genuine local face-label choices preserve shared spectator, but pentagon can permute faces.
    choices=[]
    for i,j in zip(path,path[1:]+path[:1]):
        fi=ms[i][4];fj=ms[j][4];shared=set(fi)&set(fj);assert len(shared)==1
        f=next(iter(shared));ii=fi.index(f);jj=fj.index(f)
        ps=[]
        for p in it.permutations(range(3)):
            if p[ii]!=jj:continue
            R=np.eye(3,dtype=int)[:,p];T=ms[j][2]@np.block([[np.eye(4,dtype=int),np.zeros((4,3),int)],[np.zeros((3,4),int),R]])@ms[i][3]
            assert np.array_equal(ms[j][0]@T,ms[i][0])
            ps.append(T)
        choices.append(ps)
    cnt=co.Counter()
    for bs in it.product(range(2),repeat=5):
        P=np.eye(7,dtype=int)
        for a,b in enumerate(bs):P=choices[a][b]@P
        R=ms[path[0]][3]@P@ms[path[0]][2];cnt[str(R[4:,4:].tolist())]+=1
    return dict(triangulations=tris,pentagon=path,scan=scan,local_face_transport_holonomies=dict(cnt),scope='polygon with fixed external charge and boundary spanning-tree chart; minimal arbitrary padding vs common chart union; flat chart transport prescribed, not dynamical Pachner constraint closure')

def paths():
    # Native SA weights, one oriented auxiliary per adjacent path. A forward edge first toggles
    # its path ancilla 0->1, second toggles 1->0. Backward is reverse.
    old=json.loads((ROOT/'data/toe_20261203_native_loops_curved_memory.json').read_text(encoding='utf-8-sig'))
    vs=np.count_nonzero(old['native']['SA'],axis=0)
    def coeff(v,gap):
        z=Q(0)
        # Four forward shifts must be covered by complementary pairs, in two possible tilings.
        for start in (0,1):
            pairs=[(start,(start+1)%4),((start+2)%4,(start+3)%4)]
            for p in it.permutations(range(4)):
                if any(p.index(a)>p.index(b) for a,b in pairs):continue
                flux=[0]*4;a=[0,0];den=Q(1)
                for e in p[:-1]:
                    flux[e]+=1
                    for j,(u,w) in enumerate(pairs):
                        if e in (u,w):a[j]^=1
                    d=v*sum(flux[i]!=flux[i-1] for i in range(4))+gap*sum(a)
                    den*=d
                z+=1/den
        return z
    rows=[]
    for gap in (Q(1,10),Q(1),Q(10),Q(100)):
        b=sum(coeff(int(v),gap) for v in vs)
        # Each edge can excite two neighboring oriented mediator choices, one per hopping sign.
        # electric quadratic coefficient at S=1 U=h² sum_i 2/(2v+gap).
        a=sum(Q(2)/(2*int(v)+gap) for v in vs)
        rows.append(dict(aux_gap=str(gap),electric_coeff=str(a),magnetic_coeff=str(b),g2_times_h=math.sqrt(float(a/(2*b)))))
    # Exact one-species 81 flux x16 ancillary states; selected directed paths check at small h.
    st=list(it.product(range(-1,2),repeat=4));ix={x:i for i,x in enumerate(st)};N=len(st)*16
    D=np.zeros(N);rows_i=[];cols=[];vals=[]
    for i,x in enumerate(st):
        for a in range(16):
            k=i*16+a;D[k]=sum(x[j]!=x[j-1] for j in range(4))+a.bit_count()
            for e in range(4):
                for j in (e,(e-1)%4):
                    # e=j first forward if bit0; e=j+1 second forward if bit1
                    sign=1 if bool(a>>j&1)==(e!=j) else -1
                    y=list(x);y[e]+=sign
                    if abs(y[e])<=1:
                        rows_i.append(ix[tuple(y)]*16+(a^(1<<j)));cols.append(k);vals.append(1.)
    from scipy.sparse import coo_matrix
    from scipy.sparse.linalg import spsolve
    T=coo_matrix((vals,(rows_i,cols)),shape=(N,N)).tocsr();assert not (T-T.T).nnz
    P=np.flatnonzero(D==0);R=np.flatnonzero(D>0);assert len(P)==3
    check=[]
    for h in (.04,.02,.01):
        H=diags(D)-h*T;B=H[R,:][:,P].toarray();F=-B.T@spsolve(H[R,:][:,R],B)
        check.append(dict(h=h,loop=float(-F[1,2]/h**4),electric=float((F[2,2]-F[1,1])/h**2)))
    assert abs(check[-1]['loop']-float(coeff(1,Q(1))))<.01
    assert abs(check[-1]['electric']-4/3)<.01
    return dict(native_sites=len(vs),scan=rows,exact_dimension=N,one_species_loop=str(coeff(1,Q(1))),exact_scan=check,scope='explicit oriented neutral auxiliary realization of path operator with native same-site shifts; underlying magnetic order remains fourth; other cross-channel terms not counted')

def dressed():
    H0,X,Z,n=css(2,2);N=3**n;V=sum(x+x.T for x in X)+diags(sum(Z))
    # For one-edge shifts/clock, syndrome-energy difference only 0, +/-1, +/-2.
    # f(ad_H0)V, f(x)=5x/4-x³/4, local inverse commutator.
    comm=lambda A:H0@A-A@H0
    A=comm(V);K=(1.25*A-.25*comm(comm(A))).tocsr();K.eliminate_zeros()
    assert np.max(abs((K+K.T).data),initial=0)<1e-10
    _,lab=connected_components(H0,directed=False);P=[]
    for l in np.unique(lab):
        ids=np.flatnonzero(lab==l);v=np.zeros(N);v[ids]=1/math.sqrt(len(ids))
        if np.linalg.norm(H0@v)<1e-10:P.append(v)
    P=np.column_stack(P);iz=np.argmax(P[0]);P=P[:,[iz]+[j for j in range(3) if j!=iz]]
    assert np.linalg.norm(H0@K@P-(V@P-P@(P.T@V@P)))<1e-10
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
        ev,Qm=eigsh(H0-h*V,k=4,which='SA',tol=1e-12,v0=np.cos(np.arange(N)*.27)+.1)
        ix=np.argsort(ev);Qm=Qm[:,ix[:3]]
        U,s,W=np.linalg.svd(Qm.T@P);Qm=Qm@U@W
        bare=gate(Qm);rot=expm_multiply(-h*K,Qm);dress=gate(rot)
        out.append(dict(h=h,bare=bare,dressed=dress,band_gap=float(ev[ix[3]]-ev[ix[2]]),subspace_residual=float(np.linalg.norm(rot-P@(P.T@rot),2))))
    assert all(x['dressed']['leakage']<x['bare']['leakage'] for x in out)
    return dict(generator_nnz=K.nnz,physical_dimension=N*N,scan=out,scope='first-order local spectral-flow generator; exponentiated dressing exact for that generator, not all-orders locality or fault tolerance')

def gaussian():
    # exact noncompact harmonic lattice, smeared charge form factors; independent E/B spectra and static stiffness
    U=Q(1,3);J=Q(1);g=math.sqrt(float(U/(2*J)));c=math.sqrt(float(2*U*J));out=[]
    for L in (4,6,8,12):
        modes=[k for k in it.product(range(L),repeat=3) if any(k)]
        q=np.array(modes)*2*np.pi/L;k2=np.sum(4*np.sin(q/2)**2,axis=1);w=c*np.sqrt(k2)
        d=[]
        for width in (0,.5,1.):
            rho=np.exp(-width*width*k2/2)
            e=[float(U)*np.sum((1-np.cos(q[:,0]*r))*rho**2/k2)/L**3 for r in range(1,L//2+1)]
            G=[x/float(U) for x in e]
            d.append(dict(width=width,energies=e,green=G))
        k=2*math.sin(math.pi/L);omega=c*k;SE=k/(2*g);SB=g*k/2
        out.append(dict(L=L,k=k,omega=omega,electric_S=SE,magnetic_S=SB,electric_m1=omega*SE,magnetic_m1=omega*SB,static=d))
    return dict(U=float(U),J=float(J),g2=g,c=c,scan=out,scope='Gaussian noncompact calibration, not evidence that native spin-link system is Gaussian')

def wilson():
    roots=[]
    for i,j in it.combinations(range(8),2):
        for a,b in it.product((-2,2),repeat=2):
            x=[0]*8;x[i]=a;x[j]=b;roots.append(tuple(x))
    roots += [s for s in it.product((-1,1),repeat=8) if s.count(-1)%2==0]
    r=np.array(roots);e=r[(r[:,0]==r[:,1])&(r[:,1]==r[:,2])]
    pos=[tuple(x) for x in e if next(z for z in x if z)>0];P=set(pos)
    S=np.array([x for x in pos if not any(tuple(np.array(x)-y) in P for y in pos)])
    w=r[(r[:,0]==r[:,1])&((r[:,1]-r[:,2])==2)]
    C=S@S.T//4;E=e@S.T//4;W=w@S.T//4
    assert len(S)==6 and len(e)==72 and len(w)==27
    seen=set();rows=[]
    for k in it.product(range(5),repeat=6):
        if k in seen:continue
        orb={k};todo=[k]
        for x in todo:
            v=np.array(x);z=C@v
            for i in range(6):
                u=v.copy();u[i]=(u[i]-z[i])%5;u=tuple(u)
                if u not in orb:orb.add(u);todo.append(u)
        seen|=orb
        er=e[(E@k)%5==0];rank=int(np.linalg.matrix_rank(er)) if len(er) else 0
        wt=np.bincount(W@k%5,minlength=5)
        rows.append(dict(cocharacter=k,orbit=len(orb),roots=len(er),semisimple_rank=rank,weight_characters=wt.tolist()))
    assert len(rows)==26 and sum(x['orbit'] for x in rows)==5**6
    return dict(orbits=rows,scope='E6 simply connected coroot-lattice order-dividing-five elements, rank-preserving Wilson centralizers; equal bundle character multiplicities do not remove exotic components')
def run():return dict(monad=monad(),registers=registers(),paths=paths(),dressed=dressed(),gaussian=gaussian(),wilson=wilson())
if __name__=='__main__':print(json.dumps(run(),indent=2,default=lambda x:x.item()))
