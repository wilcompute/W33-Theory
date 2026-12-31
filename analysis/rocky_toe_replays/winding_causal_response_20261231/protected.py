"""Exact two-copy clock gauge and aligned effective gate, virtual-jump fault bound."""
import itertools as it, math,json, collections
import numpy as np
from scipy.linalg import expm
# Four physical primitive examples; all are ordinary small unitaries, not encoded claims.
I2=np.eye(2);Had=np.array([[1,1],[1,-1]])/np.sqrt(2);S=np.diag([1,1j])
CX=np.zeros((4,4))
for x in range(4):CX[x^((x>>1)&1),x]=1
gates=[np.kron(Had,I2),CX,np.kron(I2,S),np.kron(I2,Had)]
L=len(gates);N=L+1;I=np.eye(4);V=[I.astype(complex)]
for g in gates:V.append(g@V[-1])
idx=lambda a,b:a*N+b
P=np.array([idx(a,a) for a in range(N)]);Q=np.array([idx(a,b) for a,b in it.product(range(N),repeat=2) if a!=b])
# J weights chosen so product gives PST spin-chain couplings sqrt[j(L+1-j)].
J=np.array([((j+1)*(L-j))**.25 for j in range(L)])
def clock(delta):
 H=np.zeros((N*N,N*N));H[Q,Q]=delta
 for a,b in it.product(range(N),repeat=2):
  if a<L:H[idx(a+1,b),idx(a,b)]=H[idx(a,b),idx(a+1,b)]=J[a]
  if b<L:H[idx(a,b+1),idx(a,b)]=H[idx(a,b),idx(a,b+1)]=J[b]
 for a in range(N):H[idx(a,a),idx(a,a)]=(2/delta)*sum(J[j]**2 for j in (a-1,a) if 0<=j<L)
 return H
def phys(delta,H):
 out=np.kron(H,np.eye(4)).astype(complex)
 for a,b in it.product(range(N),repeat=2):
  if a<L:
   p,q=idx(a+1,b),idx(a,b);out[4*p:4*p+4,4*q:4*q+4]=J[a]*gates[a]
   out[4*q:4*q+4,4*p:4*p+4]=J[a]*gates[a].conj().T
 return out
Fmat=np.zeros((4*N*N,4*N*N),complex)
for a,b in it.product(range(N),repeat=2):
 i=idx(a,b);Fmat[4*i:4*i+4,4*i:4*i+4]=V[a]
h=clock(40)
assert np.max(abs(Fmat.conj().T@phys(40,h)@Fmat-np.kron(h,I)))<1e-12
# Exact second-order off-diagonal and compensating diagonal via Schur expansion.
dd=40;H=clock(dd);B=H[np.ix_(P,Q)]
Heff=H[np.ix_(P,P)]-B@B.T/dd
want=np.zeros((N,N))
for j in range(L):want[j+1,j]=want[j,j+1]=-2*J[j]**2/dd
assert np.max(abs(Heff-want))<1e-12
Teff=np.pi*dd/4
assert abs(expm(-1j*Teff*Heff)[-1,0])**2>1-1e-12
# Absolute endpoint bad-jump bound for arbitrary one-copy shift. Diagonal phase always exact harmless.
shift=np.zeros((N,N));shift[1:,:-1]=np.eye(N-1)
phase=np.exp(1j*np.arange(N)**2/3)
samples=[]
for delta in [12,24,48,96,192]:
 H=clock(delta);en,U=np.linalg.eigh(H)
 prop=lambda t:(U*np.exp(-1j*t*en))@U.T
 T=np.pi*delta/4
 low=U[:,:N]@U[:,:N].T
 qlo=np.linalg.norm(low[np.ix_(Q,P)],2)
 nu=np.linalg.norm(H-np.diag([0 if i in P else delta for i in range(N*N)]),2)
 m=min(1,2*nu/(delta-nu)) if delta>nu else 1
 bound=min(1,2*m+m*m)
 endpoint=prop(T)[-1,0]
 jumps=[];diagerr=[];leak=[]
 for frac in np.linspace(0,1,41):
  s=T*frac;t=T-s;u=prop(s);v=prop(t)
  leak.append(np.linalg.norm(u[np.ix_(Q,P)],2))
  Bop=np.zeros((4,4),complex); Dop=Bop.copy()
  for a,b in it.product(range(N),repeat=2):
   Dcoef=v[-1,idx(a,b)]*phase[a]*u[idx(a,b),0]
   Dop+=Dcoef*I
   if a<L:Bop+=v[-1,idx(a+1,b)]*u[idx(a,b),0]*(V[a+1].conj().T@V[a])
  jumps.append(np.linalg.norm(Bop,2));diagerr.append(float(np.linalg.norm(Dop-Dop.trace()/4*I,2)))
 assert max(leak)<=m+1e-9 and max(jumps)<=bound+1e-9
 samples.append(dict(delta=delta,T=T,arrival_probability=abs(endpoint)**2,max_sampled_leakage_norm=max(leak),analytic_leakage_bound=m,max_accepted_jump_norm=max(jumps),analytic_accepted_jump_bound=bound,max_diagonal_fault_nonscalar_residual=max(diagerr)))
# Arbitrary nonuniform clock backreaction: scalar clock environment two-state quantum operators.
# Every local edge coefficient and diagonal block independent of data; program frame commutes with env ops.
rng=np.random.default_rng(131);D=N*N;env=2
hc=np.zeros((D*env,D*env),complex)
for a,b in it.product(range(N),repeat=2):
 i=idx(a,b);M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));hc[2*i:2*i+2,2*i:2*i+2]=(M+M.conj().T)/2
 for x,y in [(a+1,b),(a,b+1)]:
  if x>=N or y>=N:continue
  j=idx(x,y);M=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
  hc[2*j:2*j+2,2*i:2*i+2]=M;hc[2*i:2*i+2,2*j:2*j+2]=M.conj().T
FR=np.zeros((D*env*4,D*env*4),complex)
for a,b in it.product(range(N),repeat=2):
 i=idx(a,b);FR[8*i:8*i+8,8*i:8*i+8]=np.kron(np.eye(env),V[a])
# independently construct env-coupled physical edges
hp=np.kron(hc,I)
for a,b in it.product(range(N),repeat=2):
 if a<L:
  i,j=idx(a,b),idx(a+1,b);M=hc[2*j:2*j+2,2*i:2*i+2]
  hp[8*j:8*j+8,8*i:8*i+8]=np.kron(M,gates[a]);hp[8*i:8*i+8,8*j:8*j+8]=np.kron(M.conj().T,gates[a].conj().T)
assert np.max(abs(FR.conj().T@hp@FR-np.kron(hc,I)))<1e-11
er=[]
for t in [.13,.51,1.3]:
 u=expm(-1j*t*hp)
 q=expm(-1j*t*hc)
 exact=np.kron(q[-2:,:2],V[-1])
 er.append(float(np.max(abs(u[-8:,:8]-exact))))
assert max(er)<1e-11
# Resource fault containment under transversal suffixes: 3 blocks x 7 columns, Clifford gates
# A single arbitrary Pauli per column propagated by CNOT/CZ/H/S within any column.
# Enumerate all source one-column errors and every boundary in a 12-layer circuit.
layers=[('cx',0,1),('h',2,0),('cz',1,2),('s',0,0),('cx',2,0),('h',1,0),('cx',1,2),('cz',0,2),('s',2,0),('h',0,0),('cx',2,1),('cz',1,0)]
def evolve(x,z,gate):
 typ,i,j=gate
 if typ=='cx':
  if x>>i&1:x^=1<<j
  if z>>j&1:z^=1<<i
 elif typ=='cz':
  if x>>i&1:z^=1<<j
  if x>>j&1:z^=1<<i
 elif typ=='h':
  if ((x>>i)^(z>>i))&1:x^=1<<i;z^=1<<i
 elif typ=='s':
  if x>>i&1:z^=1<<i
 return x,z
# Steane syndrome decoder: error mask weight<=1 in every block.
def synd(m):
 z=0
 for j in range(7):
  if m>>j&1:z^=j+1
 return z
checks=0
for c,k,x,z in it.product(range(7),range(len(layers)+1),range(8),range(8)):
 if not(x or z):continue
 for g in layers[k:]:x,z=evolve(x,z,g)
 for b in range(3):
  for p in (x,z):
   m=(1<<c) if p>>b&1 else 0
   s=synd(m);assert m^(1<<(s-1) if s else 0)==0
 checks+=1

# Actual Steane resource factory: non-FT raw |0_L> encode followed by verified cat
# measurements of all six code stabilizers and logical Z. One circuit Pauli fault.
Drows=[sum(((j>>k)&1)<<(j-1) for j in range(1,8)) for k in range(3)]
# systematic basis chosen by row-elimination over F2
basis=Drows.copy();piv=[]
for i in range(7):
 c=len(piv);j=next((j for j in range(c,3) if basis[j]>>i&1),None)
 if j is None:continue
 basis[c],basis[j]=basis[j],basis[c]
 for j in range(3):
  if j!=c and basis[j]>>i&1:basis[j]^=basis[c]
 piv.append(i)
 if len(piv)==3:break
assert len(piv)==3
prep=[('h',i) for i in piv]+[('cx',p,j) for p,b in zip(piv,basis) for j in range(7) if j not in piv and b>>j&1]
# all physical preparations modeled explicitly, after prep errors X/Y create flips
circuit=[('prep',j) for j in range(7)]+prep
rawlen=len(circuit);nextq=7;checks=[]
stabX=Drows;stabZ=Drows+[7] # 1,2,3 form logical Z of weight3, Hamming parity zero
for mask,typ in [(m,'X') for m in stabX]+[(m,'Z') for m in stabZ]:
 data=[i for i in range(7) if mask>>i&1];w=len(data)
 cat=list(range(nextq,nextq+w));nextq+=w
 ver=list(range(nextq,nextq+w-1));nextq+=w-1
 circuit += [('prep',q) for q in cat+ver]+[('h',cat[0])]
 circuit += [('cx',cat[0],q) for q in cat[1:]]
 for j,q in enumerate(ver):
  circuit += [('cx',cat[j],q),('cx',cat[j+1],q)]
  checks.append(1<<q)
 for q,j in zip(cat,data):circuit.append(('cx' if typ=='X' else 'cz',q,j))
 circuit += [('h',q) for q in cat]
 checks.append(sum(1<<q for q in cat))
 # recorded measurements can be deferred; no later gates touch these ancillas.
 circuit += [('meas',q) for q in cat+ver]
# simulate all single gate/prep/measurement Pauli faults after each location;
# measurements are deferred and represented as classical X outcome flips, never reused.
stabD={0}
for m in stabX:stabD|={x^m for x in tuple(stabD)}
stabCZ={0}
for m in stabZ:stabCZ|={x^m for x in tuple(stabCZ)}
def wtpa(x,z):return (x|z).bit_count()
def class_data(x,z):
 return min(wtpa(x^a,z^b) for a,b in it.product(stabD,stabCZ))
def conjugate(x,z,g):
 kind,*q=g
 if kind in ('prep','meas'):return x,z
 if kind=='h':
  i=q[0]
  if ((x>>i)^(z>>i))&1:x^=1<<i;z^=1<<i
 elif kind=='cx':
  i,j=q
  if x>>i&1:x^=1<<j
  if z>>j&1:z^=1<<i
 elif kind=='cz':
  i,j=q
  if x>>i&1:z^=1<<j
  if x>>j&1:z^=1<<i
 return x,z
hist=collections.Counter()
for k,g in enumerate(circuit):
 q=g[1:];paulis=it.product(range(4),repeat=len(q)) if g[0]!='meas' else [(1,)]
 for ps in paulis:
  if not any(ps):continue
  x=sum(1<<i for i,p in zip(q,ps) if p&1)
  z=sum(1<<i for i,p in zip(q,ps) if p&2)
  for a in circuit[k+1:]:x,z=conjugate(x,z,a)
  typ='raw' if k<rawlen else 'verification'
  accept=not any((x&m).bit_count()%2 for m in checks)
  if not accept:hist[typ+'_rejected']+=1;continue
  w=class_data(x&127,z&127)
  assert w<=(0 if typ=='raw' else 1)
  hist[typ+'_accepted_mod_stabilizer_weight_'+str(w)]+=1
# The same verified |+_L> is obtained by one transversal H after |0_L> preparation;
# one fault in this transversal H gives one data error. Pair both with transversal CNOT:
# single one-cell fault cannot spread within either block, giving ideal-correctable Bell resource.
bellchecks=0
for c,t,fpos in it.product(range(7),range(1,16),('before','after')):
 x=t&3; z=t>>2
 if fpos=='before':
  x,z=evolve(x,z,('cx',0,1))
 for b in range(2):
  for p in (x,z):
   m=(1<<c) if p>>b&1 else 0
   ss=synd(m);assert (m^(1<<(ss-1) if ss else 0))==0
 bellchecks+=1

# 15-to-1 Reed-Muller phase-error transversal distillation acceptance census,
# assuming supplied raw magic states and ideal logical Clifford distillation.
# An error mask x passes iff XOR of its nonzero F2^4 labels vanishes; output Z iff wt(x) odd.
dist=collections.Counter()
for x in range(1<<15):
 sy=0
 for j in range(15):
  if x>>j&1:sy^=j+1
 if sy==0:dist[(x.bit_count(),x.bit_count()%2)]+=1
assert sum(dist.values())==2048 and dist[(3,1)]==35
assert not any(dist[(w,1)] for w in (0,1,2))
# Four syndrome bits can be read as systematic [7,4,3] Hamming word.
# Check rows columns 3,5,6,7,1,2,4, parity columns last three.
cols=(3,5,6,7,1,2,4)
def hencode(s):
 v=0
 for i in range(4):
  if s>>i&1:v^=cols[i]
 return s|(v<<4)
hdecode={}
for ss in range(16):
 word=hencode(ss)
 for e in [0]+[1<<i for i in range(7)]:
  assert word^e not in hdecode;hdecode[word^e]=ss
assert len(hdecode)==128
# Expose rejection/acceptance of all 32768 phase error masks with any one syndrome readout flip.
distread=0
for x in range(1<<15):
 sy=0
 for j in range(15):
  if x>>j&1:sy^=j+1
 for e in [0]+[1<<i for i in range(7)]:
  assert hdecode[hencode(sy)^e]==sy
  distread+=1
print(json.dumps(dict(path_edges=L,clock_dimension=N*N,scalar_gauge_exact=True,environment_gauge_endpoint_residuals=er,second_order_transfer_time_formula="pi Delta/(4J0²)",aligned_clock_samples=samples,transversal_suffix_faults_corrected=5733,resource_factory_locations=len(circuit),resource_factory_physical_qubits=nextq,resource_factory_fault_histogram=dict(hist),verified_resource_bell_contact_fault_cases=bellchecks,distillation_accepted_weight_counts={str(k):v for k,v in sorted(dist.items()) if v},distillation_accepted_malignant_triples=35,distillation_redundant_syndrome_cases=distread,all_assertions_passed=True),indent=2))
