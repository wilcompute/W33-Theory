import numpy as np,json
from itertools import product
from scipy.linalg import polar,eigh
I=np.eye(4);e=I[:,3];J=I[:,:3];background=(1,0,1,0);D=4;Nsite=4
def centered(x):return (x+1)%3-1
def electric(g):return sum(centered(x)**2 for x in g[1])
def gauss(g):return tuple((g[1][i]-g[1][(i-1)%4]-g[0][i]+background[i])%3 for i in range(4))
configs=[(n,E) for n in product(range(2),repeat=4) if sum(n)==2 for E in product(range(3),repeat=4) if not any(gauss((n,E)))]
idx={g:i for i,g in enumerate(configs)};assert len(configs)==18
edges=[]
for g in configs:
    n,E=g
    for i in range(4):
        j=(i+1)%4
        if n[i]!=1 or n[j]!=0:continue
        nn=list(n);EE=list(E);nn[i]=0;nn[j]=1;EE[i]=(EE[i]-1)%3
        h=tuple(nn),tuple(EE);assert h in idx and not any(gauss(h))
        edges.append((idx[g],idx[h],i))
assert len(edges)==24
# Physical bright ray determined by charge distribution and electric link configuration.
vectors=np.array([[1,0,0],[0,1,0],[1j,0,1],[0,1j,-1]],complex)
def bright(g):
    n,E=g;u=.42*np.array(n)@vectors+.17j*np.array([centered(x) for x in E])@vectors
    b=np.r_[u,1];return b/np.linalg.norm(b)
rays=[bright(g) for g in configs]
def Q(b):return np.outer(b,b.conj())
def direct(b,c):
    q=Q(b);r=Q(c);T,_=polar((I-r)@(I-q)+r@q);assert np.max(abs(T@q@T.conj().T-r))<1e-12;return T
Ts=[direct(rays[g],rays[h]) for g,h,i in edges]
Es=[electric(g) for g in configs]
def allowed(g,N):return 1<=N-Es[g]<=D-1
# Generate connected shell graph and cycle holonomies from actual allowed hops.
def shell(N):
    nodes=[i for i in range(len(configs)) if allowed(i,N)]
    ls=[(g,h,k) for k,(g,h,i) in enumerate(edges) if g in nodes and h in nodes]
    adj={g:[] for g in nodes}
    for g,h,k in ls:adj[g].append((h,Ts[k],k));adj[h].append((g,Ts[k].conj().T,k))
    comps=[];seen=set();maxcomm=0.;cycles=0;winding=[]
    for root in nodes:
        if root in seen:continue
        stack=[root];seen.add(root);paths={root:I};tree=set();comp=[]
        while stack:
            g=stack.pop();comp.append(g)
            for h,T,k in adj[g]:
                if h in seen:continue
                seen.add(h);tree.add(k);paths[h]=T@paths[g];stack.append(h)
        vals=[]
        for g,h,k in ls:
            if g not in paths or h not in paths or k in tree:continue
            loop=paths[h].conj().T@Ts[k]@paths[g];vals.append(loop)
        cycles+=len(vals)
        for A,B in product(vals,repeat=2):maxcomm=max(maxcomm,np.linalg.norm(A@B-B@A))
        # distinct electric fluxes accessible for identical occupation
        occ={}
        for g in comp:occ.setdefault(configs[g][0],set()).add(configs[g][1])
        winding.append(max(map(len,occ.values())))
        comps.append(comp)
    return {'N':N,'nodes':len(nodes),'edges':len(ls),'component_sizes':[len(c) for c in comps],'cycle_rank':cycles,'max_commutator':float(maxcomm),'max_flux_sectors_same_occupation':max(winding,default=0)}
shells=[shell(N) for N in range(9)]
print('shells',shells, file=__import__('sys').stderr)
# Build exact full Hamiltonian: completed node g and raw latch for each physical clockwise hop.
# Each latch state has destination charge/electric geometry and stores bond label.
G=len(configs);L=len(edges);V=G+L;dim=V*4*D
geom=list(range(G))+[h for g,h,i in edges];H0=np.zeros((dim,dim),complex);K=H0.copy()
def sl(g):return slice(g*4*D,(g+1)*4*D)
for k,g in enumerate(geom):H0[sl(k),sl(k)]=np.kron(Q(rays[g]),np.eye(D))+np.kron(I,np.diag(np.arange(D)+Es[g]))
def F(g,N):
    n=N-Es[g];b=rays[g];return np.kron(I-Q(b),np.eye(D)[:,n:n+1])+np.kron(Q(b),np.eye(D)[:,n-1:n])
for k,(g,h,i) in enumerate(edges):
    latch=G+k;raw=np.zeros((4*D,4*D),complex);rec=raw.copy()
    for N in range(9):
        if not(allowed(g,N) and allowed(h,N)):continue
        raw+=F(h,N)@F(g,N).conj().T;rec+=F(h,N)@Ts[k]@F(h,N).conj().T
    # partial isometries (forbidden shells remain blocked).
    assert np.max(abs(raw@raw.conj().T@raw-raw))<1e-12
    K[sl(latch),sl(g)]+=raw;K[sl(g),sl(latch)]+=raw.conj().T
    K[sl(h),sl(latch)]+=rec;K[sl(latch),sl(h)]+=rec.conj().T
assert np.max(abs(H0@K-K@H0))<1e-11
# exact raw/recovery local work and dephase comparison for all eligible directed edges
tests=[]
for g,h,i in edges:
 for N in range(9):
    if not (allowed(g,N) and allowed(h,N)):continue
    _,ee=np.linalg.eigh(Q(rays[g]));J=ee[:,:3];T=direct(rays[g],rays[h]);inp=F(g,N)@J
    raw=F(h,N)@J;out=F(h,N)@T@J
    n=N-Es[h];goal=np.kron(T@J,np.eye(D)[:,n:n+1])
    assert np.max(abs(out-goal))<1e-12
    brightprob=np.trace(raw.conj().T@np.kron(Q(rays[h]),np.eye(D))@raw).real/3
    B=np.kron(I,np.diag(np.arange(D)))
    init=np.trace(inp.conj().T@B@inp).real/3;after=np.trace(out.conj().T@B@out).real/3
    assert abs(after-init-(Es[g]-Es[h]))<1e-12
    assert abs(np.trace(raw.conj().T@B@raw).real/3-(after-brightprob))<1e-12
    tests.append({'energy_shell':N,'electric_work':Es[h]-Es[g],'transient_bright_debit':float(brightprob)})
# Interior dark/ledger bundle explicit on shell with maximum cycle rank.
N=max(shells,key=lambda x:x['cycle_rank'])['N'];nodes=[g for g in range(G) if allowed(g,N)]
active_latches=[G+k for k,(g,h,i) in enumerate(edges) if allowed(g,N) and allowed(h,N)]
cols=[]
for i in nodes+active_latches:
    g=geom[i];old=g if i<G else edges[i-G][0]
    _,q=np.linalg.eigh(Q(rays[old]));J=q[:,:3]
    arr=np.zeros((dim,3),complex);arr[sl(i)]=F(g,N)@J;cols.append(arr)
W=np.column_stack(cols);Kr=W.conj().T@K@W
assert np.max(abs(K@W-W@Kr))<1e-12 and np.max(abs(H0@W-N*W))<1e-12
ev,vec=eigh(Kr);init=np.eye(len(ev))[:,:3];times=[]
for t in (.2,.7,1.5,3,6):
    psi=W@(vec@(np.exp(-1j*ev*t)[:,None]*(vec.conj().T@init)))
    Pc=0.;Pl=0.;electricmean=0.;batterymean=0.;brightmean=0.;counts={}
    for i,g in enumerate(geom):
        z=psi[sl(i)];p=np.linalg.norm(z)**2/3
        if i<G:
            Pc+=p;counts[g]=p
            if p>1e-12:
                n=N-Es[g];assert np.max(abs((np.eye(4*D)-np.kron(I-Q(rays[g]),np.diag(np.eye(D)[n])))@z))<1e-11
        else:Pl+=p
        electricmean+=Es[g]*p;batterymean+=np.trace(z.conj().T@np.kron(I,np.diag(np.arange(D)))@z).real/3
        brightmean+=np.trace(z.conj().T@np.kron(Q(rays[g]),np.eye(D))@z).real/3
    assert abs(electricmean+batterymean+brightmean-N)<1e-11
    times.append({'t':t,'completed_probability':Pc,'attached_probability':Pl,'electric_mean':electricmean,'battery_mean':batterymean,'bright_mean':brightmean,'support_completed':int(sum(p>1e-9 for p in counts.values()))})
# Independent shortest path for changing global flux at identical matter occupancy.
# signed local hop currents tracked exactly and checked via continuity.
from collections import deque
wpaths=[]
for NN in (3,4,5):
    for root in range(G):
        if not allowed(root,NN):continue
        adj={g:[] for g in range(G)}
        for g,h,i in edges:
            if allowed(g,NN) and allowed(h,NN):
                adj[g].append((h,i,1));adj[h].append((g,i,-1))
        queue=deque([root]);paths={root:[]}
        while queue:
            g=queue.popleft()
            for h,i,sg in adj[g]:
                if h in paths:continue
                paths[h]=paths[g]+[(i,sg)];queue.append(h)
        for h,path in paths.items():
            if h==root or configs[h][0]!=configs[root][0]:continue
            currents=[sum(sg for i,sg in path if i==j) for j in range(4)]
            assert len(set(currents))==1
            shift=tuple((configs[h][1][j]-configs[root][1][j])%3 for j in range(4))
            assert shift==tuple([-currents[0]%3]*4)
            wpaths.append({'N':NN,'start':root,'end':h,'hops':len(path),'current':currents[0],'flux_shift':shift})
assert not any(q['N']==4 for q in wpaths) and any(q['N']==5 for q in wpaths)
print(json.dumps({'physical_charge_configurations':G,'eligible_oriented_edges':L,'full_dimension':dim,'energy_commutator_residual':float(np.max(abs(H0@K-K@H0))),
 'shell_connectivity':shells,'local_work_tests':tests,'dynamic_shell':N,'dark_ledger_dimension':len(ev),'evolution':times,'winding_paths':wpaths},indent=2))
