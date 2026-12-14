"""W33/E6 reflection bridge, gauge-invariant temporal curvature, metricity obstruction, invariant outer codes."""
import itertools as it, collections as co, math, json, sys
from pathlib import Path
import numpy as np
import networkx as nx
import sympy as sy
from sympy.combinatorics import Permutation, PermutationGroup
out={}
prior=Path(__file__).resolve().parents[1]/'data'/'toe_20261214_intrinsic_axes_curvature_outer.json'
old=json.loads(prior.read_text())
I=np.eye(4,dtype=int);O=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])%3
def canon(v):
 v=np.array(v)%3;return tuple(v*next(int(x) for x in v if x)%3)
P=sorted({canon(v) for v in it.product(range(3),repeat=4) if any(v)});ix={v:i for i,v in enumerate(P)}
ls=sorted({tuple(sorted({ix[canon((a*np.array(v)+b*np.array(w))%3)] for a,b in it.product(range(3),repeat=2) if a or b})) for v,w in it.combinations(P,2) if np.array(v)@O@w%3==0})
li={frozenset(l):i for i,l in enumerate(ls)}
sp=[frozenset(x) for x in old['axis']['spread_labels']];si={s:i for i,s in enumerate(sp)}
X=nx.Graph();X.add_nodes_from(range(36));X.add_edges_from((i,j) for i,j in it.combinations(range(36),2) if len(sp[i]&sp[j])==4)
assert X.number_of_edges()==270 and all(len(set(X[i])&set(X[j]))==6 for i,j in it.combinations(range(36),2))
def inv(A):return np.array(sy.Matrix(A.tolist()).inv_mod(3)).astype(int)
# Reconstruct the 36 projective complex structures without using prior axis labels.
J2=[np.array(t).reshape(2,2) for t in it.product(range(3),repeat=4) if np.array_equal(np.array(t).reshape(2,2)@np.array(t).reshape(2,2)%3,2*np.eye(2,dtype=int))]
perms=[];Js=[]
for S in sp:
 a,b=sorted(S)[:2];B=np.array([P[k] for k in ls[a][:2]+ls[b][:2]]).T;Bi=inv(B);good=[]
 for U,V in it.product(J2,repeat=2):
  J=B@np.block([[U,np.zeros((2,2),int)],[np.zeros((2,2),int),V]])@Bi%3
  if not np.array_equal(J.T@O@J%3,2*O%3):continue
  pp=[ix[canon(J@v%3)] for v in P];lp=[li[frozenset(pp[i] for i in l)] for l in ls]
  if all(lp[j]==j for j in S):good.append((J,lp))
 assert len(good)==2 and good[0][1]==good[1][1] and np.array_equal(good[0][0],-good[1][0]%3)
 J,lp=good[0];Js.append(J.tolist());perms.append([si[frozenset(lp[l] for l in T)] for T in sp])
# 27 cubic-surface lines and E6 root system.
duads=list(it.combinations(range(6),2));C27=nx.Graph();C27.add_nodes_from(range(27))
C27.add_edges_from((i,6+j) for i in range(6) for j in range(6) if i!=j)
C27.add_edges_from((k,12+i) for i,p in enumerate(duads) for k in (*p,*(6+j for j in p)))
C27.add_edges_from((12+i,12+j) for i,j in it.combinations(range(15),2) if not set(duads[i])&set(duads[j]))
assert set(dict(C27.degree()).values())=={10}
for i,j in it.combinations(range(27),2):assert len(set(C27[i])&set(C27[j]))==(1 if C27.has_edge(i,j) else 5)
six=sorted(tuple(sorted(a)) for a in nx.find_cliques(nx.complement(C27)) if len(a)==6);ds=[]
for a,b in it.combinations(six,2):
 if set(a)&set(b):continue
 if all(sum(C27.has_edge(i,j) for j in b)==5 for i in a) and all(sum(C27.has_edge(i,j) for i in a)==5 for j in b):ds.append(frozenset(a+b))
assert len(six)==72 and len(ds)==36
Y=nx.Graph();Y.add_nodes_from(range(36));Y.add_edges_from((i,j) for i,j in it.combinations(range(36),2) if len(ds[i]&ds[j])==4)
gm=nx.algorithms.isomorphism.GraphMatcher(X,Y);assert gm.is_isomorphic();dsmap=[gm.mapping[i] for i in X]
C=2*np.eye(6,dtype=int)
for i,j in [(0,1),(1,2),(2,3),(3,4),(2,5)]:C[i,j]=C[j,i]=-1
roots=set();todo=[tuple(np.eye(6,dtype=int)[i]) for i in range(6)]
while todo:
 a=todo.pop()
 if a in roots:continue
 roots.add(a);v=np.array(a)
 for i in range(6):
  w=v.copy();w[i]-=int(C[i]@v);todo.append(tuple(w))
rts=sorted({min(v,tuple(-np.array(v))) for v in roots});ri={v:i for i,v in enumerate(rts)}
assert len(roots)==72 and len(rts)==36
R=nx.Graph();R.add_nodes_from(range(36));R.add_edges_from((i,j) for i,j in it.combinations(range(36),2) if np.array(rts[i])@C@rts[j]==0)
gm=nx.algorithms.isomorphism.GraphMatcher(X,R);assert gm.is_isomorphic();mp=gm.mapping
for i in X:
 q=np.array(rts[mp[i]])
 for j in X:
  r=np.array(rts[mp[j]]);w=tuple(r-(q@C@r)*q)
  assert mp[perms[i][j]]==ri[min(w,tuple(-np.array(w)))]
W=PermutationGroup([Permutation(p) for p in perms]);assert W.order()==51840
# Base spread neighborhoods select exactly one class of circles, compare to two-qubit doily.
byS={frozenset(x['spread']):x for x in old['axis']['binary_doily_bridge']['certificates']}
classes=co.Counter()
for i,S in enumerate(sp):
 cert=byS[S];circles={frozenset(S&sp[j]) for j in X[i]}
 a={frozenset(c) for c in cert['maximal_triples_complement']};b={frozenset(c) for c in cert['extendable_triples_complement']}
 if circles==a:classes['maximal']+=1
 elif circles==b:classes['extendable']+=1
 else:classes['mixed']+=1
# Check local Kneser adjacency on all 36 vertices.
K=nx.Graph();K.add_nodes_from(range(15));K.add_edges_from((i,j) for i,j in it.combinations(range(15),2) if not set(duads[i])&set(duads[j]))
assert all(nx.is_isomorphic(X.subgraph(list(X[i])),K) for i in X)
# Exceptional outer action on six pentads of synthemes.
def matching(left):
 if not left:yield ();return
 a=left[0]
 for b in left[1:]:
  for tail in matching(tuple(x for x in left if x not in (a,b))):yield ((a,b),)+tail
syn=sorted(matching(tuple(range(6))));synset=[set(x) for x in syn]
pentads=[tuple(c) for c in it.combinations(range(15),5) if len(set.union(*(synset[i] for i in c)))==15]
assert len(pentads)==6
pset={frozenset(c):i for i,c in enumerate(pentads)};ss={frozenset(c):i for i,c in enumerate(syn)}
outer=[]
for p in it.permutations(range(6)):
 s=[ss[frozenset(tuple(sorted((p[a],p[b]))) for a,b in m)] for m in syn]
 outer.append(tuple(pset[frozenset(s[i] for i in c)] for c in pentads))
assert len(set(outer))==720
# A transposition induces three disjoint swaps on pentads.
p0=(1,0,2,3,4,5);a=outer[list(it.permutations(range(6))).index(p0)]
assert all(a[i]!=i and a[a[i]]==i for i in range(6))
# Actual W33 spread stabilizer action: Schreier transversal on all spreads under 40 symplectic transvections.
gp=[]
for v in P:
 v=np.array(v);T=(I+np.outer(v,v@O))%3;pp=[ix[canon(T@w%3)] for w in P]
 gp.append(np.array([li[frozenset(pp[i] for i in l)] for l in ls]))
trans={0:np.arange(40)};todo=[0];stab=[]
while todo:
 i=todo.pop()
 for p in gp:
  t=p[trans[i]];j=si[frozenset(t[l] for l in sp[0])]
  if j not in trans:trans[j]=t;todo.append(j)
  h=np.argsort(trans[j])[t]
  assert frozenset(h[l] for l in sp[0])==sp[0]
  stab.append([sorted(sp[0]).index(h[l]) for l in sorted(sp[0])])
Sg=PermutationGroup([Permutation(p) for p in stab]);assert len(trans)==36 and Sg.order()==720
# Equivariant identification with action of S6 on ten unordered 3+3 partitions.
part=[frozenset([0,*p]) for p in it.combinations(range(1,6),2)]
pin={p:i for i,p in enumerate(part)}
def partcanon(p):return p if 0 in p else frozenset(range(6))-p
target={tuple(pin[partcanon(frozenset(p[i] for i in c))] for c in part) for p in it.permutations(range(6))}
cert=byS[sp[0]];label=cert['line_to_partition'];convert=[pin[partcanon(frozenset(label[str(l)]))] for l in sorted(sp[0])]
actual=set()
for p in Sg.generate_schreier_sims():
 a=[0]*10
 for i,j in enumerate(convert):a[j]=convert[p(i)]
 actual.add(tuple(a))
assert actual==target
# General-prime test: Fq two-component extension, 6 selected eigenlines; complementary circle cardinality only 4 for q=3.
general=[]
for q in [3,7,11,19]:
 assert not any(a*a%q==q-1 for a in range(q))
 general.append(dict(q=q,spread_size=q*q+1,selected_eigenlines=6,complement=q*q-5,inversive_circle_size=q+1,coincidence=q*q-5==q+1))
out['geometry']=dict(spread_double_six_map=dsmap,spread_root_map=[mp[i] for i in X],root_directions=rts,Cartan=C.tolist(),double_sixes=[sorted(x) for x in ds],J_matrices=Js,reflection_permutations=perms,weyl_order=int(W.order()),spread_stabilizer_order=int(Sg.order()),neighbor_circle_class=dict(classes),pentads=pentads,transposition_outer_image=a if False else list(outer[list(it.permutations(range(6))).index(p0)]),prime_controls=general,scope='exact graph and reflection equivalence; six-pentad outer automorphism standard; no canonical continuous E6 gauge dynamics or Hilbert embedding')
print('geometry passed',dict(classes),flush=True)
# 2. Nonabelian temporal curvature and gauge-invariant reference dressing.
# F3^2 regular Q8 action; all GL(2,3) flux ranks also counted.
I2=np.eye(2,dtype=int);U=np.array([[0,1],[2,0]]);V=np.array([[1,1],[1,2]])
assert np.array_equal(U@U%3,2*I2) and np.array_equal(V@V%3,2*I2) and not ((U@V+V@U)%3).any()
G=[I2,2*I2,U,2*U%3,V,2*V%3,U@V%3,2*U@V%3]
gi={tuple(g.ravel()):i for i,g in enumerate(G)}
mul=np.array([[gi[tuple((g@h%3).ravel())] for h in G] for g in G]);iv=np.array([np.flatnonzero(mul[i]==0)[0] for i in range(8)])
assert all(len(set(tuple(g@v%3) for g in G))==8 for v in it.product(range(3),repeat=2) if any(v))
def rank3(a):
 a=np.array(a,dtype=int)%3;r=0
 for j in range(a.shape[1]):
  k=np.flatnonzero(a[r:,j])
  if not len(k):continue
  k=k[0]+r;a[[r,k]]=a[[k,r]];a[r]=a[r]*a[r,j]%3
  for i in range(r+1,len(a)):a[i]=(a[i]-a[i,j]*a[r])%3
  r+=1
  if r==len(a):break
 return r
allgl=[np.array(a).reshape(2,2) for a in it.product(range(3),repeat=4) if rank3(np.array(a).reshape(2,2))==2]
rankc=co.Counter(rank3(I2+g) for g in allgl);assert len(allgl)==48
census=co.Counter()
for a,b,c,d in it.product(range(8),repeat=4):
 # links a=0->1, b=2->3, c=0->2, d=1->3
 p=mul[d,a];q=mul[b,c];W0=mul[iv[p],q];D=(G[p]+G[q])%3
 assert rank3(D)==rank3(I2+G[W0])
 census[(int(W0),rank3(D))]+=1
 # Gauge transformations at source and target preserve covariant defect. Reference r transforms at source.
 for gs,gt in [(2,4),(4,2)]:
  p1=G[gt]@G[p]@G[iv[gs]]%3;q1=G[gt]@G[q]@G[iv[gs]]%3
  r=np.array([1,0]);assert np.array_equal((p1+q1)@G[gs]@r%3,G[gt]@D@r%3)
# Gauge-invariant shift by reference register r: X(D r) on target; source and target rotate together.
# Class-sum electric unitary R(theta)=I+(cos(theta)-1) K^2-i sin(theta) K, K=(L_U+L_-U)/2.
L=np.array([np.eye(8)[mul[g]].T for g in range(8)]) # columns |h> -> |g h>
K0=(L[2]+L[3])/2
assert np.array_equal(K0,K0.T) and np.array_equal(K0@K0@K0,K0)
for g in range(8):
 right=np.eye(8)[mul[:,g]].T
 assert np.array_equal(K0@L[g],L[g]@K0) and np.array_equal(K0@right,right@K0)
nonab=[]
for theta in [0.,.2,math.pi/4,math.pi/2,math.pi]:
 R0=np.eye(8)+(math.cos(theta)-1)*K0@K0-1j*math.sin(theta)*K0
 assert np.max(abs(R0.conj().T@R0-np.eye(8)))<1e-12
 # initial a=-I, b=c=d=I; reference nonzero; controlled forward twice from origin produces target D r.
 joint=np.zeros((2,2))
 for a,amp in enumerate(R0[:,1]):
  D=(G[a]+I2)%3;w=int(a!=1);occ=int(bool((D@np.array([1,0])%3).any()));joint[w,occ]+=abs(amp)**2
 assert np.max(abs(joint-np.diag([((1+math.cos(theta))/2)**2,1-((1+math.cos(theta))/2)**2])))<1e-12
 nonab.append(dict(theta=theta,joint=joint.tolist()))
# Explicit gauge-invariant temporal echo in Z2 using reference qutrit on source.
edges=[(0,1),(2,3),(0,2),(1,3)];I4=np.eye(4,dtype=int);O4=np.zeros((4,4),int)
M={}
for b in it.product(range(2),repeat=4):
 A=O4.copy();B=O4.copy()
 for i,(s,t) in enumerate(edges):(A if i<2 else B)[t,s]=1-2*b[i]
 F=(A+B)%3
 M[b]=(np.block([[F,I4],[I4,O4]])%3,np.block([[O4,I4],[I4,-F]])%3)
def action(b,v,r,g):
 return tuple((b[i]+g[s]+g[t])%2 for i,(s,t) in enumerate(edges)),tuple(np.array(v)*np.tile(1-2*np.array(g),2)%3),r*(1-2*g[0])%3
initial={}
for g in it.product(range(2),repeat=4):
 b,v,r=action((1,0,0,0),np.eye(8,dtype=int)[0],1,g);initial[b,v,r]=.25
assert len(initial)==16
src=np.eye(8,dtype=int)[0]
def update(psi,theta,back=False):
 ans=co.defaultdict(complex)
 for (b,v,r),c in psi.items():
  if back:v=tuple(M[b][1]@v%3)
  for flip,amp in [(0,math.cos(theta)),(1,(1j if back else -1j)*math.sin(theta))]:
   b1=(b[0]^flip,*b[1:]);v1=v if back else tuple(M[b1][0]@v%3);ans[b1,v1,r]+=amp*c
 return {k:c for k,c in ans.items() if abs(c)>1e-14}
def shift(psi):
 return {(b,tuple((np.array(v)+r*src)%3),r):c for (b,v,r),c in psi.items()}
def history(psi,theta):
 for _ in range(2):psi=update(psi,theta)
 psi=shift(psi)
 for _ in range(2):psi=update(psi,theta,True)
 psi=shift(psi)
 for _ in range(2):psi=update(psi,theta,True)
 psi=shift(psi)
 for _ in range(2):psi=update(psi,theta)
 return psi
target={}
for (b,v,r),c in initial.items():
 F,Fi=M[b];D=(F@F+np.eye(8,dtype=int)+Fi@Fi)%3;target[b,tuple((v+D@(r*src))%3),r]=c
echo=[]
for theta in [0.,.05,.1,.2,math.pi/4,math.pi/2]:
 psi=history(initial,theta)
 assert abs(sum(abs(c)**2 for c in psi.values())-1)<1e-10
 for (b,v,r),c in psi.items():
  for g in it.product(range(2),repeat=4):assert abs(psi.get(action(b,v,r,g),0)-c)<1e-12
 ov=sum(np.conj(c)*psi.get(k,0) for k,c in target.items())
 if theta==0:assert abs(ov-1)<1e-12
 echo.append(dict(theta=theta,fidelity=float(abs(ov)**2),support=len(psi)))
out['gauge']=dict(GL2_rank_IplusW=dict(rankc),Q8_flux_configurations=4096,Q8_flux_rank_census={str(k):v for k,v in census.items()},class_electric_measurement=nonab,dressed_Z2_echo=echo,scope='exact gauge-covariant finite field label defect and gauge-invariant reference-controlled Pauli history; Q8 local class-sum electric rotation and gauge-invariant occupancy; not continuum Yang-Mills or gravity')
print('gauge passed',dict(rankc),flush=True)
# 3. W33 curvature susceptibility and metricity obstruction.
VV=np.array([v for v in it.product([0,1,-1],repeat=4) if any(v) and next(x for x in v if x)==1])
spair=lambda a,b:a[0]*b[1]-a[1]*b[0]+a[2]*b[3]-a[3]*b[2]
ee=np.array([(i,j) for i,j in it.combinations(range(40),2) if spair(VV[i],VV[j])%3==0]);ii,jj=ee.T
pairs=list(it.combinations(range(4),2));area=np.array([[VV[i,k]*VV[j,l]-VV[i,l]*VV[j,k] for k,l in pairs] for i,j in ee])
up=list(it.combinations_with_replacement(range(6),2));mup=list(it.combinations_with_replacement(range(4),2))
def pack(M,inds):return np.array([M[i,j] for i,j in inds])
Kcols=np.column_stack([pack(np.outer(a,a),up) for a in area])
assert sy.Matrix(Kcols.tolist()).rank()==20
# Wedge pairing J: exterior square of a 2-form, 6x6 symmetric involution.
J=np.zeros((6,6),int)
for i,(a,b) in enumerate(pairs):
 for j,(c,d) in enumerate(pairs):
  s=(a,b,c,d)
  if len(set(s))==4:J[i,j]=(-1)**sum(s[u]>s[v] for u in range(4) for v in range(u+1,4))
assert np.array_equal(J@J,np.eye(6,dtype=int))
assert not any(a@J@a for a in area)
def wedge2(h):return np.array([[h[i,k]*h[j,l]-h[i,l]*h[j,k] for k,l in pairs] for i,j in pairs])
# derivative at I: K'(h)=h wedge I+I wedge h, rank10.
def tangent(h):
 return np.array([[h[i,k]*int(j==l)+int(i==k)*h[j,l]-h[i,l]*int(j==k)-int(i==l)*h[j,k] for k,l in pairs] for i,j in pairs])
B=[]
for i,j in mup:
 h=np.zeros((4,4),int);h[i,j]=h[j,i]=1;D=tangent(h);assert np.array_equal(D@J+J@D,np.trace(h)*J);B.append(pack(D,up))
B=np.column_stack(B);assert sy.Matrix(B.tolist()).rank()==10
# Linearized closure: delta K J+J delta K proportional J. Among Bianchi tensors kernel has dimension10.
basis=[]
for i,j in up:
 D=np.zeros((6,6),int);D[i,j]=D[j,i]=1
 E=D@J+J@D;E=E-E[0,5]*J
 basis.append(np.r_[pack(E,up),np.trace(D@J)])
assert sy.Matrix(np.column_stack(basis).tolist()).rank()==11
rng=np.random.default_rng(42)
for _ in range(20):
 F=rng.integers(-2,3,(4,4));h=F@F.T+np.eye(4,dtype=int);K=wedge2(h);det=int(sy.Matrix(h.tolist()).det())
 assert np.array_equal(K@J@K,det*J)
# Factorized edge weights: preserve scalar second moment while changing area tensor.
a=28-24*math.sqrt(2)+6*math.sqrt(35-24*math.sqrt(2));b=6*math.sqrt(2)-8;w=np.array([a,b,1,1])[np.count_nonzero(VV,axis=1)-1]
def Kof(w):return area.T@((w[ii]*w[jj])[:,None]*area)
G0=VV.T@(w[:,None]*VV);K0=Kof(w)
assert np.max(abs(K0-180*np.eye(6)))<1e-10
dw=np.zeros(40)
for v0,c0 in [((1,1,0,0),1),((1,-1,0,0),1),((1,0,0,0),-2),((0,1,0,0),-2)]:
 dw[np.flatnonzero(np.all(VV==v0,axis=1))[0]]=c0
assert not (VV.T@(dw[:,None]*VV)).any()
# At k parallel to spatial axis2, transverse pol axes1 and3; K magnetic/electric ratio.
mres=[]
for e in [0,.001,.01,.05,.1]:
 ww=w+e*dw;assert min(ww)>0 and np.max(abs(VV.T@(ww[:,None]*VV)-G0))<1e-10
 K=Kof(ww);assert np.max(abs(K-np.diag(np.diag(K))))<1e-10
 speeds=[K[pairs.index(tuple(sorted((2,j)))),pairs.index(tuple(sorted((2,j))))]/K[pairs.index((0,j)),pairs.index((0,j))] for j in [1,3]]
 mres.append(dict(epsilon=e,scalar_speed_squared=1,gauge_speed_squared=speeds,closure_residual=float(np.linalg.norm(K@J@K-(np.trace(K@J@K@J)/6)*J)/180**2)))
assert abs(mres[-1]['gauge_speed_squared'][0]-mres[-1]['gauge_speed_squared'][1])>1e-4
# Numerical rank of joint derivative of scalar and area tensors at the actual weighted W33 point.
Gcols=np.column_stack([pack(np.outer(v,v),mup) for v in VV]);Dcols=[]
for i in range(40):
 u=np.zeros(40);u[i]=1
 Dcols.append(pack(area.T@((u[ii]*w[jj]+w[ii]*u[jj])[:,None]*area),up))
Dcols=np.column_stack(Dcols);rankD=int(np.linalg.matrix_rank(Dcols,tol=1e-8));rankJoint=int(np.linalg.matrix_rank(np.vstack([Gcols,Dcols]),tol=1e-8))
out['metric']=dict(area_response_rank=20,metric_tangent_rank=10,linear_closure_kernel_dimension=10,nonmetric_directions=10,factorized_area_derivative_rank=rankD,factorized_joint_derivative_rank=rankJoint,scalar_null_area_response_rank=rankJoint-10,perturbations=mres,scope='exact Euclidean constitutive area metric tangent and closure, long-wave spatial Maxwell comparator; explicit scalar-preserving birefringence; no dynamical metric or ADM derivation')
print('metric passed',rankD,rankJoint,mres[-1],flush=True)
# 4. Invariant code obstruction + complete CSS invariant subspace census on eight active blocks.
M=np.eye(8,dtype=int);site=lambda x,y:(x%2)*2+y%2
for x,y in it.product(range(2),repeat=2):M[4+site(x+1,y)]=(M[4+site(x+1,y)]+M[site(x,y)])%3
for x,y in it.product(range(2),repeat=2):M[4+site(x,y+1)]=(M[4+site(x,y+1)]+(1 if x==0 else 2)*M[site(x,y)])%3
M=M[np.r_[4:8,0:4]];Mi=inv(M);I8=np.eye(8,dtype=int);N=(M@M+I8)%3
assert rank3(N)==4 and not (N@N%3).any()
Q=I8.copy();order=None
for t in range(1,13):
 Q=Q@M%3
 if np.array_equal(Q,I8):order=t;break
assert order==12
x=sy.Symbol('x');assert sy.Poly(sy.Matrix(M.tolist()).charpoly(x).as_expr(),x,modulus=3)==sy.Poly((x*x+1)**4,x,modulus=3)
def rref(a):
 a=np.array(a,dtype=int)%3;r=0
 for j in range(a.shape[1]):
  k=np.flatnonzero(a[r:,j])
  if not len(k):continue
  k=k[0]+r;a[[r,k]]=a[[k,r]];a[r]=a[r]*a[r,j]%3
  for i in range(len(a)):
   if i!=r:a[i]=(a[i]-a[i,j]*a[r])%3
  r+=1
  if r==len(a):break
 return tuple(tuple(v) for v in a[:r])
V8=np.array(list(it.product(range(3),repeat=8)),dtype=int);weights=np.count_nonzero(V8,axis=1);maskpow=2**np.arange(8);vmasks=(V8!=0)@maskpow
def spaces(T):
 Z={2:set(),4:set()};ker=[]
 for v in V8[1:]:
  u=(T@v)%3;w=(T@u+v)%3
  if not w.any():ker.append(v);Z[2].add(rref([v,u]))
  else:Z[4].add(rref([v,u,w,T@w%3]))
 Z[4].add(rref(ker[:0]+[v for v in ker if v.any()]))
 assert len(Z[2])==10 and len(Z[4])==91
 return {k:sorted(v) for k,v in Z.items()}
sx=spaces(M);sz=spaces(Mi.T)
pat=np.array(json.loads((prior.parent/'toe_20261214_centered_history_ET_family.json').read_text())['gauge']['encoded_QCA_two_fault']['rejection_patterns'],dtype=np.int64)
assert pat.sum()==334886400
def pure_logical(S,T):
 # kernel T modulo S
 coeff=np.array(list(it.product(range(3),repeat=len(S))))
 stab={tuple(v) for v in coeff@S%3}
 ids=np.flatnonzero(~(V8@T.T%3).any(axis=1))
 return np.array([i for i in ids if tuple(V8[i]) not in stab])
def assess(S,T):
 a=pure_logical(S,T);b=pure_logical(T,S);u=np.r_[a,b];d=int(weights[u].min());masks=np.unique(vmasks[u])
 bad=np.any((np.arange(256)[:,None]&masks[None,:])==masks[None,:],axis=1)
 return d,int(pat@bad.astype(int)),np.flatnonzero(bad).tolist()
results={}
for a,b in [(2,2),(2,4),(4,2)]:
 ds=co.Counter();best=None;cnt=0
 for ss,tt in it.product(sx[a],sz[b]):
  S,T=np.array(ss),np.array(tt)
  if (S@T.T%3).any():continue
  assert rref(S@M.T%3)==ss and rref(T@Mi%3)==tt
  dist,cost,bad=assess(S,T);cnt+=1;ds[dist]+=1
  if best is None or (dist,-cost)>(best['distance'],-best['failed_options']):best=dict(distance=dist,failed_options=cost,SX=S.tolist(),SZ=T.tolist(),bad_masks=bad)
 results[str((a,b))]=dict(k=8-a-b,compatible_codes=cnt,distance_hist=dict(ds),best=best)
# All 1120 original distance-4 layouts across every phase of period12; no invariant [[9,1,4]] possible.
def partitions(left):
 if not left:yield ();return
 a=left[0]
 for b,c in it.combinations(left[1:],2):
  for rest in partitions(tuple(x for x in left if x not in (a,b,c))):yield ((a,b,c),)+rest
M9=np.eye(9,dtype=int);M9[:8,:8]=M;Mi9=inv(M9)
powers=[np.eye(9,dtype=int)];ip=[np.eye(9,dtype=int)]
for _ in range(11):powers.append(powers[-1]@M9%3);ip.append(ip[-1]@Mi9%3)
coeff=np.array(list(it.product(range(3),repeat=4)));h=co.Counter();best=None
for triples in partitions(tuple(range(9))):
 for signs in [(1,1,1),(1,1,2),(1,2,1),(1,2,2)]:
  S=np.zeros((4,9),int);l=np.zeros(9,int)
  for i,(t,sgn) in enumerate(zip(triples,signs)):
   S[i,list(t)]=1;S[3,list(t)]=sgn*np.array([0,1,2])%3;l[list(t)]=i*sgn*np.array([0,1,2])%3
  L=(coeff@S+l)%3;ds=[min(np.count_nonzero(L@p.T%3,axis=1).min(),np.count_nonzero(L@q%3,axis=1).min()) for p,q in zip(powers,ip)]
  d=int(min(ds));h[d]+=1
  if best is None or d>best['minimum_distance']:best=dict(triples=triples,signs=signs,minimum_distance=d,distances=[int(x) for x in ds])
# no-go proof: primary decomposition of invariant isotropic stabilizer with dim8; active component even dimension, spectator component <=1.
out['outer']=dict(characteristic_polynomial='(x^2+1)^4',nilpotent_rank=4,order=order,invariant_CSS=results,nine_block_phase_minimum_distance_hist=dict(h),best_phase_layout=best,scope='all invariant CSS rank pairs on eight blocks (nontrivial ranks even), nine-block invariant one-logical stabilizer necessarily spectator-only, all1120 prior family layouts across12 phases; not full arbitrary outer code search or noisy circuit')
print('outer passed',[(k,v['compatible_codes'],v['distance_hist'],v['best']['failed_options'] if v['best'] else None) for k,v in results.items()],dict(h),flush=True)

# 5. Recover E6 minuscule weights and every trinification root subsystem from W33.
ds=[frozenset(v) for v in out['geometry']['double_sixes']]  # restore after phase-distance loop
# Fundamental endpoint weight in Dynkin coordinates; simple reflection w -> w - w_i C_i.
ws=set();todo=[(1,0,0,0,0,0)]
while todo:
 w0=todo.pop()
 if w0 in ws:continue
 ws.add(w0)
 for i in range(6):todo.append(tuple(np.array(w0)-w0[i]*C[i]))
ws=sorted(ws);assert len(ws)==27
Rin=np.array([rts[mp[i]] for i in range(36)])
supp={frozenset(i for i in range(36) if Rin[i]@w):w for w in ws}
assert len(supp)==27 and set(map(len,supp))=={16}
weight_for_line=[supp[frozenset(i for i in range(36) if l in ds[dsmap[i]])] for l in range(27)]
assert len(set(weight_for_line))==27
W27=np.array(weight_for_line);wix={v:i for i,v in enumerate(weight_for_line)}
assert set(np.unique(Rin@W27.T))=={-1,0,1}
cubics=[t for t in it.combinations(range(27),3) if not W27[list(t)].sum(axis=0).any()]
assert len(cubics)==45 and all(all(C27.has_edge(i,j) for i,j in it.combinations(t,2)) for t in cubics)
assert len({e for t in cubics for e in it.combinations(t,2)})==C27.number_of_edges()
# Weight reflection and double-six membership intertwining.
for i in range(36):
 a=Rin[i]
 for l,w in enumerate(weight_for_line):
  w1=tuple(np.array(w)-(a@w)*(C@a));j=wix[w1]
  assert all((l in ds[dsmap[k]])==(j in ds[dsmap[perms[i][k]]]) for k in range(36))
# W33 line -> nine spread-root directions, three mutually orthogonal A2 subsystems.
a2=set();trin=[]
for l in range(40):
 ids=[i for i,S in enumerate(sp) if l in S];assert len(ids)==9
 comps=sorted(tuple(sorted(v)) for v in nx.connected_components(nx.complement(X.subgraph(ids))))
 assert list(map(len,comps))==[3,3,3]
 a2.update(comps)
 for t in comps:
  rr=Rin[list(t)]
  assert all(abs(a@C@b)==1 for a,b in it.combinations(rr,2))
  assert sy.Matrix(rr.tolist()).rank()==2
  assert all(perms[i][j] in t for i,j in it.product(t,repeat=2))
 support=np.array([[int(bool((Rin[list(t)]@w).any())) for t in comps] for w in W27])
 counts=co.Counter(map(tuple,support));assert counts=={(0,1,1):9,(1,0,1):9,(1,1,0):9}
 sectors=[[int(i) for i in np.flatnonzero(support[:,j]==0)] for j in range(3)]
 # Each active A2 factor generates fundamental or dual fundamental 3-weight orbit; combine to 9.
 for j,sector in enumerate(sectors):
  for k,t in enumerate(comps):
   GG=nx.Graph();GG.add_nodes_from(sector)
   for i in t:
    a=Rin[i]
    for widx in sector:
     w=W27[widx];ww=wix[tuple(w-(a@w)*(C@a))]
     GG.add_edge(widx,ww)
   assert sorted(map(len,nx.connected_components(GG)))==([1]*9 if k==j else [3]*3)
 trin.append(dict(line=l,A2_components=comps,sectors=sectors))
assert len(a2)==120
assert len({tuple(sorted((i,j))) for t in a2 for i,j in it.combinations(t,2)})==360
resolutions=[]
for p in range(40):
 lines0=[l for l in range(40) if p in ls[l]]
 assert len(lines0)==4
 ids=[i for l in lines0 for t in trin[l]['A2_components'] for i in t]
 assert sorted(ids)==list(range(36))
 resolutions.append(lines0)
out['geometry'].update(minuscule_weights_by_cubic_line=weight_for_line,cubic_weight_zero_sum_triples=cubics,all_A2_subsystems=len(a2),trinification_frames=trin,W33_point_root_resolutions=resolutions,weight_reflection_membership_checks=36*27*36,scope='exact discrete root-reflection, minuscule-weight, A2^3 and cubic incidence equivalences; no continuous gauge field, chiral spectrum, couplings or Yukawa mass derivation')
print('27 weights, 45 cubics, 40 trinifications and 40 root resolutions passed',flush=True)


# 6. Objectwise glue: the complement-circle doily is the same fixed-weight doily.
glue=[]
for i,S in enumerate(sp):
 fixed=[j for j,w in enumerate(W27) if Rin[i]@w==0];assert len(fixed)==15
 assert set(fixed)==set(range(27))-set(ds[dsmap[i]])
 neighbors=sorted(X[i]);cert=byS[S]
 circle_to_line={}
 for j in neighbors:
  orth=[j]+[k for k in neighbors if X.has_edge(j,k)]
  candidates=[l for l in fixed if not (Rin[orth]@W27[l]).any()]
  assert len(candidates)==1
  circle_to_line[frozenset(S&sp[j])]=candidates[0]
 assert len(set(circle_to_line.values()))==15
 # Distinct maximal circle labels are exactly duads of the fixed-weight doily.
 assert set(circle_to_line)=={frozenset(t) for t in cert['maximal_triples_complement']}
 fixed_triples={frozenset(t) for t in cubics if set(t)<=set(fixed)}
 assert len(fixed_triples)==15
 mapped={}
 for t in cert['extendable_triples_complement']:
  tt=frozenset(t);tr=frozenset(l for circle,l in circle_to_line.items() if not circle&tt)
  assert tr in fixed_triples;mapped[tt]=tr
 assert set(mapped.values())==fixed_triples
 # Each of ten spread contexts corresponds to a weight-6 disjoint triangle support,
 # with complementary weight-9 grid in GQ(2,2).
 grids=[]
 for l in S:
  h={x for c,x in circle_to_line.items() if l not in c}
  assert len(h)==9
  ht=[t for t in fixed_triples if t<=h]
  assert len(ht)==6 and all(sum(x in t for t in ht)==2 for x in h)
  grids.append(sorted(h))
 glue.append(dict(spread=i,fixed_weight_lines=fixed,maximal_circle_to_line=[dict(circle=sorted(c),line=l) for c,l in circle_to_line.items()],extendable_circle_to_tritangent=[dict(circle=sorted(c),tritangent=sorted(t)) for c,t in mapped.items()],context_grids=grids))
out['geometry'].update(objectwise_doily_glue=glue,glued_doily_count=len(glue),grid_count=36*10)
print('36 objectwise doily glues and 360 grids passed',flush=True)


# 7. Copy-axis concatenation rather than encoding along QCA coordinates.
# Each of 9 spatial copies independently executes identical encoded QCA;
# at every site the 9 copy-index shares form [[9,1,4]]. Identical transversal SUM/SWAP
# maps this outer codespace into itself, implementing the logical spatial QCA.
S=np.zeros((4,9),int)
for i in range(3):S[i,3*i:3*i+3]=1
S[3]=np.tile([0,1,2],3);l=np.kron([0,1,2],[0,1,2])
assert not (S@S.T%3).any() and not (S@l%3).any() and l@l%3==1
# Verify X and Z generator images for all outer stabilizers under actual M.
# Kronecker ordering: 8 spatial sites x 9 shares; block-stabilizer spans I8 tensor S.
SX=np.kron(np.eye(8,dtype=int),S);MX=np.kron(M,np.eye(9,dtype=int));MZ=np.kron(Mi.T,np.eye(9,dtype=int))
assert np.array_equal(MX@SX.T%3,np.kron(M,S.T)%3) and np.array_equal(MZ@SX.T%3,np.kron(Mi.T,S.T)%3)
L=np.kron(np.eye(8,dtype=int),l.reshape(1,9))
assert np.array_equal(MX@L.T%3,np.kron(M,l[:,None])%3)
assert np.array_equal(MZ@L.T%3,np.kron(Mi.T,l[:,None])%3)
# From prior pair census: 0/1 faults in a copy -> correct, 2 -> correct or known erasure,
# >=3 -> arbitrary share (unknown error in accepted block, or known erasure).
# Exhaust all weak compositions of f faults across the nine copies, through f=8.
def allocations(f,n):
 if n==1:yield (f,);return
 for a in range(f+1):
  for tail in allocations(f-a,n-1):yield (a,)+tail
bounds=[]
for f in range(9):
 c=co.Counter()
 for a in allocations(f,9):
  u=sum(x>=3 for x in a);e=sum(x==2 for x in a);c[2*u+e]+=1
 bounds.append(dict(faults=f,max_outer_weighted_errors=max(c),guaranteed=max(c)<4,allocations=sum(c.values())))
assert all(r['guaranteed'] for r in bounds[:6]) and not bounds[6]['guaranteed']
# Construct explicit six-fault rejected outer share from two copies each carrying a
# three-site inner fault equal to logical Z minus one site. All faults at final SWAP gates.
# For the self-dual [[9,1,4]], enumerate pure Z min reps and all one-site syndromes.
vc=(np.array(list(it.product(range(3),repeat=4)))@S+l)%3;rep=next(v for v in vc if np.count_nonzero(v)==4)
support=np.flatnonzero(rep)
def keyZ(v):return tuple(np.r_[S@v,l@v]%3)
dec={}
for i,e in it.product(range(9),range(3)):
 v=np.zeros(9,int);v[i]=e;k=keyZ(v);dec[k[:4]]=k
assert len(dec)==19
bad=rep.copy();bad[support[-1]]=0
k=keyZ(bad);assert k[:4] in dec and (np.array(k)-np.array(dec[k[:4]]))[-1]%3==1
# Two copies in distinct outer triples carrying identical Z_L error are rejected by
# the one-unknown-error decoder (no erasure); distance does not guarantee recovery.
outer=np.zeros(9,int);outer[[0,3]]=1;kk=keyZ(outer)
assert kk[:4] not in dec
out['outer'].update(copy_axis_architecture=dict(copies=9,logical_sites=8,physical_qutrits=8*81,physical_gate_locations=324*9,allocations=bounds,guaranteed_global_faults=5,first_rejected_fault_count=6,inner_witness_sites=support[:-1].tolist(),inner_witness_Z_exponents=rep[support[:-1]].tolist(),outer_bad_copies=[0,3],scope='copy-axis [[81,1,16]] per spatial site, exact transversal logical QCA, ideal inner/outer decoder and previous one/two-fault propagation; six faults can reject, not necessarily unavoidable with optimal soft decoder; no faulty syndrome extraction, prep, loss, nonClifford implementation or infinite-depth threshold'))
print('copy-axis five-global-fault guarantee and six-fault rejected witness passed',flush=True)

def enc(x):return x.item() if isinstance(x,np.generic) else str(x)
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
