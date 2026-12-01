"""Finite native mixed Weyl measure section on spanning-tree gauge-fixed polar patch."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
f=root/'analysis/toe_20261201_mixed_weyl_curvature.py'
exec(compile(f.read_text().split('def run(q,dc,eps,kind):')[0],str(f),'exec'))
from collections import deque
from scipy.linalg import polar
# ed entries for 160 oriented spatial links; 80 temporal loops.
ends=[tuple(map(int,e)) for e in ed]+[(v,v) for v in range(80)]
assert len(ends)==240
adj=[[] for _ in range(80)]
for k,(v,w) in enumerate(ends[:160]):
    adj[v].append((w,k,1));adj[w].append((v,k,-1))
tree=[];seen={0};q0=deque([0])
while q0:
    v=q0.popleft()
    for w,k,sg in adj[v]:
        if w not in seen:seen.add(w);tree.append((v,w,k,sg));q0.append(w)
assert len(tree)==79
blocks=[g5@(-r*np.eye(4)+sum(g[k]*J[i,k]/2 for k in range(3))) if i<160 else g5@(-rt*np.eye(4)+g[3])/2 for i in range(240)]
def kernel(U,dc):
    H=np.kron(np.eye(80),np.kron((40+1-m)*g5,np.eye(dc))).astype(complex)
    for k,(v,w) in enumerate(ends):
        b=np.kron(blocks[k],U[k]);a=slice(4*dc*v,4*dc*(v+1));c=slice(4*dc*w,4*dc*(w+1));H[a,c]+=b;H[c,a]+=b.conj().T
    return H
def frame(U,B,dc):
    e,V=eigh(kernel(U,dc),check_finite=False);V=V[:,e>0];assert V.shape[1]==B.shape[1]
    A=V.conj().T@B;W,S=polar(A);return V@W,float(np.linalg.eigvalsh(S)[0]),float(min(abs(e)))
def section(U,B,dc):
    T=np.repeat(np.eye(dc,dtype=complex)[None],80,axis=0)
    for v,w,k,sg in tree:T[w]=T[v]@(U[k] if sg==1 else U[k].conj().T)
    Up=np.array([T[v]@U[k]@T[w].conj().T for k,(v,w) in enumerate(ends)])
    V,s,gap=frame(Up,B,dc)
    V=np.einsum('vij,vsjk->vsik',T.conj().transpose(0,2,1),V.reshape(80,4,dc,-1)).reshape(V.shape)
    return V,s,gap
rng=np.random.default_rng(12777);ang=rng.normal(size=(240,3));ph=rng.normal(size=240);ga=rng.normal(size=(80,3));gp=rng.normal(size=80)
rows=[]
for q,dc,mult in [(1,2,3),(-4,1,3),(2,1,3),(-3,2,1),(6,1,1),(0,1,1)]:
    U=np.array([np.exp(1j*q*.002*ph[i])*(rot(.002*ang[i,0],0)@rot(.002*ang[i,1],1)@rot(.002*ang[i,2],2) if dc==2 else np.eye(dc)) for i in range(240)])
    Gs=np.array([np.exp(1j*q*.2*gp[i])*(rot(.3*ga[i,0],0)@rot(.3*ga[i,1],1)@rot(.3*ga[i,2],2) if dc==2 else np.eye(dc)) for i in range(80)])
    Ug=np.array([Gs[v]@U[k]@Gs[w].conj().T for k,(v,w) in enumerate(ends)])
    e,B=eigh(kernel(np.repeat(np.eye(dc)[None],240,axis=0),dc),check_finite=False);B=B[:,e>0]
    V,s,gap=section(U,B,dc);Z,sg,gap2=section(Ug,B,dc)
    GV=np.einsum('vij,vsjk->vsik',Gs,V.reshape(80,4,dc,-1)).reshape(V.shape)
    GB=np.einsum('ij,vsjk->vsik',Gs[0],B.reshape(80,4,dc,-1)).reshape(B.shape)
    rootrep=B.conj().T@GB;M=Z.conj().T@GV
    err=float(np.max(abs(M-rootrep)));assert err<1e-9
    det=np.linalg.slogdet(M)[0];target=np.linalg.slogdet(rootrep)[0]
    row=dict(q=q,dc=dc,mult=mult,rank=B.shape[1],polar_min=min(s,sg),gap=min(gap,gap2),equivariance_error=err,det=[det.real,det.imag],target=[target.real,target.imag])
    rows.append(row);print(json.dumps(row),flush=True)
total=np.prod([complex(*r['det'])**r['mult'] for r in rows]);assert abs(total-1)<1e-8
out=dict(rows=rows,total_det=[total.real,total.imag],tree=tree,scope='Exact finite patch section in spanning tree gauge; residual root action on determinant cancels for SM generation. SU3 identity. Nonlocal tree construction, no local/global admissible measure or nontrivial topology proof.')
(root/'data/toe_20261201b_tree_weyl_measure.json').write_text(json.dumps(out,indent=2)+'\n')
