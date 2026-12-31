"""Heawood three-path interferometry and gauge-square triangular transport."""
import itertools as it,json
from collections import Counter
import numpy as np
from collections import deque
from scipy.linalg import expm
from pathlib import Path

n=7
A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
B=[{i,(i+2)%7,(i+3)%7} for i in range(7)]
edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
adj=[[] for _ in range(14)]
for u,v in edges:adj[u].append(v);adj[v].append(u)
seen={0};queue=deque([0]);tree=set()
while queue:
    u=queue.popleft()
    for v in adj[u]:
        if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
chords=[e for e in edges if e not in tree]
def shortest(p,q):
    out=[]; queue=deque([[p]])
    while queue:
        path=queue.popleft()
        if out and len(path)>len(out[0]):break
        if path[-1]==q:out.append(path);continue
        for v in adj[path[-1]]:
            if v not in path:queue.append(path+[v])
    return out
assert len(chords)==8
# Star contraction in A faces is a cellular embedding, not the original dual edges.
dual={(i,7+j) for i,a in enumerate(A) for j,b in enumerate(B) if len(a&b)==2}
isom=[(r,s,t) for r in range(1,7) for s in range(7) for t in range(7)
      if {((r*p+s)%7,7+(r*(a-7)+t)%7) for p,a in edges}==dual]
assert isom
idx={e:i for i,e in enumerate(chords)}
def pathvec(path):
    v=np.zeros(8,dtype=int)
    for u,w in zip(path,path[1:]):
        a,b=(u,w) if u<7 else (w,u)
        if (a,b) in idx:v[idx[a,b]]+=1 if u<7 else -1
    return v
def through(p,q):
    a=next(i for i,s in enumerate(A) if {p,q}<=s)
    return [p,7+a,q]
def triv(s):
    p,q,r=sorted(s)
    return pathvec(through(p,q)+through(q,r)[1:]+through(r,p)[1:])
faces=np.array([triv(s) for s in B])
assert np.linalg.matrix_rank(faces)==6
assert all(np.all(triv(s)==0) for s in A)
pairs=[(p,7+a) for p in range(7) for a,s in enumerate(A) if p not in s]
paths=[]
cycles=[]
facehits=[]
for p,a in pairs:
    ps=sorted(shortest(p,a))
    assert len(ps)==3 and all(len(z)==4 for z in ps)
    vs=np.array([pathvec(z) for z in ps]);paths.append(vs)
    cv=np.array([vs[i]-vs[j] for i,j in [(0,1),(0,2),(1,2)]])
    cycles.extend(cv)
    facehits.append(sum(any(np.array_equal(x,y) or np.array_equal(x,-y) for y in faces) for x in cv))
paths=np.array(paths)
cycles=np.array(cycles)
canon=lambda v:min(tuple(v),tuple(-v))
assert len(set(map(canon,cycles)))==28
assert sum(facehits)==21
allf=np.array(list(it.product(range(3),repeat=8)))
z=np.exp(2j*np.pi/3)
phase=np.einsum('abc,nc->nab',paths,allf)%3
count=np.stack([np.sum(phase==a,axis=-1) for a in range(3)],axis=-1)
intensity=(3*np.sum(count**2,axis=-1)-9)//2
assert np.max(abs(intensity-abs(np.sum(z**phase,axis=-1))**2))<1e-12
assert set(np.unique(intensity))=={0,3,9}
phase_diff=(phase[:,:,1:]-phase[:,:,:1])%3
assert len(np.unique(phase_diff.reshape(len(allf),-1),axis=0))==3**8
groups=Counter(map(tuple,intensity))
# Verify explicitly all collisions are precisely charge conjugation.
lookup={}
for f,signature in zip(allf,intensity):
    key=tuple(signature); cf=min(tuple(f),tuple((-f)%3))
    assert key not in lookup or lookup[key]==cf
    lookup[key]=cf
# Exact minimum number of intensity measurements: every pair of coordinates
# occurs as the *only* distinguishing coordinates for some two signatures,
# and no singleton mask occurs. Thus at most one coordinate can be omitted.
unique=np.unique(intensity,axis=0)
powers=(1<<np.arange(28,dtype=np.uint32))
small=set()
for i in range(len(unique)):
    dif=(unique[i+1:]!=unique[i])
    lens=dif.sum(axis=1)
    assert min(lens,default=2)>=2
    small.update(map(int,dif[lens==2]@powers))
assert small=={int(powers[i]|powers[j]) for i,j in it.combinations(range(28),2)}
selected=np.arange(27)
assert len(np.unique(unique[:,selected],axis=0))==len(unique)
flat=np.all((allf@faces.T)%3==0,axis=1)
assert sum(flat)==9
flatI=Counter(map(tuple,intensity[flat]))
def Tfrom(q):
    T=np.zeros((7,7),complex)
    for p,a in edges:T[p,a-7]=z**(q[idx[(p,a)]] if (p,a) in idx else 0)
    return T
rng=np.random.default_rng(20261231)
mx=0.;norm_res=0.;entropy=[];purity=[];short=[]
for i in rng.choice(len(allf),100,replace=False):
    T=Tfrom(allf[i])
    H=np.block([[np.zeros((7,7)),T],[T.conj().T,np.zeros((7,7))]])
    K=T@T.conj().T
    assert np.max(abs(abs(K-np.diag(np.diag(K)))-(np.ones((7,7))-np.eye(7))))<1e-12
    L=9*np.eye(7)-K
    # magnetic triangular Laplacian: every diagonal six, edge weights unit modulus
    assert np.linalg.eigvalsh(L).min()>-1e-10
    mx=max(mx,np.max(abs((H@H)[:7,:7]-(9*np.eye(7)-L))))
    lam=np.linalg.eigvalsh(K)/21
    purity.append(float(sum(lam**2))); entropy.append(float(-sum(x*np.log(x) for x in lam if x>1e-12)))
    for p,a in pairs:
        vs=[H[p,u]*H[u,w]*H[w,a] for _,u,w,_ in shortest(p,a)]
        norm_res=max(norm_res,abs(sum(vs)-(H@H@H)[p,a]))
    # short-time probability of three-hop propagation, compare scaled exact unitary
    for dt in [.02,.01]:
        U=expm(-1j*dt*H)
        p,a=pairs[0]
        short.append((dt,float(abs(U[p,a])**2*36/dt**6),int(intensity[i,0])))
# arbitrary triangular ternary links with all A-triangle zero flux lift uniquely, mod Heawood star gauge.
# Relative path phase maps to induced 21 triangular edge coordinates.
tri=np.array([pathvec(through(p,q)) for p,q in it.combinations(range(7),2)])
assert len(np.unique((allf@tri.T)%3,axis=0))==3**8
# Tomographic flatness distinction: intensity may or may not distinguish flat sectors.
flat_sig=set(flatI); nonflat_sig=set(map(tuple,intensity[~flat]))
# Enumerate every rotation system and retain precisely the seven-hexagon tori.
darts=[(u,v) for u in range(14) for v in adj[u]]
dindex={e:i for i,e in enumerate(darts)}
nexts=np.empty((2,42),int)
for i,(u,v) in enumerate(darts):
    j=adj[v].index(u)
    for bit in range(2): nexts[bit,i]=dindex[(v,adj[v][(j+(1 if bit==0 else -1))%3])]
torus_embeddings={}
for bits in range(1<<14):
    P=[nexts[(bits>>v)&1,i] for i,(u,v) in enumerate(darts)]
    seen=set(); loops=[]
    for i in range(42):
        if i in seen:continue
        cur=i;path=[]
        while cur not in seen:seen.add(cur);path.append(darts[cur][0]);cur=P[cur]
        if len(path)!=6:break
        loops.append(canon(pathvec(path+[path[0]])))
    if len(loops)==7:torus_embeddings.setdefault(tuple(sorted(loops)),[]).append(bits)
assert len(torus_embeddings)==8 and all(len(k)==2 for k in torus_embeddings.values())
flatsets=np.array([np.all((allf@np.array(k).T)%3==0,axis=1) for k in torus_embeddings])
assert np.all(flatsets.sum(axis=1)==9)
assert any(np.array_equal(flat,x) for x in flatsets)
membership=flatsets.sum(axis=0)
# Four phase-aware endpoint probes are an information-theoretic lower bound:
# two independent relative phases per probe. Find full-rank minor mod 3.
def rank3(A):
    A=A.copy()%3; r=0
    for c in range(A.shape[1]):
        nz=np.flatnonzero(A[r:,c])
        if not len(nz):continue
        j=r+nz[0];A[[r,j]]=A[[j,r]]
        A[r,:]=(A[r,:]*A[r,c])%3
        for k in range(r+1,len(A)):A[k,:]=(A[k,:]-A[k,c]*A[r,:])%3
        r+=1
        if r==len(A):break
    return r
diff=paths[:,1:]-paths[:,:1]
choose=next(c for c in it.combinations(range(28),4) if rank3(diff[list(c)].reshape(8,8))==8)
assert len(np.unique(phase_diff[:,list(choose)].reshape(len(allf),-1),axis=0))==len(allf)
# Orthogonal path marking emits one qutrit phase state per experiment, with
# the gauge fixed first path treated as phase reference. 28 serial probes.
mark=np.concatenate([np.zeros((len(allf),28,1),int),phase_diff],axis=-1)
overlap=np.prod(np.sum(z**mark,axis=-1)/3,axis=-1)
darkless=np.all(intensity!=0,axis=1)
assert np.max(abs(abs(overlap)**2-np.prod(intensity/9,axis=1)))<1e-12
eig=np.fft.fftn(overlap.reshape((3,)*8)).reshape(-1)
assert np.max(abs(eig.imag))<1e-10 and min(eig.real)>-1e-10
success=float(np.mean(np.sqrt(np.maximum(eig.real,0)))**2)

# Winding-only signature values, all 9 sectors.
result={
 "vertices_edges_faces":[14,21,7],"star_replacement_isomorphic_to_dual":True,
 "nonincident_pairs":len(pairs),"three_path_pairs":int(len(cycles)),
 "distinct_hexagons":len(set(map(canon,cycles))),"facial_opposite_pair_histogram":dict(Counter(facehits)),
 "gauge_sectors":len(allf),"flat_torus_sectors":int(sum(flat)),
 "full_intensity_signatures":len(groups),"intensity_collision_sizes":dict(Counter(groups.values())),
 "flat_intensity_signatures":len(flatI),"flat_nonflat_signature_overlap":len(flat_sig&nonflat_sig),
 "phase_sensitive_signatures":len(allf),
 "minimum_interferometer_count":len(selected),"selected_pairs":[list(pairs[i]) for i in selected],
 "exact_two_coordinate_distinguishing_witnesses":len(small),
 "flat_rotation_systems":sum(map(len,torus_embeddings.values())),
 "unoriented_torus_face_systems":len(torus_embeddings),
 "flux_flat_membership_histogram":dict(Counter(map(int,membership))),
 "pairwise_flat_sector_intersections":(flatsets.astype(int)@flatsets.astype(int).T).tolist(),
 "minimum_phase_sensitive_interferometers":len(choose),
 "four_phase_sensitive_pairs":[list(pairs[i]) for i in choose],

 "darkless_flux_sectors":int(sum(darkless)),
 "darkless_nonflat_flux_sectors":int(sum(darkless & ~flat)),
 "serial_marker_state_max_offdiagonal_overlap_squared":float(max(abs(overlap[1:])**2)),
 "serial_marker_gram_eigenvalue_range":[float(min(eig.real)),float(max(eig.real))],
 "serial_marker_optimal_equal_prior_discrimination":success,
 "serial_marker_flat_nontrivial_overlap_squared":sorted(set(np.prod(intensity[flat & (np.any(allf!=0,axis=1))]/9,axis=1).tolist())),
 "average_shortest_path_intensity_histogram":{str(k):int(v) for k,v in zip(*np.unique(intensity,return_counts=True))},
 "flat_intensity_patterns":[{"flux":allf[i].tolist(),"counts":dict(Counter(map(int,intensity[i]))) } for i in np.where(flat)[0]],
 "square_residual":float(mx),"three_hop_residual":float(norm_res),
 "fano_incidence_state_purity_expected":5/21,"purity_range":[min(purity),max(purity)],
 "sample_entropy_range_nats":[min(entropy),max(entropy)],
 "short_time_max_scaled_error":{str(t):max(abs(a-b) for dt,a,b in short if dt==t) for t in [.02,.01]},
 "uniform_intensity_signature_no_phase":int(sum(np.all(intensity==9,axis=1))),
 "tree_chords":[list(e) for e in chords],
 "face_chains":faces.tolist(),
}
print(json.dumps(result,indent=2))
