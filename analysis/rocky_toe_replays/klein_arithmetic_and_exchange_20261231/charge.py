"""Full-glue Pascal multiplicities and positive port-energy spacetime clocks."""
import itertools, math, json
from functools import lru_cache
import numpy as np
from scipy.linalg import eigh, expm
from scipy.sparse import coo_matrix, kron, eye, diags, csr_matrix
from scipy.sparse.linalg import expm_multiply

def partitions(n,d,m=None):
    if d==0:
        if n==0:yield ()
        return
    if m is None:m=n
    for x in range(min(n,m),-1,-1):
        for q in partitions(n-x,d-1,x):yield (x,)+q

@lru_cache(None)
def specht(lam):
    n=sum(lam);prod=1
    for i,row in enumerate(lam):
        for j in range(row):
            prod*=row-j+sum(x>j for x in lam[i+1:])
    return math.factorial(n)//prod

@lru_cache(None)
def weyl(lam):
    num=den=1
    for i in range(len(lam)):
        for j in range(i+1,len(lam)):
            num*=lam[i]-lam[j]+j-i; den*=j-i
    return num//den

def capacities():
    out=[]
    for n in (3,4,7,12,20,40,80):
        vals=[]; total=0; sectors=0
        for k in range(n+1):
            arows=[(specht(a),weyl(a),a) for a in partitions(k,3)]
            brows=[(specht(b),weyl(b),b) for b in partitions(n-k,2)]
            assert sum(f*d for f,d,a in arows)==3**k
            assert sum(f*d for f,d,b in brows)==2**(n-k)
            total+=math.comb(n,k)*sum(f*d for f,d,a in arows)*sum(f*d for f,d,b in brows)
            sectors+=len(arows)*len(brows)
            fa,da,a=max(arows); fb,db,b=max(brows)
            vals.append((math.comb(n,k)*fa*fb,da*db,k,a,b))
        assert total==5**n
        m,d,k,a,b=max(vals)
        out.append(dict(n=n,max_multiplicity=m,irrep_dimension=d,color_count=k,color_partition=a,weak_partition=b,
                        protected_qubits=math.log2(m),overhead=n*math.log2(5)-math.log2(m),sectors=sectors))
    return out

def full_glue():
    # 3 cells, two colors in antisymmetric pair, one weak. 3 multiplicity slots x 6 gauge dimensions.
    D=5**3
    B=np.zeros((D,18))
    idx=lambda x: np.ravel_multi_index(tuple(x),(5,5,5))
    for j in range(3):
        c=[i for i in range(3) if i!=j]
        for ai,(a,b) in enumerate(itertools.combinations(range(3),2)):
            for u in range(2):
                p=[0]*3;p[c[0]]=a;p[c[1]]=b;p[j]=3+u
                q=p.copy();q[c[0]],q[c[1]]=q[c[1]],q[c[0]]
                B[idx(p),6*j+2*ai+u]=1/np.sqrt(2)
                B[idx(q),6*j+2*ai+u]=-1/np.sqrt(2)
    assert np.max(abs(B.T@B-np.eye(18)))<1e-14
    def swap(a,b):
        x=np.arange(D).reshape((5,)*3); return np.eye(D)[x.swapaxes(a,b).ravel()]
    p=[B.T@swap(a,b)@B for a,b in ((0,1),(1,2))]
    S=[x.reshape(3,6,3,6)[:,0,:,0] for x in p]
    assert max(np.max(abs(x-np.kron(s,np.eye(6)))) for x,s in zip(p,S))<1e-14
    ev,Q=eigh(S[0]+S[1]+S[0]@S[1]@S[0]); # class sum -3 sign, 0 standard
    W=Q[:,1:]
    u,v=[W.T@s@W for s in S]
    assert np.max(abs(u@v+v@u+np.eye(2)))<1e-14
    E=B@np.kron(W,np.eye(6))
    rng=np.random.default_rng(4);maxr=0
    def haar(d):
        z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));q,r=np.linalg.qr(z)
        return q*np.diag(r)/abs(np.diag(r))
    for _ in range(20):
        A=haar(3);C=haar(2);A=A*np.linalg.det(A)**(-1/3);C=C*np.linalg.det(C)**(-1/2)
        z=np.exp(1j*rng.uniform(-np.pi,np.pi))
        M=np.zeros((5,5),complex);M[:3,:3]=z**-2*A;M[3:,3:]=z**3*C
        R=np.kron(np.kron(M,M),M)@E
        Q2=E.conj().T@R;Q6=Q2[:6,:6]
        maxr=max(maxr,np.max(abs(R-E@np.kron(np.eye(2),Q6))))
    assert maxr<1e-13
    return u,v,dict(physical_dimension=D,isometry_rank=E.shape[1],full_multiplicity=3,
        standard_logical_dimension=2,gauge_dimension=6,glue_checks=20,glue_residual=maxr,
        swap_anticommutator_residual=float(np.max(abs(u@v+v@u+np.eye(2)))),
        clock_charge=-1) # 2*(-2)+3=-1

def unregulated(u,v):
    x=np.array([[0.,1.],[1.,0.]])
    H=np.kron(np.kron(x,np.eye(2)),u)+np.kron(np.kron(np.eye(2),x),v)
    err=0.
    for t in np.linspace(0,6,61):
        M=expm(-1j*t*H)[6:8,:2]
        want=(np.cos(t)-np.cos(np.sqrt(3)*t))/2*np.eye(2)
        err=max(err,np.max(abs(M-want)))
    assert err<1e-13
    return dict(conditional_scalar_identity_residual=float(err),desired_gate_fidelity=float(abs(np.trace(v@u)/2)**2))

def grid(r,c):
    n=r*c;edges=[]
    for a in range(r):
        for b in range(c):
            i=a*c+b
            if a+1<r:edges.append((i,i+c))
            if b+1<c:edges.append((i,i+1))
    return n,edges

def ideal_graph(r,c):
    n,ed=grid(r,c)
    legal=[x for x in range(1<<n) if all(((x>>a)&1)>=((x>>b)&1) for a,b in ed)]
    assert len(legal)==math.comb(r+c,r)
    # order-ideal heights h_0 >= ... >= h_(r-1) -> particles at h_(r-1-j)+j.
    def particle(x):
        h=[sum((x>>(a*c+b))&1 for b in range(c)) for a in range(r)]
        return tuple(h[r-1-j]+j for j in range(r))
    mapped={x:particle(x) for x in legal}
    assert len(set(mapped.values()))==len(legal)
    checks=0
    for x in legal:
        yset={mapped[y] for i in range(n) if (y:=x^(1<<i)) in mapped}
        alt=set()
        p=mapped[x]
        for i,j in itertools.product(range(r),(-1,1)):
            q=list(p);q[i]+=j
            if 0<=q[i]<r+c and len(set(q))==r:alt.add(tuple(sorted(q)))
        assert alt==yset;checks+=len(alt)
    return legal,mapped,checks

def clock_erasure(r,c):
    n,ed=grid(r,c);legal,mp,checks=ideal_graph(r,c)
    def record(x):
        v=tuple((x>>i)&1 for i in range(n))
        return v+tuple(v[a]-v[b] for a,b in ed)
    rec=[record(x) for x in legal]
    sl=[z[n:] for z in rec]
    assert len(set(sl))==len(legal)-1 and sl[0]==sl[-1]
    dmin=n+len(ed); pairs=0
    for i,j in itertools.combinations(range(len(rec)),2):
        x,y=legal[i],legal[j];S=x^y
        size=S.bit_count()
        bdry=sum(((S>>a)&1)!=((S>>b)&1) for a,b in ed)
        dist=sum(a!=b for a,b in zip(rec[i],rec[j]))
        assert dist==size+bdry
        dmin=min(dmin,dist);pairs+=1
    # Any anchor plus spanning tree slack recovers all bits by telescoping.
    parent=list(range(n));tree=[]
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    for e,(a,b) in enumerate(ed):
        ra,rb=find(a),find(b)
        if ra!=rb:parent[ra]=rb;tree.append(n+e)
    assert len(tree)==n-1
    for anchor in range(n):
        assert len(set(tuple(z[i] for i in [anchor]+tree) for z in rec))==len(legal)
    # Location of a single flipped record bit is identified by the full
    # local syndrome's support whenever every graph vertex has degree >=2.
    sigs={}
    if r>=2 and c>=2:
        for i in range(n):
            sigs[tuple(e for e,(a,b) in enumerate(ed) if i in (a,b))]=i
        for e in range(len(ed)):sigs[(e,)]=n+e
        assert len(sigs)==n+len(ed)
        sch=0
        for z in rec:
            for i in range(n+len(ed)):
                y=list(z);y[i]^=1
                bad=tuple(e for e,(a,b) in enumerate(ed) if y[a]-y[b]-y[n+e])
                assert sigs[bad]==i
                y[sigs[bad]]^=1;assert tuple(y)==z
                sch+=1
    else: sch=0
    return dict(single_fault_syndrome_checks=sch,minimum_classical_record_distance=dmin,record_pair_checks=pairs,
                distinct_slack_only_records=len(set(sl)),anchor_tree_tests=n,
                correctable_flagged_erasures=dmin-1)

def port_clock(r,c,u,v,K,eps=.25):
    n,ed=grid(r,c);m=len(ed);D=2**(n+m)
    states=np.arange(D,dtype=np.int64)
    x=((states[:,None]>>np.arange(n))&1)
    sl=((states[:,None]>>np.arange(n,n+m))&1)
    G=np.stack([x[:,a]-x[:,b]-sl[:,e] for e,(a,b) in enumerate(ed)],axis=1)
    # Verify exact microscopic 4-port star balance for each edge, incl frozen 0.
    err=0
    for e,(a,b) in enumerate(ed):
        y=np.stack([x[:,a],1-x[:,b],1-sl[:,e],np.zeros(D)],axis=1)-.5
        pair=sum(y[:,i]*y[:,j] for i,j in itertools.combinations(range(4),2))+.5
        err=max(err,np.max(abs(pair-.5*G[:,e]**2)))
    assert err==0
    P=np.all(G==0,axis=1);legal,mp,checks=ideal_graph(r,c)
    ids=np.where(P)[0];assert len(ids)==len(legal)
    states_by_events={int(s%(1<<n)):int(s) for s in ids}
    assert set(states_by_events)==set(legal)
    H=diags(K*np.repeat(np.sum(G**2,axis=1),2)).tocsr().astype(complex)
    gates=[u]*(n-1)+[v]
    for i,U in enumerate(gates):
        mask=(1<<i)
        for e,(a,b) in enumerate(ed):
            if i in (a,b):mask|=(1<<(n+e))
        good=coo_matrix((np.ones(D),(states,states^mask)),shape=(D,D)).tocsr()
        bad=coo_matrix((np.ones(D),(states,states^(1<<i))),shape=(D,D)).tocsr()
        H+=kron(good+eps*bad,csr_matrix(U),format='csr')
    # Verify logical history flattening in the entire zero-penalty manifold,
    # gate product u at all but final comparable corner.
    Uhist={}
    for eventmask in legal:
        j=eventmask.bit_count()
        Uhist[eventmask]=np.linalg.matrix_power(u,j) if j<n else v@np.linalg.matrix_power(u,n-1)
    rm=0;A=np.zeros((len(legal),len(legal)))
    for i,e1 in enumerate(legal):
        a=states_by_events[e1]
        for j,e2 in enumerate(legal):
            b=states_by_events[e2]
            block=H[2*a:2*a+2,2*b:2*b+2].toarray()
            flat=Uhist[e1].T@block@Uhist[e2]
            val=int((e1^e2).bit_count()==1)
            rm=max(rm,np.max(abs(flat-val*np.eye(2))));A[i,j]=val
    assert rm<1e-12
    # Uniform physical clock rate g=1. No engineered perfect-transfer weights.
    et,Ut=eigh(A);i0=legal.index(0);i1=legal.index((1<<n)-1)
    ts0=np.linspace(0,8,1601)
    p0=abs(np.exp(-1j*ts0[:,None]*et)@(Ut[i0]*Ut[i1]))**2
    tm=ts0[np.argmax(p0)]
    # Evolve both logical columns exactly; evaluate endpoint gate Kraus matrix.
    init=np.zeros((2*D,2),complex);init[:2]=np.eye(2)
    # use time interval around ideal max for both density and gate, avoids huge all-time state array
    tmax=max(3.,float(tm));nt=41
    psi=expm_multiply(-1j*H,init,start=0,stop=tmax,num=nt)
    probs=np.sum(abs(psi.reshape(nt,D,2,2))**2,axis=2) # nt,D,input
    leak=np.sum(probs[:,~P,:],axis=1)
    density=np.einsum('tdi,d->ti',probs,np.mean(G!=0,axis=1))
    bound=n*(1+eps)/(K*m)
    assert np.max(density)<=bound+1e-8
    q=states_by_events[(1<<n)-1]
    M=psi[:,2*q:2*q+2,:]
    target=Uhist[(1<<n)-1]
    # entanglement fidelity conditioned on endpoint and maximally mixed input
    p=np.sum(abs(M)**2,axis=(1,2))/2
    j=int(np.argmax(p));w=M[j]
    ef=abs(np.trace(target.T@w))**2/(4*p[j])
    assert ef<=1+1e-8
    return dict(rows=r,cols=c,cells=n,edges=m,clock_space=D,physical_clocks=len(ids),
        port_identity_checks=D*m,legal_edge_checks=checks,history_residual=float(rm),
        K=K,eps=eps,ideal_peak_probability=float(max(p0)),ideal_peak_time=float(tm),
        endpoint_peak=float(p[j]),conditioned_entanglement_fidelity=float(ef),
        logical_success_min=float(np.linalg.svd(w,compute_uv=False)[-1]**2),
        max_logical_input_leak=float(np.max(leak)),max_defect_density=float(np.max(density)),
        rigorous_density_bound=float(bound),norm_residual=float(np.max(abs(probs.sum(axis=1)-1))))

def main():
    u,v,glue=full_glue()
    census=[]
    for r,c in ((1,5),(2,2),(2,3),(3,3),(3,4),(4,4)):
        l,_,e=ideal_graph(r,c);census.append(dict(r=r,c=c,ideals=len(l),directed_edges=e,**clock_erasure(r,c)))
    # 2x3 full space (16,384 clock+logical states), modest times.
    out=[port_clock(r,c,u,v,K) for r,c,K in ((2,2,2.),(2,2,8.),(2,2,32.),(2,3,8.),(2,3,16.))]
    print(json.dumps(dict(capacity=capacities(),glue_embedding=glue,unregulated_clock=unregulated(u,v),
      pascal_clock_census=census,ordered_port_clocks=out),indent=2,sort_keys=True))
if __name__=='__main__':main()
