"""Tetrahedral PG(3,2), eight Heawood toroidal face systems and flux partition ranks."""
from itertools import combinations,permutations,product
from collections import Counter,deque
import json
import numpy as np
A=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
edges=[(p,7+a) for a,s in enumerate(A) for p in sorted(s)]
adj=[[] for _ in range(14)]
for u,v in edges:adj[u].append(v);adj[v].append(u)
seen={0};queue=deque([0]);tree=set()
while queue:
 u=queue.popleft()
 for v in adj[u]:
  if v not in seen:seen.add(v);queue.append(v);tree.add(tuple(sorted((u,v))))
chords=[e for e in edges if e not in tree];idx={e:i for i,e in enumerate(chords)}
def pathvec(path):
 v=np.zeros(8,dtype=int)
 for u,w in zip(path,path[1:]):
  a,b=(u,w) if u<7 else (w,u)
  if (a,b) in idx:v[idx[a,b]]+=1 if u<7 else -1
 return v
def canon(v):return min(tuple(v),tuple(-v))
def cyc_canon(v):
 v=tuple(v);w=v[::-1]
 return min([v[i:]+v[:i] for i in range(len(v))]+[w[i:]+w[:i] for i in range(len(w))])
darts=[(u,v) for u in range(14) for v in adj[u]]
dindex={e:i for i,e in enumerate(darts)}
nexts=np.empty((2,42),int)
for i,(u,v) in enumerate(darts):
 j=adj[v].index(u)
 for bit in range(2):nexts[bit,i]=dindex[(v,adj[v][(j+(1 if bit==0 else -1))%3])]
tori={}
for bits in range(1<<14):
 P=[nexts[(bits>>v)&1,i] for i,(u,v) in enumerate(darts)]
 seen=set();loops=[]
 for i in range(42):
  if i in seen:continue
  cur=i;path=[]
  while cur not in seen:seen.add(cur);path.append(darts[cur][0]);cur=P[cur]
  if len(path)!=6:break
  loops.append(cyc_canon(path))
 if len(loops)==7:tori.setdefault(tuple(sorted(loops)),[]).append(bits)
assert len(tori)==8 and all(len(v)==2 for v in tori.values())
tori=sorted(tori)
face=np.array([[pathvec(list(c)+[c[0]]) for c in t] for t in tori])
def rank(A,p):
 A=np.array(A,dtype=int)%p
 if A.ndim!=2:return 0
 r=0
 for c in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,c])
  if not len(nz):continue
  j=nz[0]+r;A[[r,j]]=A[[j,r]]
  A[r,:]=A[r,:]*pow(int(A[r,c]),-1,p)%p
  for k in range(r+1,len(A)):A[k,:]=(A[k,:]-A[k,c]*A[r,:])%p
  r+=1
  if r==len(A):break
 return r
def bases(p):
 allf=np.array(list(product(range(p),repeat=8)))
 flat=[allf[np.all((allf@F.T)%p==0,axis=1)] for F in face]
 bb=[]
 for fs in flat:
  b=[]
  for f in fs:
   if rank(b+[f],p)>len(b):b.append(f)
  assert len(b)==2
  bb.append(b)
 return np.array(bb)
def partmask(s):return sum(1<<i for i in s)
partitions=[tuple(c) for c in combinations(range(8),4) if 0 in c]
rankcensus={}
part_ranks={}
for p in [2,3,5]:
 b=bases(p)
 rankcensus[p]={k:dict(Counter(rank(b[list(c)].reshape(-1,8),p) for c in combinations(range(8),k))) for k in range(1,9)}
 part_ranks[p]=[(rank(b[list(c)].reshape(-1,8),p),rank(b[[i for i in range(8) if i not in c]].reshape(-1,8),p)) for c in partitions]
# Graph automorphisms preserve or exchange the bipartition.
coll=[]
for p in permutations(range(7)):
 ss=[{p[x] for x in a} for a in A]
 if all(a in A for a in ss):coll.append(p+tuple(7+A.index(a) for a in ss))
assert len(coll)==168
pol=None
for p in permutations(range(7)):
 # p maps original points to block indices; for original block a, image
 # neighbors are the three block indices containing its image point.
 bsets=[{j for j,s in enumerate(A) if u in s} for u in range(7)]
 ss=[{p[x] for x in a} for a in A]
 if all(s in bsets for s in ss):
  pol=tuple(7+j for j in p)+tuple(bsets.index(s) for s in ss);break
assert pol is not None and {tuple(sorted((pol[u],pol[v]))) for u,v in edges}==set(edges)
full=coll+[tuple(pol[x] for x in p) for p in coll]
def torsperm(g):return tuple(tori.index(tuple(sorted(cyc_canon([g[v] for v in c]) for c in t))) for t in tori)
gt=[torsperm(g) for g in full]
assert len(set(gt))==336
def pm(g,c):
 new=set(g[i] for i in c)
 if 0 not in new:new=set(range(8))-new
 return tuple(sorted(new))
Pacts=[tuple(partitions.index(pm(t,c)) for c in partitions) for t in gt]
def orbit_indices(acts,n):
 seen=set();orbits=[]
 for i in range(n):
  if i in seen:continue
  orb={act[i] for act in acts};orbits.append(sorted(orb));seen|=orb
 return orbits
# Match transitive G-sets by exact stabilizer equality at selected origins.
Vacts=full
Eacts=[tuple(edges.index(tuple(sorted((g[u],g[v])))) for u,v in edges) for g in full]
def intertwine(acts1,orb,acts2):
 a=orb[0];stab1={i for i,g in enumerate(acts1) if g[a]==a}
 candidates=[b for b in range(len(acts2[0])) if stab1=={i for i,g in enumerate(acts2) if g[b]==b}]
 assert candidates
 b=candidates[0];out={}
 for g,h in zip(acts1,acts2):
  j,k=g[a],h[b]
  assert j not in out or out[j]==k
  out[j]=k
 assert len(set(out.values()))==len(orb)
 assert all(out[g[j]]==h[out[j]] for g,h in zip(acts1,acts2) for j in orb)
 return out
for orb in orbit_indices(Pacts,35):
 if len(orb)==21:
  Emap=intertwine(Pacts,orb,Eacts)
 else:
  Vmap=intertwine(Pacts,orb,Vacts)
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
def snf(M):
 S=smith_normal_form(sp.Matrix(np.asarray(M).tolist()),domain=ZZ)
 return tuple(abs(int(S[i,i])) for i in range(min(S.shape)) if S[i,i])
integ=[]
for F in face:
 # integer kernel via rational RREF; denominators must be one or need primitive saturation
 bb=sp.Matrix(F.tolist()).nullspace()
 assert all(x.q==1 for b in bb for x in b)
 integ.append(np.array([list(b) for b in bb],dtype=int))
integ=np.array(integ)
assert all(snf(F)==(1,)*6 for F in face)
rank_smith={}
for k in range(1,9):
 rank_smith[k]=Counter(snf(integ[list(c)].reshape(-1,8)) for c in combinations(range(8),k))
# Embed chord coefficients into physical divergence-free cycle chains.
B=np.zeros((14,21),int)
for j,(u,v) in enumerate(edges):B[u,j]=1;B[v,j]=-1
chi=[edges.index(e) for e in chords]; ti=[j for j,e in enumerate(edges) if j not in chi]
def cyclelift(v):
 v=np.array(v,dtype=int)
 y=sp.Matrix(B[:,ti].tolist()).gauss_jordan_solve(sp.Matrix((-B[:,chi]@v).tolist()))[0]
 assert all(x.q==1 for x in y)
 out=np.zeros(21,int);out[chi]=v;out[ti]=np.array(y,dtype=int).ravel()
 assert np.all(B@out==0)
 return out
normals={}
for j,c in enumerate(partitions):
 if j not in Emap:continue
 for k,S in enumerate([c,[i for i in range(8) if i not in c]]):
  bb=sp.Matrix(integ[list(S)].reshape(-1,8).tolist()).nullspace()
  assert len(bb)==1
  v=bb[0];mul=sp.ilcm(*[x.q for x in v]);v=np.array(v*mul,dtype=int).ravel()
  v//=np.gcd.reduce(abs(v));out=cyclelift(v);normals[j,k]=out
# for two normals of same partition compare support, distinguished edge.
assert len(set(canon(v) for v in normals.values()))==42
assert all(np.count_nonzero(v)==16 and set(abs(v))=={0,1,2} for v in normals.values())
assert all(normals[j,0][e]==normals[j,1][e]==0 and np.count_nonzero(normals[j,0]*normals[j,1])==12 for j,e in Emap.items())
lab=next(p for p in permutations(range(1,8)) if all(np.bitwise_xor.reduce([p[i] for i in a])==0 for a in A))
lines=[]
def vertex_line(v):
 if v<7:return {8,lab[v],8^lab[v]}
 return {lab[x] for x in A[v-7]}
def edge_line(e):
 u,v=e;p=lab[u];x=lab[next(q for q in sorted(A[v-7]) if q!=u)]
 return {p,8^x,8^x^p}
plines={j:vertex_line(v) for j,v in Vmap.items()}
plines.update({j:edge_line(edges[e]) for j,e in Emap.items()})
assert len(set(map(frozenset,plines.values())))==35
assert set(map(frozenset,plines.values()))=={frozenset((a,b,a^b)) for a,b in combinations(range(1,16),2)}
errors=[]
for i,j in combinations(range(35),2):
 x=(len(set(partitions[i])&set(partitions[j]))%2==0)
 y=bool(plines[i]&plines[j])
 if x!=y:errors.append((i,j))
# Verify full line-incidence match, not just permutation equivalence.
assert not errors
# Compare graph incidence by partition pairing for the two 7-vertex classes
Qpairs=list(combinations(range(8),2))
Npairs=[(p,7+a) for p in range(7) for a,s in enumerate(A) if p not in s]
Qacts=[tuple(Qpairs.index(tuple(sorted((g[a],g[b])))) for a,b in Qpairs) for g in gt]
Nacts=[tuple(Npairs.index(tuple(sorted((g[a],g[b])))) for a,b in Npairs) for g in full]
assert [len(o) for o in orbit_indices(Qacts,28)]==[28]
Nmap=intertwine(Qacts,list(range(28)),Nacts)
# Explicit six-bit linear Klein map to three-qubit real/imaginary projective Pauli labels.
pairs4=list(combinations(range(4),2))
def plucker(L):
 a,b=sorted(L)[:2];return sum(((((a>>i)&1)*((b>>j)&1)^((a>>j)&1)*((b>>i)&1))<<k) for k,(i,j) in enumerate(pairs4))
def canonical_mask(s):
 m=partmask(s);return m^(255 if m&128 else 0)
M={canonical_mask(c):plucker(plines[i]) for i,c in enumerate(partitions)}
# Extend linearly from six independent singular inputs.
lin={0:0}
for a,b in sorted(M.items()):
 if a in lin:assert lin[a]==b
 else:lin.update({a^x:b^y for x,y in list(lin.items())})
assert len(lin)==64 and len(set(lin.values()))==64
def quad6(v):return ((v&1)*((v>>5)&1)^((v>>1)&1)*((v>>4)&1)^((v>>2)&1)*((v>>3)&1))
assert all(quad6(b)==(a.bit_count()//2)%2 for a,b in lin.items())
keys=sorted(lin)
assert all(lin[a^b]==lin[a]^lin[b] for a in keys for b in keys)
assert all((quad6(lin[a]^lin[b])^quad6(lin[a])^quad6(lin[b]))==((a&b).bit_count()%2) for a in keys for b in keys)
# Tetrahedral packets from the graph vertex stabilizer.
v0=0;j0=next(j for j,v in Vmap.items() if v==v0)
stab=[i for i,g in enumerate(full) if g[v0]==v0]
assert len(stab)==24
c=partitions[j0];cp=tuple(i for i in range(8) if i not in c)
fix=[i for i in stab if {gt[i][v] for v in c}==set(c)]
assert len(fix)==12
# Both four-packets are transitive under the index-two subgroup, and
# restriction of the whole stabilizer to one induced tetrahedron's labels via
# equivariant perfect matching with second packet realizes ordinary S4.
orb0={gt[i][c[0]] for i in fix};orb1={gt[i][cp[0]] for i in fix}
assert orb0==set(c) and orb1==set(cp)
fixed0={i for i in fix if gt[i][c[0]]==c[0]}
mates=[v for v in cp if {i for i in fix if gt[i][v]==v}==fixed0]
assert len(mates)==1
mate={gt[i][c[0]]:gt[i][mates[0]] for i in fix}
assert len(mate)==4
tlabels={v:k for k,p in enumerate(c) for v in [p,mate[p]]}
perm4=[]
for i in stab:
 p=tuple(tlabels[gt[i][v]] for v in c)
 assert all(tlabels[gt[i][mate[v]]]==p[k] for k,v in enumerate(c))
 perm4.append(p)
 parity=sum(p[a]>p[b] for a,b in combinations(range(4),2))%2
 assert (i not in fix)==bool(parity)
assert len(set(perm4))==24
# Residual index-seven quotient: test all rank7/8 over p=7, and exact Smith invariants.
p7=Counter(rank(integ[list(c)].reshape(-1,8),7) for c in combinations(range(8),4))
assert p7=={7:70}
# For full-rank halves, the quotient is Z/7 and sign of functional immaterial.
# Their two halves carry distinct mod-seven normals because all 8 generate Z^8.
all7=np.array(list(product(range(7),repeat=2)))
norm7={}
def modnull(A,p):
 A=np.array(A,dtype=int)%p;r=0;piv=[]
 for col in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,col])
  if not len(nz):continue
  j=r+nz[0];A[[j,r]]=A[[r,j]]
  A[r]=A[r]*pow(int(A[r,col]),-1,p)%p
  for k in range(len(A)):
   if k!=r:A[k]=(A[k]-A[k,col]*A[r])%p
  piv.append(col);r+=1
 free=[i for i in range(A.shape[1]) if i not in piv]
 out=[]
 for j in free:
  x=np.zeros(A.shape[1],int);x[j]=1
  for i,k in enumerate(piv):x[k]=-A[i,j]%p
  out.append(x)
 return out
for j,c in enumerate(partitions):
 for k,S in enumerate([c,[i for i in range(8) if i not in c]]):
  bb=modnull(integ[list(S)].reshape(-1,8),7);assert len(bb)==1
  norm7[j,k]=bb[0]
 assert rank([norm7[j,0],norm7[j,1]],7)==2

# Four fermions, eight Majoranas. Fix even fermion parity to obtain dimension 8.
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1.,-1.]).astype(complex)
def kronlist(xs):
 a=np.array([[1]],complex)
 for x in xs:a=np.kron(a,x)
 return a
maj=[kronlist([Z]*j+[a]+[I]*(3-j)) for j in range(4) for a in [X,Y]]
assert all(np.array_equal(a@b+b@a,2*np.eye(16) if i==j else np.zeros((16,16))) for i,a in enumerate(maj) for j,b in enumerate(maj))
EV=[i for i in range(16) if i.bit_count()%2==0]
def op(mask):
 ls=[i for i in range(8) if mask>>i&1]
 M=np.eye(16,dtype=complex)
 for i in ls:M=M@maj[i]
 return (1j**(len(ls)*(len(ls)-1)//2))*M[np.ix_(EV,EV)]
ops={a:op(a) for a in keys}
assert all(np.array_equal(M,M.conj().T) for M in ops.values())
assert all(np.array_equal(M@M,np.eye(8)) for M in ops.values())
gram=np.array([[np.trace(ops[a]@ops[b]).real for b in keys] for a in keys])
assert np.array_equal(gram,8*np.eye(64))
for a,b in product(keys,repeat=2):
 assert np.array_equal(ops[a]@ops[b],(-1)**((a&b).bit_count()%2)*ops[b]@ops[a])
# All bilinears plus one quartic generate every nonidentity even product via
# commutator adding labels whenever their polar product is one.
bil={canonical_mask(c) for c in Qpairs};quart={canonical_mask(c) for c in partitions}
assert len(bil)==28 and len(quart)==35
def lieclosure(gens):
 S=set(gens)
 while True:
  old=set(S)
  for a,b in combinations(old,2):
   if ((a&b).bit_count()%2):S.add(a^b)
  if S==old:return S
assert len(lieclosure(bil))==28
assert len(lieclosure(bil|{min(quart)}))==63
# Exact checks on the tori integer lattice and 7-primary obstructions.
assert rank_smith[4]=={(1,)*7:42,(1,)*7+(7,):28}
assert all(all(x==1 for x in t) for k,ctr in rank_smith.items() if k!=4 for t in ctr)
assert all((part_ranks[p][j]==(7,7) if j in Emap else part_ranks[p][j]==(8,8)) for p in [2,3,5] for j in range(35))
assert len({tuple(v*pow(int(v[np.flatnonzero(v)[0]]),-1,7)%7) for v in norm7.values()})==70
# Translation Hamiltonian sum over all nonzero shifts in each two-dimensional
# torus winding module. Fourier energy N^2 times number of active modules.
# Count eigenvalues by binomial inversion of annihilator subset sizes.
import math
spectra={}
for N in [2,3,7,9,14]:
 spectra[N]={}
 for typ in ["edge","vertex"]:
  b=[math.comb(4,k)*N**(8-2*k) for k in range(4)]
  b.append(N if typ=="edge" else math.gcd(7,N))
  exact=[0]*5
  for k in range(4,-1,-1):exact[k]=b[k]-sum(math.comb(j,k)*exact[j] for j in range(k+1,5))
  assert sum(exact)==N**8 and min(exact)>=0
  spectra[N][typ]={N*N*(4-k):exact[k] for k in range(5)}
# independent direct finite Fourier counting on Z3^8 for actual winding modules.
q3=np.array(list(product(range(3),repeat=8)))
for typ,which in [("edge",next(iter(Emap))),("vertex",next(iter(Vmap)))]:
 active=np.count_nonzero(np.any((q3@integ[list(partitions[which])].reshape(8,8).T).reshape(-1,4,2)%3!=0,axis=2),axis=1)
 assert dict(Counter(9*active))==spectra[3][typ]
result={
 "rotation_systems":2*len(tori),"unoriented_tori":len(tori),
 "tori_face_systems":[[list(c) for c in t] for t in tori],
 "field_rank_census":rankcensus,
 "integer_smith_census":{k:{','.join(map(str,t)):v for t,v in ctr.items()} for k,ctr in rank_smith.items()},
 "mod7_four_tori_rank_census":dict(p7),
 "partition_orbit_sizes":[len(o) for o in orbit_indices(Pacts,35)],
 "collineation_orbit_sizes":[len(o) for o in orbit_indices(Pacts[:168],35)],
 "edges_vertices_equivariant_checks":336*35,
 "pairwise_PG_line_incidence_checks":595,
 "PG_Klein_linear_polar_checks":64*64,
 "partitions":[dict(half=list(c),complement=[i for i in range(8) if i not in c],smith=([1]*7 if j in Emap else [1]*7+[7]),heawood_edge=list(edges[Emap[j]]) if j in Emap else None,heawood_vertex=Vmap.get(j),PG_line=sorted(plines[j]),plucker=plucker(plines[j])) for j,c in enumerate(partitions)],
 "rank7_annihilator_support":16,"rank7_annihilator_count":len(normals),
 "all_70_mod7_normals_distinct":True,
 "mod7_normals":[dict(partition=j,half=k,normal=v.tolist()) for (j,k),v in sorted(norm7.items())],
 "graph_nonincidence_pair_bijections":28,"nonincidence_equivariant_checks":336*28,
 "nonincident_to_toroidal_pairs":[dict(tori=list(c),endpoints=list(Npairs[Nmap[j]]),plucker_class=lin[canonical_mask(c)]) for j,c in enumerate(Qpairs)],
 "tetrahedral_stabilizer":len(stab),"orientation_preserving_subgroup":len(fix),"tetrahedron_halves":[list(c),list(cp)],"tetrahedron_matching":{int(k):int(v) for k,v in mate.items()},
 "winding_translation_spectra":spectra,"majorana_even_sector_dimension":8,"majorana_orthogonal_operator_count":64,"majorana_commutation_checks":64*64,"quadratic_lie_dimension":28,"quadratic_plus_one_quartic_lie_dimension":63
}
# Avoid overwritten variable c in tetrahedron-halves output by reconstructing.
result["tetrahedron_halves"]=[list(partitions[j0]),[i for i in range(8) if i not in partitions[j0]]]
def native(x):
 if isinstance(x,np.integer):return int(x)
 raise TypeError(type(x))
print(json.dumps(result,indent=2,default=native))
