"""Intrinsic W33 axis graph, higher ET interpolation, curvature-history QCA, ADM closure and correlated outer erasures."""
import itertools as it, collections as co, math, json, sys
from functools import lru_cache
from fractions import Fraction
from pathlib import Path
import numpy as np
import networkx as nx
import sympy as sy
from scipy.linalg import qr
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import eigsh
out={}
O=np.array([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])%3
I=np.eye(4,dtype=int)
canon=lambda v:tuple(np.array(v)*next(x for x in v if x)%3)
P=sorted({canon(v) for v in it.product(range(3),repeat=4) if any(v)});ix={v:i for i,v in enumerate(P)}
lines=sorted({tuple(sorted({ix[canon(tuple((a*np.array(v)+b*np.array(w))%3))] for a,b in it.product(range(3),repeat=2) if a or b})) for v,w in it.combinations(P,2) if np.array(v)@O@w%3==0})
ls=[set(l) for l in lines]
def inv(A):
 n=len(A);a=np.column_stack([A,np.eye(n,dtype=int)])%3
 for j in range(n):
  k=next(k for k in range(j,n) if a[k,j]);a[[j,k]]=a[[k,j]];a[j]=a[j]*a[j,j]%3
  for k in range(n):
   if k!=j:a[k]=(a[k]-a[k,j]*a[j])%3
 return a[:,n:]
axes=[];pairs=[]
for i,j in it.combinations(range(40),2):
 if ls[i]&ls[j]:continue
 B=np.array([P[k] for k in lines[i][:2]+lines[j][:2]]).T;A=B@np.diag([1,1,2,2])@inv(B)%3
 assert np.array_equal(A@A%3,I) and np.array_equal(A.T@O@A%3,-O%3)
 axes.append(A);pairs.append((i,j))
A=np.array(axes);G=nx.Graph();G.add_nodes_from(range(len(A)))
for i in range(len(A)):
 v=(A[i]@A[i+1:]+A[i+1:]@A[i])%3
 for j in np.flatnonzero(~v.any(axis=(1,2))):G.add_edge(i,i+1+int(j))
tri=[tuple(sorted(c)) for c in nx.enumerate_all_cliques(G) if len(c)==3]
maxcl=list(nx.find_cliques(G));quad=[tuple(sorted(c)) for c in maxcl if len(c)==4]
assert (len(A),G.number_of_edges(),len(tri),len(quad))==(540,2430,1080,135)
assert co.Counter(map(len,maxcl))=={3:540,4:135}
sp=[]
def rec(covered,chosen):
 if len(covered)==40:sp.append(tuple(sorted(chosen)));return
 i=min(set(range(40))-covered)
 for j,l in enumerate(ls):
  if i in l and not covered&l:rec(covered|l,chosen+[j])
rec(set(),[]);assert len(sp)==36
cts=co.Counter();centers=co.Counter();context=co.Counter();extend=co.Counter()
extendable={tuple(sorted(t)) for q in quad for t in it.combinations(q,3)}
assert len(extendable)==540
for t in tri:
 J=A[t[0]]@A[t[1]]@A[t[2]]%3;assert np.array_equal(J@J%3,-I%3)
 spread=tuple(sorted({next(j for j,l in enumerate(ls) if {i,ix[canon(tuple(J@v%3))]}<=l) for i,v in enumerate(P)}))
 assert spread in sp
 ss=tuple(sorted(sum((pairs[i] for i in t),())))
 assert len(set(ss))==6 and set(ss)<=set(spread)
 cts[spread]+=1;context[ss]+=1;extend[spread]+=int(t in extendable)
 centers[min(tuple(J.ravel()),tuple((-J%3).ravel()))]+=1
assert set(cts.values())=={30} and set(extend.values())=={15} and len(context)==1080 and len(centers)==36
key={min(tuple(a.ravel()),tuple((-a%3).ravel())):i for i,a in enumerate(A)}
perms=[]
for v in P:
 v=np.array(v);T=(I+np.outer(v,v@O))%3;Ti=(I-np.outer(v,v@O))%3
 perms.append([key[min(tuple((T@a@Ti%3).ravel()),tuple((-T@a@Ti%3).ravel()))] for a in A])
def orbsize(items):
 left=set(items);out=[]
 while left:
  s=left.pop();todo=[s];seen={s}
  while todo:
   u=todo.pop()
   for p in perms:
    v=tuple(sorted(p[i] for i in u))
    if v not in seen:seen.add(v);todo.append(v)
  left-=seen;out.append(len(seen))
 return sorted(out)
orbits=[orbsize([(i,) for i in G]),orbsize([tuple(sorted(e)) for e in G.edges]),orbsize(tri),orbsize(quad)]
assert orbits==[[540],[810,1620],[540,540],[135]]
# All axes form a finite graph; a rank-free energy favors occupancy3 iff onsite penalty > reward.
energies={}
for l in [Fraction(1,2),Fraction(1),Fraction(2)]:
 e=[-d+l*int(d%3!=0) for d in range(5)]
 energies[str(l)]=[d for d in range(5) if e[d]==min(e)]
assert energies=={'1/2':[4],'1':[3,4],'2':[3]}
T=nx.Graph();T.add_nodes_from(range(len(tri)));bucket=co.defaultdict(list)
for i,t in enumerate(tri):
 for e in it.combinations(t,2):bucket[e].append(i)
for a in bucket.values():
 if len(a)==2:T.add_edge(*a)
components=co.Counter(map(len,nx.connected_components(T)));assert components=={1:540,4:135}
# Two-axis moves connect triangles sharing one axis; Perron state then invariant, not unique classical selection.
T2=nx.Graph();T2.add_nodes_from(T)
byaxis=co.defaultdict(list)
for i,t in enumerate(tri):
 for a in t:byaxis[a].append(i)
for v in byaxis.values():T2.add_edges_from(it.combinations(v,2))
assert nx.is_connected(T2)
# Frobenius trace linear independence of four anticommuting involutions; fifth would be volume, symplectic.
q=quad[0];words=[]
for mask in range(16):
 B=I.copy()
 for j in range(4):
  if mask>>j&1:B=B@A[q[j]]%3
 words.append(B)
assert np.array_equal(np.array([[np.trace(a@b)%3 for b in words] for a in words])%3,np.diag([np.trace(a@a)%3 for a in words]))
assert all(np.trace(a@a)%3 for a in words)
assert np.array_equal(words[-1].T@O@words[-1]%3,O)
out['axis']=dict(axes=len(A),edges=G.number_of_edges(),triangles=len(tri),quadruples=len(quad),spreads=len(sp),triangles_per_spread=30,extendable_per_spread=15,distinct_six_context_sets=len(context),group_orbits=orbits,rank_energy_minima=energies,single_axis_move_components=dict(components),two_axis_move_connected=True,axis_pairs=pairs,triangle_labels=tri,quadruple_labels=quad,spread_labels=sp,scope='intrinsic antisymplectic involutions up to sign; choice of primitive involutions, centered equal exchanges and onsite penalty supplied; not spontaneous dimension of actual universe')
print('axis passed',flush=True)
# 2. Exact multi-error locality through larger concatenation levels.
@lru_cache(None)
def wt(v):return sum(k!=0 for k in v)
def rotcanon(a):return min(a[r:]+a[:r] for r in range(3))
@lru_cache(None)
def orb(n,q,w):
 if n==0:return ((q,),) if int(q!=0)<=w else ()
 rows=[(0,0,0),(1,1,1),(2,2,2)] if q==0 else [(0,q,(-q)%3)]
 res=set()
 for r in rows:
  mins=[(2**(n-1) if k else 0) for k in r]
  if sum(mins)>w:continue
  pools=[orb(n-1,k,w-sum(mins)+mins[j]) for j,k in enumerate(r)]
  for a,b,c in it.product(*pools):
   if wt(a)+wt(b)+wt(c)<=w:res.add(sum(rotcanon((a,b,c)),()))
 return tuple(sorted(res))
@lru_cache(None)
def errs(n,w):
 if n==0:return ((0,),) if w==0 else ((0,),(1,),(2,))
 res=set()
 for a in range(w+1):
  for b in range(w-a+1):
   for x,y,z in it.product(errs(n-1,a),errs(n-1,b),errs(n-1,w-a-b)):
    res.add(sum(rotcanon((x,y,z)),()))
 return tuple(sorted(res))
@lru_cache(None)
def chars(v,e):
 if not any(e):return 3**((len(v)-1)//2),0
 if len(v)==1:return [(1,0),(0,1),(-1,-1)][v[0]*e[0]%3]
 m=len(v)//3;v=[v[i*m:(i+1)*m] for i in range(3)];e=[e[i*m:(i+1)*m] for i in range(3)];aa=bb=0
 for r in range(3):
  a,b=1,0
  for j in range(3):
   c,d=chars(v[(j+r)%3],e[j]);a,b=a*c-b*d,a*d+b*c-b*d
  aa+=a;bb+=b
 return aa,bb
cert=[]
for n,t in [(4,2),(4,3),(5,2)]:
 V=orb(n,1,2**n+3*t);E=errs(n,t);den=3**((3**n-1)//2)
 mat=[list(row) for e in E for row in zip(*(tuple(Fraction(k,den) for k in chars(v,e)) for v in V))]
 y=np.tile([1.,0.],len(E));af=np.array(mat,dtype=float)
 Q,R,p=qr(af,pivoting=True,mode='economic');rank=int(np.count_nonzero(abs(np.diag(R))>1e-9))
 sel=p[:rank].tolist();AA=sy.Matrix([[row[j] for j in sel] for row in mat]);yy=sy.Matrix([int(x) for x in y]);sol=AA.gauss_jordan_solve(yy)[0];assert AA*sol==yy
 assert sorted(set(wt(v) for v in V))==[2**n+3*i for i in range(t+1)]
 cert.append(dict(level=n,sites=3**n,distance=2**n,errors=t,optimal_weight=2**n+3*t,error_orbits=len(E),available_orbits=len(V),selected_rank=rank,nonzero_orbits=sum(x!=0 for x in sol),coefficients=[dict(v=list(V[j]),c=str(c)) for j,c in zip(sel,sol) if c]))
out['clock']=dict(certificates=cert,scope='exact rational upper bounds matching previous moment lower bound; not all correctable orders or levels')
print('clock passed',[(r['sites'],r['errors'],r['optimal_weight'],r['nonzero_orbits']) for r in cert],flush=True)
# 3. Local dynamical Z2 gauge field and curvature as temporal cancellation defect.
# Open 2x2 plaquette: vertices 0 lower-left,1 x,2 y,3 xy, directed edges.
edges=[(0,1),(2,3),(0,2),(1,3)]
def maps(bits):
 s=1-2*np.array(bits);A=np.zeros((4,4),int);B=A.copy()
 for i,(u,v) in enumerate(edges):
  (A if i<2 else B)[v,u]=s[i]
 F=(A+B)%3;J=np.eye(4,dtype=int);Z=np.zeros((4,4),int)
 M=np.block([[F,J],[J,Z]])%3;Mi=np.block([[Z,J],[J,-F]])%3
 return A,B,M,Mi
def gauge(bits,v,g):
 b=tuple((bits[i]+g[u]+g[w])%2 for i,(u,w) in enumerate(edges))
 return b,(v*np.tile(1-2*np.array(g),2))%3
def step(bits,v):return bits,maps(bits)[2]@v%3
def flux(bits):return (-1)**sum(bits)
curv=co.Counter();noncommute=0
v=np.eye(8,dtype=int)[0]
for bits in it.product(range(2),repeat=4):
 A,B,M,Mi=maps(bits);assert np.array_equal(M@Mi%3,np.eye(8,dtype=int))
 D=(A@B+B@A)%3;C=(M@M+np.eye(8,dtype=int)+Mi@Mi)%3
 assert np.array_equal(C,np.kron(np.eye(2,dtype=int),D)%3)
 assert bool(D.any())==(flux(bits)==1)
 curv[(flux(bits),int(np.count_nonzero(D)))]+=1
 for g in it.product(range(2),repeat=4):
  b0,v0=gauge(bits,v,g);b1,v1=step(b0,v0);b2,v2=gauge(*step(bits,v),g)
  assert b1==b2 and np.array_equal(v1,v2)
  # all basis labels, not just tested source, gauge covariance of M
  S=np.diag(np.tile(1-2*np.array(g),2));assert np.array_equal(maps(b0)[2]@S%3,S@M%3)
 flip=tuple([1-bits[0]]+list(bits[1:]));noncommute+=int(not np.array_equal(maps(flip)[2]@v%3,M@v%3))
assert noncommute==16
# Gauge invariant group averaged initial state: one nonzero source excitation fixes global sign.
bits=(1,0,0,0);initial={}
for g in it.product(range(2),repeat=4):
 b0,v0=gauge(bits,v,g);initial[(b0,tuple(v0))]=1/4
assert len(initial)==16 and abs(sum(abs(c)**2 for c in initial.values())-1)<1e-12
# Electric e^-i theta X on edge0 followed by two conditional QCA steps, exact sparse amplitudes.
records=[]
for theta in [0.,.2,math.pi/4,math.pi/2]:
 psi=co.defaultdict(complex)
 for (b0,v0),c in initial.items():
  for flip,amp in [(0,math.cos(theta)),(1,-1j*math.sin(theta))]:
   b=tuple([b0[0]^flip]+list(b0[1:]));M=maps(b)[2];v1=tuple(M@M@np.array(v0)%3)
   psi[b,v1]+=c*amp
 joint=np.zeros((2,2))
 for (b,v0),c in psi.items():
  joint[int(flux(b)==1),int(v0[3]!=0)]+=abs(c)**2
 assert np.max(abs(joint-np.diag([math.cos(theta)**2,math.sin(theta)**2])))<1e-12
 for (b,v0),c in psi.items():
  for g in it.product(range(2),repeat=4):
   b1,v1=gauge(b,np.array(v0),g);assert abs(psi[b1,tuple(v1)]-c)<1e-12
 records.append(dict(theta=theta,joint_flux_occupancy=joint.tolist()))
out['gauge_history']=dict(plaquette_configurations=16,curvature_defect_census={str(k):v for k,v in curv.items()},gauss_covariance_tests=256,electric_flip_noncommuting_configs=noncommute,coherent_flux_matter_correlation=records,scope='local controlled qutrit QCA plus Z2 electric qubit rotation; pi-flux exact cancellation, opposite flux creates diagonal history term; gauge invariant state, no continuum gravity or full nonabelian field theory')
print('gauge passed',flush=True)
# 4. Continuum ADM coefficient selection from normal-normal bracket, flat spectral exact tests.
N=17;x=np.arange(N)*2*np.pi/N;x,y,z=np.meshgrid(x,x,x,indexing='ij')
def grad(f,i):
 k=np.fft.fftfreq(N,1/N);sh=[1]*3;sh[i]=N
 return np.fft.ifft(1j*k.reshape(sh)*np.fft.fft(f,axis=i),axis=i).real
def mean(f):return float(np.mean(f))
# Random smooth trig lapses and tensor momentum; test integration by parts and coefficient identity.
rng=np.random.default_rng(20261214)
def field():
 return sum(float(rng.normal())*np.cos(k[0]*x+k[1]*y+k[2]*z+float(rng.uniform(0,2*np.pi))) for k in [(1,0,0),(0,1,0),(1,1,0),(0,0,1),(1,0,1)])
checks=[]
for _ in range(8):
 f,g=field(),field();p=np.zeros((3,3,N,N,N))
 for i in range(3):
  for j in range(i,3):p[i,j]=p[j,i]=field()
 tr=sum(p[i,i] for i in range(3))
 v=np.array([f*grad(g,j)-g*grad(f,j) for j in range(3)])
 D=-2*sum(mean(v[j]*grad(p[i,j],i)) for i,j in it.product(range(3),repeat=2))
 B=2*sum(mean(v[j]*grad(tr,j)) for j in range(3))
 DD=np.array([[f*grad(grad(g,i),j)-g*grad(grad(f,i),j) for j in range(3)] for i in range(3)])
 for a,b,c in [(1.,-.5,1.),(2.,-1.,.5),(1.,0.,1.),(1.,-.5,.6)]:
  actual=2*c*sum(mean((a*p[i,j]-(a+2*b)*tr*int(i==j))*DD[i,j]) for i,j in it.product(range(3),repeat=2))
  predicted=a*c*D+c*(a+2*b)*B
  assert abs(actual-predicted)<1e-9
  checks.append(dict(a=a,b=b,c=c,bracket=actual,momentum=D,trace_anomaly=B,closure_residual=actual-D))
rows=np.array([[q['momentum'],q['trace_anomaly']] for q in checks[::4]])
assert np.linalg.matrix_rank(rows)==2
# Scalar cone independently normalized to1; solve ac=1,c(a+2b)=0.
assert np.max(abs(np.array([q['closure_residual'] for q in checks if q['a']*q['c']==1 and q['a']+2*q['b']==0])))<1e-9
# Kinetic supermetric eigenvalues: five traceless +a, one normalized trace a+3b=-a/2.
out['gravity']=dict(flat_spectral_tests=checks,independent_coefficients_rank=2,conditions=['a*c=1','a+2*b=0'],kinetic_signature='(5+,1-) for a>0',TT_speed_squared='a*c',scope='known ADM coefficient recovery within supplied local quadratic metric momentum + scalar curvature ansatz, continuum derivation, flat-slice spectral tests; no microscopic derivation or quantum constraint closure')
print('gravity passed',flush=True)
# 5. Optimize actual correlated block erasures with conjugated outer [[9,1,4]].
prior=Path(__file__).resolve().parents[1]/'data'/'toe_20261214_centered_history_ET_family.json'
pat=np.array(json.loads(prior.read_text())['gauge']['encoded_QCA_two_fault']['rejection_patterns'],dtype=np.int64)
assert pat.shape==(256,) and pat.sum()==334886400
# QCA on eight logical coordinates and a spectator. Transform outer code by three updates.
n=9;M=np.eye(n,dtype=int);site=lambda x,y:(x%2)*2+(y%2)
for _ in range(3):
 for x,y in it.product(range(2),repeat=2):M[4+site(x+1,y)]=(M[4+site(x+1,y)]+M[site(x,y)])%3
 for x,y in it.product(range(2),repeat=2):M[4+site(x,y+1)]=(M[4+site(x,y+1)]+(1 if x==0 else 2)*M[site(x,y)])%3
 M[:8]=M[np.r_[4:8,0:4]]
Mi=inv(M)
def partitions(left):
 if not left:yield ();return
 a=left[0]
 for b,c in it.combinations(left[1:],2):
  rem=tuple(x for x in left if x not in (a,b,c))
  for tail in partitions(rem):yield ((a,b,c),)+tail
parts=list(partitions(tuple(range(9))));assert len(parts)==280
coeff=np.array(list(it.product(range(3),repeat=4)));maskpow=2**np.arange(9);maskset=np.arange(256)
def evaluate(S,l,trans=True):
 V=(coeff@S+l)%3
 X=V@M.T%3 if trans else V;Z=V@Mi%3 if trans else V
 masks=np.unique(np.r_[(X!=0)@maskpow,(Z!=0)@maskpow]);masks=masks[masks<256]
 bad=np.any((maskset[:,None]&masks[None,:])==masks[None,:],axis=1)
 return int(pat@bad.astype(int)),bad,int(min(np.count_nonzero(X,axis=1).min(),np.count_nonzero(Z,axis=1).min()))
res=[];best=None;worst=None;baseline=None
for triples in parts:
 for s1,s2 in it.product([1,2],repeat=2):
  S=np.zeros((4,9),int);l=np.zeros(9,int)
  for i,(t,sign) in enumerate(zip(triples,(1,s1,s2))):
   S[i,list(t)]=1;S[3,list(t)]=sign*np.array([0,1,2])%3
   l[list(t)]=np.array([0,1,2])*i*sign%3
  assert not (S@S.T%3).any() and not (S@l%3).any() and l@l%3==1
  val,bad,dist=evaluate(S,l)
  r=dict(triples=triples,signs=[1,s1,s2],failed_options=val,output_distance=dist,bad_masks=np.flatnonzero(bad).tolist(),S=S.tolist(),logical=l.tolist())
  res.append(val)
  if best is None or val<best['failed_options']:best=r
  if worst is None or val>worst['failed_options']:worst=r
  if triples==((0,1,2),(3,4,5),(6,7,8)) and s1==s2==1:
   baseline=r;baseline['untransformed_failed_options']=evaluate(S,l,False)[0]
assert len(res)==1120
# Verify best exact erasure criterion with direct stabilizer rank on each subset.
S=np.array(best['S']);l=np.array(best['logical']);SX=S@M.T%3;SZ=S@Mi%3;LX=l@M.T%3;LZ=l@Mi%3
def rank(A):
 A=A.copy()%3;r=0
 for j in range(A.shape[1]):
  ks=np.flatnonzero(A[r:,j])
  if not len(ks):continue
  k=r+ks[0];A[[r,k]]=A[[k,r]];A[r]=A[r]*A[r,j]%3
  for i in range(r+1,len(A)):A[i]=(A[i]-A[i,j]*A[r])%3
  r+=1
  if r==len(A):break
 return r
for mask in range(256):
 E=[i for i in range(8) if mask>>i&1]
 bad=rank(np.vstack([SX[:,E],LX[E]]))>rank(SX[:,E]) or rank(np.vstack([SZ[:,E],LZ[E]]))>rank(SZ[:,E])
 assert bad==(mask in best['bad_masks'])
out['outer']=dict(candidates=len(res),best=best,worst=worst,baseline=baseline,zero_failure_candidates=res.count(0),best_ties=res.count(min(res)),cost_histogram={int(k):int(v) for k,v in co.Counter(res).items()},best_leading_failure_coefficient=str(Fraction(best['failed_options'],6400)),baseline_leading_failure_coefficient=str(Fraction(baseline['failed_options'],6400)),scope='outer code on nine blocks with ninth spectator; known block erasure only, actual conjugated output stabilizers; previous ideal decoder pair census, not noisy syndrome circuit or arbitrary nonClifford output recovery')
print('outer passed',best['failed_options'],baseline['failed_options'],worst['failed_options'],flush=True)

# 6. Exact rank-changing Hamiltonian on intrinsic axis cliques, with no fixed rank.
groups=[ [()],[(i,) for i in G],[],[],[],[],quad]
for e in G.edges:
 e=tuple(sorted(e));groups[2 if len(bucket[e])==1 else 3].append(e)
for t in tri:groups[5 if t in extendable else 4].append(t)
sizes=np.array(list(map(len,groups)));ranks=np.array([len(g0[0]) for g0 in groups])
assert sizes.tolist()==[1,540,1620,810,540,540,135]
where={tuple(c):i for i,group in enumerate(groups) for c in group}
counts=np.zeros((7,7),int)
for c,i in where.items():
 for j in range(len(c)):
  k=where[c[:j]+c[j+1:]];counts[i,k]+=1;counts[k,i]+=1
assert not (counts%sizes[:,None]).any()
B=counts/np.sqrt(sizes[:,None]*sizes[None,:])
phase=[]
for lam in [.5,1.,2.,5.,10.]:
 for hop in [.01,.05,.2]:
  H=np.diag(-ranks+lam*(ranks%3!=0))-hop*B
  ev,V=np.linalg.eigh(H);p0=V[:,0]**2
  phase.append(dict(penalty=lam,hopping=hop,ground_energy=float(ev[0]),rank3_probability=float(p0[4]+p0[5]),extendable_probability=float(p0[5]),mean_rank=float(p0@ranks),orbit_probabilities=p0.tolist()))
out['axis'].update(rank_changing_hamiltonian=dict(orbit_sizes=sizes.tolist(),orbit_ranks=ranks.tolist(),incidence_counts=counts.tolist(),phase=phase,scope='Perron ground state invariant under transvections, rank may concentrate near3 but no unique classical axis choice; supplied energy and hopping'))
# 7. Sparse tensor lifting of ET certificates to all larger levels for fixed error order.
old=json.loads(prior.read_text())['clock']['multi_error_level3']
base={0:[(orb(3,1,8)[0],Fraction(1))]}
for row in old:
 base[row['errors']]=[(tuple(x['v']),Fraction(x['coefficient'])) for x in row['orbit_total_coefficients']]
def cp(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[0],a[1]-b[1]
@lru_cache(None)
def response(n,q,t,e):
 if not q:return (Fraction(1),Fraction(0))
 if n==3:
  den=3**13;v0=(Fraction(0),Fraction(0))
  for v,c in base[t]:
   x,y=chars(v,tuple(q*a%3 for a in e));v0=add(v0,(c*x/den,c*y/den))
  return v0
 m=len(e)//3;ee=[e[i*m:(i+1)*m] for i in range(3)]
 ans=(Fraction(0),Fraction(0))
 for r in range(3):
  a,b=ee[(r+1)%3],ee[(r+2)%3]
  for i in range(t+1):
   aa=response(n-1,q,i,a)
   if i:aa=sub(aa,response(n-1,q,i-1,a))
   for j in range(t+1-i):
    bb=response(n-1,(-q)%3,j,b)
    if j:bb=sub(bb,response(n-1,(-q)%3,j-1,b))
    ans=add(ans,cp(aa,bb))
 return ans[0]/3,ans[1]/3
lift=[]
for n in [3,4,5]:
 for t in [1,2,3]:
  E=errs(n,t)
  for e in E:
   assert response(n,1,t,e)==(1,0)
  lift.append(dict(level=n,errors=t,orbit_tests=len(E),optimal_weight=2**n+3*t))
out['clock'].update(recursive_lift=lift,theorem='for each fixed t with optimal base certificate at level n0, sparse tensor differences lift optimum to all n>=n0; proven t<=3 all n>=3; t=1 also n2')
# 8. Temporal defect in the actually evolving gauge field: sparse state-vector echo.
def advance(psi,theta,back=False):
 ans=co.defaultdict(complex)
 for (b,v),c in psi.items():
  if back:v=tuple(maps(b)[3]@np.array(v)%3)
  for flip,amp in [(0,math.cos(theta)),(1,(1j if back else -1j)*math.sin(theta))]:
   b1=tuple([b[0]^flip]+list(b[1:]));v1=v if back else tuple(maps(b1)[2]@np.array(v)%3)
   ans[b1,v1]+=c*amp
 return {k:v for k,v in ans.items() if abs(v)>1e-14}
def shift(psi,v):return {(b,tuple((np.array(w)+v)%3)):c for (b,w),c in psi.items()}
def history(psi,theta,v):
 for direction in [False]:
  for _ in range(2):psi=advance(psi,theta,direction)
 psi=shift(psi,v)
 for _ in range(2):psi=advance(psi,theta,True)
 psi=shift(psi,v)
 for _ in range(2):psi=advance(psi,theta,True)
 psi=shift(psi,v)
 for _ in range(2):psi=advance(psi,theta)
 return psi
echo=[]
source=np.eye(8,dtype=int)[0]
for theta in [0.,.05,.1,.2,math.pi/4,math.pi/2]:
 target={}
 for (b,v),c in initial.items():
  A0,B0,M0,Mi0=maps(b);D0=(M0@M0+np.eye(8,dtype=int)+Mi0@Mi0)%3
  target[b,tuple((np.array(v)+D0@source)%3)]=c
 psi=history(initial,theta,source)
 norm=sum(abs(c)**2 for c in psi.values());assert abs(norm-1)<1e-10
 overlap=sum(np.conj(c)*psi.get(k,0) for k,c in target.items())
 if theta==0:assert abs(overlap-1)<1e-12
 echo.append(dict(theta=theta,static_history_fidelity=float(abs(overlap)**2),support=len(psi)))
assert any(r['static_history_fidelity']<.99 for r in echo)
out['gauge_history'].update(dynamical_history_echo=echo,echo_scope='bare covariant X-history product on gauge-invariant initial state; not gauge-invariant observable itself; static relation fails generally when electric links evolve')


# 9. Every ternary spread induces the binary doily via complementary circles.
A=np.array(axes)  # restore axis array after gauge-link matrices used the same local name
classes=co.defaultdict(lambda:[[],[]])
for t in tri:
 J=A[t[0]]@A[t[1]]@A[t[2]]%3
 spread=tuple(sorted({next(j for j,l in enumerate(ls) if {i,ix[canon(tuple(J@v%3))]}<=l) for i,v in enumerate(P)}))
 six=set(sum((pairs[i] for i in t),()))
 classes[spread][int(t in extendable)].append(tuple(sorted(set(spread)-six)))
part=[{0,*p} for p in it.combinations(range(1,6),2)]
duads=list(it.combinations(range(6),2))
def match(left):
 if not left:yield ();return
 a=left[0]
 for b in left[1:]:
  for tail in match(tuple(x for x in left if x not in (a,b))):yield ((a,b),)+tail
ms=list(match(tuple(range(6))))
duadcircles=[tuple(i for i,p in enumerate(part) if (a in p)==(b in p)) for a,b in duads]
synthemecircles=[tuple(i for i,p in enumerate(part) if all((a in p)!=(b in p) for a,b in m)) for m in ms]
assert len(duadcircles)==len(synthemecircles)==15
assert all((not set(a)&set(b))==(d0 in m) for a,d0 in zip(duadcircles,duads) for b,m in zip(synthemecircles,ms))
def incidence(points,cls):
 g=nx.Graph();g.add_nodes_from([('p',i) for i in points],color=0)
 for c,cl in enumerate(cls):
  for j,b in enumerate(cl):
   g.add_node(('b',c,j),color=c+1);g.add_edges_from((('b',c,j),('p',i)) for i in b)
 return g
target=incidence(range(10),[duadcircles,synthemecircles]);bridge=[]
for S,bs in classes.items():
 assert len(set(bs[0]+bs[1]))==30
 assert co.Counter(co.Counter(t for b in bs[0]+bs[1] for t in it.combinations(b,3)).values())=={1:120}
 assert all(co.Counter(co.Counter(p for b in cl for p in it.combinations(b,2)).values())=={2:45} for cl in bs)
 assert co.Counter(len(set(a)&set(b)) for a in bs[0] for b in bs[1])=={0:45,2:180}
 m=nx.algorithms.isomorphism.GraphMatcher(incidence(S,bs),target,node_match=lambda a,b:a['color']==b['color'])
 assert m.is_isomorphic()
 Q=nx.Graph();Q.add_nodes_from((i,j) for i in range(2) for j in range(15))
 Q.add_edges_from(((0,i),(1,j)) for i,a in enumerate(bs[0]) for j,b in enumerate(bs[1]) if not set(a)&set(b))
 assert Q.number_of_edges()==45 and set(dict(Q.degree()).values())=={3} and nx.diameter(Q)==4
 # GQ(2,2) incidence axiom: for nonincident point and line, unique collinear point on line.
 for i,j in it.product(range(15),repeat=2):
  if Q.has_edge((0,i),(1,j)):continue
  assert sum(bool(set(Q[(0,i)])&set(Q[p])) for p in Q[(1,j)])==1
 bridge.append(dict(spread=list(S),line_to_partition={str(i):sorted(part[m.mapping[('p',i)][1]]) for i in S},maximal_triples_complement=bs[0],extendable_triples_complement=bs[1],duad_labels=[duads[m.mapping[('b',0,i)][2]] for i in range(15)],syntheme_labels=[ms[m.mapping[('b',1,i)][2]] for i in range(15)]))
out['axis'].update(binary_doily_bridge=dict(spreads_verified=len(bridge),Steiner_parameters=[3,4,10],circle_classes=[15,15],each_class_pair_lambda=2,cross_disjoint_edges=45,incidence='W(3,2) duad-syntheme doily',certificates=bridge,scope='combinatorial derived geometry, not Hilbert space embedding or conversion of qutrit dynamics into qubits'))
print('binary doily bridge passed',len(bridge),flush=True)

def enc(x):return x.item() if isinstance(x,np.generic) else str(x)
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2,default=enc)+'\n')
