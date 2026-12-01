"""Gauge-covariant doubled native cell refinement interpolation with gap certificate."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201b_tree_weyl_measure.py'
exec(compile(f.read_text().split('rng=np.random.default_rng(12777)')[0],str(f),'exec'))
from scipy.linalg import eigvalsh
axis=0;dc=2;d=4*dc;N=160*d;decks=np.asarray(volts,dtype=int)[:,axis]%2
edges=[(v+80*c,w+80*((c+decks[k])%2),k,c) for c in range(2) for k,(v,w) in enumerate(ends[:160])]+[(v+80*c,v+80*c,160+v,c) for c in range(2) for v in range(80)]
# coarse c0 link index maps
idx0={k:i for i,(v,w,k,c) in enumerate(edges) if c==0}
adj=[[] for _ in range(160)]
for i,(v,w,k,c) in enumerate(edges[:320]):
    adj[v].append((w,i,1));adj[w].append((v,i,-1))
paths=[]
for v in range(80):
    prev={v:None};q=deque([v])
    while q and v+80 not in prev:
        x=q.popleft()
        for y,i,sg in adj[x]:
            if y not in prev:prev[y]=(x,i,sg);q.append(y)
    path=[];x=v+80
    while x!=v:
        y,i,sg=prev[x];path.append((i,sg));x=y
    paths.append(path[::-1])
def pair(U):
    T=np.repeat(np.eye(dc,dtype=complex)[None],80,axis=0)
    for v,path in enumerate(paths):
        for i,sg in path:T[v]=T[v]@(U[i] if sg==1 else U[i].conj().T)
    return T
def fine(U):
    H=np.kron(np.eye(160),np.kron((40+1-m)*g5,np.eye(dc))).astype(complex)
    for i,(v,w,k,c) in enumerate(edges):
        b=np.kron(blocks[k],U[i]);a=slice(d*v,d*(v+1));b0=slice(d*w,d*(w+1));H[a,b0]+=b;H[b0,a]+=b.conj().T
    return H
def embed(U):
    T=pair(U);V=[]
    for k,(v,w) in enumerate(ends):V.append(U[idx0[k]]@(T[w].conj().T if k<160 and decks[k] else np.eye(dc)))
    C=kernel(np.array(V),dc);F=np.kron(np.eye(80),np.kron(g5,np.eye(dc)))
    D=np.zeros((N,N),complex);n=N//2;D[:n,:n]=C;D[n:,n:]=F
    W=np.eye(N,dtype=complex);W[:n,n:]=np.eye(n);W[n:,:n]=np.eye(n);W[n:,n:]=-np.eye(n)
    for v in range(80):
        a=slice(d*(v+80),d*(v+81));W[a]=np.kron(np.eye(4),T[v].conj().T)@W[a]
    W/=np.sqrt(2)
    return W@D@W.conj().T,W,C
U0=np.repeat(np.eye(dc,dtype=complex)[None],len(edges),axis=0)
A0=fine(U0);B0,W,C=embed(U0);D0=W.conj().T@A0@W
assert np.max(abs(D0[:N//2,N//2:]))<1e-10 and np.max(abs(D0[:N//2,:N//2]-C))<1e-10
# scalar spin-only alias block (first color)
pi=D0[N//2:,N//2:][::dc,::dc];F=np.kron(np.eye(80),g5)
L=float(max(abs(eigvalsh(pi-F))))
def gap(t):
    v=eigvalsh((1-t)*pi+t*F,subset_by_index=[159,160],check_finite=False)
    assert v[0]<0<v[1];return min(abs(v))
cache={0.:gap(0),1.:gap(1)};intervals=[]
def cert(a,b):
    x=min(cache[a],cache[b])-L*(b-a)/2
    if x>.3:intervals.append(x);return
    m=(a+b)/2;cache[m]=gap(m);cert(a,m);cert(m,b)
cert(0.,1.);lower=min(intervals);print('free bound',lower,'samples',len(cache),'max path',max(map(len,paths)),flush=True)
rng=np.random.default_rng(12778)
def fields(n,eps):return np.array([np.exp(1j*eps*p)*rot(eps*a,0)@rot(eps*b,1)@rot(eps*c,2) for p,a,b,c in rng.normal(size=(n,4))])
U=fields(len(edges),.0001);A=fine(U);B,_,_=embed(U)
def bound(M):
    # block Frobenius dominates operator norm, symmetric block row sum bounds full norm
    return float(max(np.sqrt(np.sum(abs(M.reshape(160,d,160,d))**2,axis=(1,3))).sum(1)))
initial_delta=max(bound(A-A0),bound(B-B0));print('initial bound',initial_delta,flush=True)
# If the conservative perturbation norm exceeds the free margin, reduce the same field by ten.
if initial_delta>=lower:
    rng=np.random.default_rng(12778);U=fields(len(edges),.00001);A=fine(U);B,_,_=embed(U)
delta=max(bound(A-A0),bound(B-B0));assert lower>delta
Gs=fields(160,.25);Ug=np.array([Gs[v]@U[i]@Gs[w].conj().T for i,(v,w,k,c) in enumerate(edges)])
AG=fine(Ug);BG,_,_=embed(Ug)
def transform(M):return np.einsum('vij,vsjvtk,vkl->vsivtl',Gs,M,Gs.conj().transpose(0,2,1))
# explicit block transform to avoid ambiguous index labels
GG=np.zeros((N,N),complex)
for v in range(160):GG[v*d:(v+1)*d,v*d:(v+1)*d]=np.kron(np.eye(4),Gs[v])
err=max(float(np.max(abs(AG-GG@A@GG.conj().T))),float(np.max(abs(BG-GG@B@GG.conj().T))));assert err<1e-9
gaps=[]
for t in [0,.25,.5,.75,1]:
    e=eigvalsh((1-t)*A+t*B,subset_by_index=[N//2-1,N//2],check_finite=False)
    assert e[0]<0<e[1];gaps.append(float(min(abs(e))))
out=dict(dimension=N,max_path=max(map(len,paths)),free_samples=len(cache),free_alias_L=L,free_gap_bound=lower,initial_perturbation_bound=initial_delta,perturbation_bound=delta,interpolation_gap_bound=lower-delta,measured_gaps=gaps,gauge_covariance_error=err,scope='One doubled periodic cell in first deck coordinate, full SU2 x U1 weak fields. Gauge-covariant pair-transport embedding coarse plus trivial spectator and finite gapped interpolation; numerical Weyl Lipschitz lower bound, not interval arithmetic. Paths depend on finite cover; no general all-volume admissibility, local measure current or global chiral topology theorem.')
print(json.dumps(out),flush=True)
(root/'data/toe_20261201c_native_refinement_gap.json').write_text(json.dumps(out,indent=2)+'\n')
