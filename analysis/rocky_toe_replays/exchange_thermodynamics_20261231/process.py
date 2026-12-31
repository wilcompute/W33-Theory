import numpy as np,json
from itertools import product
from collections import defaultdict,deque
from scipy.linalg import polar
from scipy.sparse import lil_matrix,csr_matrix
from scipy.sparse.linalg import expm_multiply
I=np.eye(4);e=I[:,3];D=3;L=4;bg=(1,0,1,0);J0=I[:,:3]
def centered(x):return (x+1)%3-1
def energy(g):return sum(centered(a)**2 for a in g[1])
def gauss(g):return tuple((g[1][i]-g[1][(i-1)%L]-g[0][i]+bg[i])%3 for i in range(L))
gs=[(n,E) for n in product(range(2),repeat=L) if sum(n)==2 for E in product(range(3),repeat=L) if not any(gauss((n,E)))]
idx={g:i for i,g in enumerate(gs)};es=[energy(g) for g in gs];assert len(gs)==18
edges=[]
for g,(n,E) in enumerate(gs):
 for i in range(L):
    j=(i+1)%L
    if n[i]!=1 or n[j]!=0:continue
    nn=list(n);ee=list(E);nn[i]=0;nn[j]=1;ee[i]=(ee[i]-1)%3
    h=idx[(tuple(nn),tuple(ee))];edges.append((g,h,i,es[h]-es[g]))
assert len(edges)==24
vec=np.array([[1,0,0],[0,1,0],[1j,0,1],[0,1j,-1]],complex)
def bright(g):
    n,E=gs[g];z=np.r_[.42*np.array(n)@vec+.17j*np.array([centered(x) for x in E])@vec,1];return z/np.linalg.norm(z)
rays=[bright(g) for g in range(len(gs))]
def Q(g):b=rays[g];return np.outer(b,b.conj())
def P(g):return I-Q(g)
def direct(g,h):
    T,_=polar(P(h)@P(g)+Q(h)@Q(g));assert np.max(abs(T@P(g)@T.conj().T-P(h)))<1e-12;return T
Ts=[direct(g,h) for g,h,i,de in edges]
mask=[x for x in product(range(2),repeat=L)]
def swaps(x):
    for i in range(L):
        j=(i+1)%L
        if x[i]==x[j]:continue
        y=list(x);y[i],y[j]=y[j],y[i];yield tuple(y),i
def comps(nodes,links):
    adj={a:[] for a in nodes}
    for a,b,*_ in links:adj[a].append(b);adj[b].append(a)
    seen=set();cs=[]
    for root in nodes:
        if root in seen:continue
        s=[root];seen.add(root);c=[]
        while s:
            a=s.pop();c.append(a)
            for b in adj[a]:
                if b not in seen:seen.add(b);s.append(b)
        cs.append(c)
    return cs
def gen(M):
    complete=[(0,g,x) for g in range(len(gs)) for x in mask if es[g]+sum(x)==M]
    attached=[(1,k,y) for k,(g,h,i,de) in enumerate(edges) for y in mask if es[h]+sum(y)==M]
    # graph in full enlarged space with latch at edge k and target charge state h.
    C=set(complete);A=set(attached);link=[];charge=[];token=[]
    for k,(g,h,i,de) in enumerate(edges):
        for a in complete:
            if a[1]!=g:continue
            x=a[2];y=list(x);y[i]-=de;y=tuple(y)
            if y[i] not in (0,1):continue
            b=(1,k,y);c=(0,h,y);assert b in A and c in C
            link.append((a,b,'raw',k,I));charge.append((a,c))
        # all target shell allocations permit release/reattachment, even if raw inverse currently blocked
        for b in attached:
            if b[1]!=k:continue
            c=(0,h,b[2]);assert c in C
            link.append((b,c,'recover',k,Ts[k]))
    for a in complete+attached:
        for y,i in swaps(a[2]):
            b=(a[0],a[1],y)
            if a<b:link.append((a,b,'work',i,I))
            if a[0]==0 and a<b:token.append((a,b))
    return complete,attached,link,charge,token
cases=[];example=None
for M in range(9):
    C,A,E,charge,token=gen(M)
    static=comps(C,charge);mobile=comps(C,charge+token)
    # exact projection quotient theorem: connected components in gauge graph allowed by total slack.
    n=[g for g in range(len(gs)) if 0<=M-es[g]<=L];ee=[(g,h) for g,h,i,de in edges if g in n and h in n]
    expect=sorted([tuple(sorted(c)) for c in comps(n,ee)])
    got=sorted([tuple(sorted(set(a[1] for a in c))) for c in mobile])
    assert got==expect
    # actual full attached graph has same completed-components projection.
    actual=comps(C+A,E);got2=sorted([tuple(sorted(a for a in c if a[0]==0)) for c in actual if any(a[0]==0 for a in c)])
    assert got2==sorted([tuple(sorted(c)) for c in mobile])
    deg=defaultdict(int)
    for a,b in charge:deg[a]+=1;deg[b]+=1
    if example is None:
        for c in mobile:
            z=next((a for a in c if deg[a]==0 and len(set(x[1] for x in c))>3),None)
            if z is not None:example=(M,z,len(c),len(set(x[1] for x in c)))
    cases.append({'M':M,'complete_states':len(C),'attached_states':len(A),'static_components':len(static),'mobile_components':len(mobile),
      'largest_static_gauge_count':max((len(set(a[1] for a in c)) for c in static),default=0),
      'largest_mobile_gauge_count':max((len(set(a[1] for a in c)) for c in mobile),default=0),
      'quotient_components':expect,'links':len(E)})
# Explicit physical embeddings for all local edges in one selected energy sector.
# b_i = 1+x_i except attached active i bright branch shifts down one.
def embed(a):
    typ,k,x=a;b=tuple(1+u for u in x)
    if typ==0:
        return k,k,None,{b:I}
    g,h,i,de=edges[k];bb=list(b);bb[i]-=1
    return h,g,i,{b:P(h),tuple(bb):Q(h)}
# embedding returns physical memory map of arbitrary 4-state fiber. For completed
# states only dark sector supported; use full identity tag for energy bookkeeping below.
def phys(a,psi):
    g,origin,i,F=embed(a)
    return {b:A@psi for b,A in F.items()}
# Test all work edges physical coherent shift, including those touching active bank,
# and commuting recovery square (token swap before or after recovery).
M=4;C,A,E,charge,token=gen(M);nodes=C+A;ii={a:j for j,a in enumerate(nodes)}
basis={}
for a in nodes:
    g,orig,i,F=embed(a);_,v=np.linalg.eigh(Q(orig));basis[a]=v[:,:3]
K=lil_matrix((3*len(nodes),3*len(nodes)),dtype=complex);workchecks=0;square=0;rawtests=0
for a,b,kind,k,T in E:
    X=basis[b].conj().T@T@basis[a];assert np.max(abs(X.conj().T@X-np.eye(3)))<1e-12
    ai=3*ii[a];bi=3*ii[b];K[bi:bi+3,ai:ai+3]+=X;K[ai:ai+3,bi:bi+3]+=X.conj().T
    if kind=='work':
        Amap=phys(a,basis[a]);Bmap=phys(b,basis[a]);delta=np.array(b[2])-np.array(a[2])
        mapped={tuple(np.array(q)+delta):v for q,v in Amap.items()}
        assert mapped.keys()==Bmap.keys() and max(np.max(abs(mapped[q]-Bmap[q])) for q in mapped)<1e-12
        assert all(all(0<=z<=2 for z in q) for q in mapped)
        if a[0]==1:
            g,h,i,de=edges[a[1]]
            if delta[i]!=0:
                workchecks+=1
                # physical recovery after shift maps to completed h and same battery target,
                # before shift then work gives identical memory and bank state.
                C1=phys((0,h,b[2]),Ts[a[1]]@basis[a]);C2={tuple(np.array(q)+delta):v for q,v in phys((0,h,a[2]),Ts[a[1]]@basis[a]).items()}
                assert C1.keys()==C2.keys() and max(np.max(abs(C1[q]-C2[q])) for q in C1)<1e-12;square+=1
    elif kind=='raw':
        g,h,i,de=edges[k];z=phys(b,basis[a])
        for q,Vv in z.items():
            for pr,bright in [(P(h),0),(Q(h),1)]:
                if np.linalg.norm(pr@Vv)>1e-10:assert es[h]+sum(q)+bright==M+L
        rawtests+=1
# full invariant logical-bundle autonomous evolution and actual ledger energy accounting.
K=K.tocsr();start=next((a for a in C if a[1]==0),C[0]);root=ii[start]
psi0=np.zeros((3*len(nodes),3),complex);psi0[root*3:root*3+3]=np.eye(3);times=[]
for t in (.2,.7,1.5,3,6):
    psi=expm_multiply((-1j*t)*K,psi0);assert np.max(abs(psi.conj().T@psi-np.eye(3)))<1e-10
    ec=eb=em=pc=0.;support=set()
    for a in nodes:
        u=psi[3*ii[a]:3*ii[a]+3];g,orig,i,F=embed(a);pr=np.linalg.norm(u)**2/3
        if a[0]==0:
            pc+=pr
            if pr>1e-9:support.add(g)
        ec+=es[g]*pr
        z=phys(a,basis[a]@u)
        for q,v in z.items():
            eb+=sum(q)*np.linalg.norm(v)**2/3
            em+=np.linalg.norm(Q(g)@v)**2/3
    assert abs(ec+eb+em-(M+L))<1e-10
    times.append({'t':t,'completed_prob':pc,'electric':ec,'battery':eb,'bright':em,'support_gauge':len(support)})
# Explicit minimal activation path from a charge-frozen initial distribution.
MM,z,_,_=example;C,A,E,charge,token=gen(MM)
adj=defaultdict(list)
for a,b in token:adj[a].append(b);adj[b].append(a)
eligible=set(a for a,b in charge)|set(b for a,b in charge)
q=deque([z]);paths={z:[z]};act=None
while q:
    a=q.popleft()
    if a in eligible:act=paths[a];break
    for b in adj[a]:
        if b not in paths:paths[b]=paths[a]+[b];q.append(b)
assert act and len(act)>1
# quotient fundamental-loop holonomies at M=4 (all gauge configurations available)
adj=defaultdict(list)
for k,(g,h,i,de) in enumerate(edges):adj[g].append((h,Ts[k],k));adj[h].append((g,Ts[k].conj().T,k))
paths={0:I};q=deque([0]);tree=set()
while q:
    g=q.popleft()
    for h,T,k in adj[g]:
        if h not in paths:paths[h]=T@paths[g];tree.add(k);q.append(h)
loops=[paths[h].conj().T@Ts[k]@paths[g] for k,(g,h,i,de) in enumerate(edges) if k not in tree]
assert len(loops)==7
mc=max(np.linalg.norm(A@B-B@A) for A,B in product(loops,repeat=2));assert mc>.1
print(json.dumps({'shells':cases,'activation_example':example,'local_work_recovery_commuting_squares':square,'raw_energy_checks':rawtests,'dynamics_M':M,'bundle_dim':K.shape[0],'dynamics':times,'activation_path':act,'quotient_cycle_rank_M4':len(loops),'quotient_max_commutator':float(mc)},indent=2,default=lambda x:int(x) if isinstance(x,np.integer) else float(x)))
