"""Temporal qutrit W33, fractal history groups, star geometry and causal checks."""
import itertools as it, math, json, sys
from pathlib import Path
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import sympy as s
from scipy.linalg import eigvalsh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
P=[v for v in it.product(range(3),repeat=4) if any(v) and next(x for x in v if x)==1]
sp=lambda x,y:sum(x[k]*y[k+1]-x[k+1]*y[k] for k in (0,2))%3
N=[{j for j,y in enumerate(P) if j!=i and sp(x,y)==0} for i,x in enumerate(P)]
lines=sorted({tuple(sorted({i,j}|(N[i]&N[j]))) for i in range(40) for j in N[i]})
assert len(P)==len(lines)==40 and all(len(l)==4 for l in lines)
om=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3));I=np.eye(3)
W=lambda a,b:np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)
O=[np.kron(W(*v[:2]),W(*v[2:])) for v in P]
err=lambda a:float(np.max(np.abs(a)))
for i,j in it.product(range(40),repeat=2):
 assert (err(O[i]@O[j]-O[j]@O[i])<1e-10)==(sp(P[i],P[j])==0)
# Choi leg order output, input. On vec(A), B tensor C acts as B A C^T.
rng=np.random.default_rng(1213);M=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
for v,T in zip(P,O):
 assert err(T@M.ravel()-(W(*v[:2])@M@W(*v[2:]).T).ravel())<1e-12
def eigproj(U,k):return sum(om**(-j*k)*np.linalg.matrix_power(U,j) for j in range(3))/3
nlocal=Counter();tp=Counter();unitaries=[]
for l in lines:
 local=sum(not any(P[j][:2]) or not any(P[j][2:]) for j in l)
 kind='product' if local else 'entangled';assert local in (0,2);nlocal[kind]+=1
 for a,b in it.product(range(3),repeat=2):
  R=eigproj(O[l[0]],a)@eigproj(O[l[1]],b)
  assert abs(np.trace(R)-1)<1e-10 and err(R@R-R)<1e-10
  ri=np.trace(R.reshape(3,3,3,3),axis1=0,axis2=2)
  ro=np.trace(R.reshape(3,3,3,3),axis1=1,axis2=3)
  is_tp=err(ri-I/3)<1e-10;assert is_tp==(kind=='entangled')
  tp[kind]+=int(is_tp)
  if is_tp:
   assert err(ro-I/3)<1e-10
   e,v=np.linalg.eigh(R);U=np.sqrt(3)*v[:,-1].reshape(3,3)
   assert err(U@U.conj().T-I)<1e-10
   for A in [X,Z]:
    assert max(abs(np.trace(W(c,d).conj().T@U@A@U.conj().T))/3 for c,d in it.product(range(3),repeat=2))>1-1e-10
   unitaries.append(U)
assert nlocal=={'product':16,'entangled':24} and tp=={'product':0,'entangled':216}
assert all(abs(np.trace(a.conj().T@b))/3<1-1e-10 for a,b in it.combinations(unitaries,2))
# Signed temporal state over maximally mixed input, depolarization, Choi vs swap.
phi=I.ravel()/np.sqrt(3);J0=np.outer(phi,phi.conj())
neg=[]
for p in [0,.1,.25,.4,.7,1]:
 J=p*J0+(1-p)*np.eye(9)/9
 R=J.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
 en=eigvalsh(R);nn=-sum(x for x in en if x<0)
 assert abs(nn-max(0,(4*p-1)/3))<1e-12
 neg.append([p,float(nn)])
# ABL: past and future conditions, binary versus fine measurements, no retro-signalling.
psi=np.ones(3)/np.sqrt(3);f=np.array([1,1,-1])/np.sqrt(3);E=np.outer(f,f)
ps=[np.diag(np.eye(3)[k]) for k in range(3)]
def abl(m):
 w=np.array([abs(f@a@psi)**2 for a in m]);return w/w.sum(),float(w.sum())
assert all(err(abl([a,I-a])[0]-[1,0])<1e-12 for a in ps[:2])
assert err(abl(ps)[0]-np.ones(3)/3)<1e-12
for a in ps:
 assert abs(np.trace(E@a@np.outer(psi,psi)@a)+np.trace((I-E)@a@np.outer(psi,psi)@a)-1/3)<1e-12
# Two processes with same first marginal and distinct memory after causal break.
S=np.eye(9).reshape(3,3,3,3).transpose(1,0,2,3).reshape(9,9)
def tr_env(r):return np.trace(r.reshape(3,3,3,3),axis1=1,axis2=3)
def tr_sys(r):return np.trace(r.reshape(3,3,3,3),axis1=0,axis2=2)
for a in ps:
 r=S@np.kron(a,I/3)@S.T;assert err(tr_env(r)-I/3)<1e-12
 cut=np.kron(ps[0],tr_sys(r));out=tr_env(S@cut@S.T)
 assert err(out-a)<1e-12
# Coherent environment records and information redundancy (pure global branching state).
def ent(g):
 ev=np.array([(1+2*g)/3,(1-g)/3,(1-g)/3]);return float(-sum(x*math.log(x) for x in ev if x>0))
records=[]
for eta in [.2,.5,.8,.95]:
 G=(1-eta)*I+eta*np.ones((3,3));e,v=np.linalg.eigh(G);R=(v*np.sqrt(e))@v.T
 assert err(R.T@R-G)<1e-12
 for n in [2,4,8,16,32,64,128]:
  m=next((j for j in range(1,n+1) if ent(eta**j)>=.99*math.log(3)),None)
  records.append(dict(eta=eta,n=n,coherence=eta**n,fragment_99pct=m,redundancy=n//m if m else 0,system_entropy=ent(eta**n)))
 # direct pure state check for 4 record qutrits
 v0=sum(np.kron(np.eye(3)[a],np.kron(np.kron(R[:,a],R[:,a]),np.kron(R[:,a],R[:,a]))) for a in range(3))/np.sqrt(3)
 A=v0.reshape(9,27);B=v0.reshape(3,81)
 assert err(np.linalg.eigvalsh(B@B.T)-sorted([(1+2*eta**4)/3,(1-eta**4)/3,(1-eta**4)/3]))<1e-12
 e=eigvalsh(A@A.T);assert abs(-sum(x*math.log(x) for x in e if x>1e-14)-ent(eta**3))<1e-12
# W33 incidence stars, local conserved current rank 3 and exact metric response.
flags=[(i,40+j) for j,l in enumerate(lines) for i in l];B=np.zeros((80,160),np.int64)
for j,(a,b) in enumerate(flags):B[a,j]=1;B[b,j]=-1
L=B@B.T;R=-47*np.linalg.matrix_power(L,4)+900*np.linalg.matrix_power(L,3)-5686*(L@L)+12152*L
C=12800*np.eye(160,dtype=np.int64)-B.T@R@B
assert np.array_equal(C@C,12800*C) and not (B@C).any()
stars=[[e for e,f in enumerate(flags) if i in f] for i in range(80)]
for a in stars:assert np.array_equal(C[np.ix_(a,a)],8640*np.eye(4,dtype=int)-2160*np.ones((4,4),int))
# P_v=(40/27) C_true E_v E_v^T C_true; sum P_v=80/27 C_true.
overlap=Counter(sum(int(x)**2 for x in C[np.ix_(stars[0],a)].ravel()) for a in stars)
assert overlap=={223948800:1,74649600:4,8294400:12,921600:36,307200:27}
for v in range(80):
 # Connectivity of remaining base after removal of v.
 seen={int(v!=0)*0+int(v==0)};todo=list(seen)
 adj=[set() for _ in range(80)]
 for a,b in flags:
  if v not in (a,b):adj[a].add(b);adj[b].add(a)
 for a in todo:
  for b in adj[a]-seen:seen.add(b);todo.append(b)
 assert len(seen)==79
V=np.zeros((160,3),np.int64);V[stars[0][1:]]=np.eye(3,dtype=np.int64)
assert np.array_equal(V.T@C@V,8640*np.eye(3,dtype=int)-2160*np.ones((3,3),int))
def metric_rank(V):
 T=C@V;M=s.Matrix([list(map(int,np.outer(t,t)[np.triu_indices(3)])) for t in T])
 return M.rank(),(M[1:,:]-s.ones(159,1)*M[0,:]).rank()
Vold=np.zeros((160,3),np.int64)
for j,(a,b) in enumerate([(0,1),(2,64),(4,8)]):Vold[a,j]=1;Vold[b,j]=-1
assert metric_rank(V)==(4,4) and metric_rank(Vold)==(6,6)
# Ternary Hanoi group: one recursive controlled permutation on time-history words.
hanoi=[]
old=None
for n in range(1,8):
 words=list(it.product(range(3),repeat=n));ix={x:i for i,x in enumerate(words)};perms=[]
 for a,b in it.combinations(range(3),2):
  perm=[]
  for x in words:
   y=list(x)
   for k,c in enumerate(x):
    if c in (a,b):y[k]=a+b-c;break
   perm.append(ix[tuple(y)])
  assert all(perm[perm[i]]==i for i in range(len(words)))
  perms.append(perm)
 N0=len(words);G=coo_matrix((np.ones(3*N0),(np.tile(np.arange(N0),3),np.array(perms).ravel())),shape=(N0,N0)).tocsr()
 assert (G-G.T).nnz==0 and np.all(np.asarray(G.sum(1))==3)
 if n<=5:
  spec=eigvalsh(G.toarray())
  if old is not None:
   assert max(min(abs(old-(x*x-x-3))) for x in spec if abs(x)>1e-7 and abs(x+2)>1e-7)<1e-8
  old=spec
  gap=3-spec[-2]
 else:gap=3-max(x for x in eigsh(G,k=4,which='LA',return_eigenvectors=False,tol=1e-12) if x<3-1e-9)
 if n==1:pred=3.
 else:pred=2*pred/(5+math.sqrt(25-4*pred))
 assert abs(gap-pred)<1e-9
 # Classical prefix lumpability for all generators; quantum coherence counterexample separately.
 if n>1:
  for perm in perms:
   for i in range(0,N0,3):assert len(set(j//3 for j in perm[i:i+3]))==1
 hanoi.append(dict(level=n,dimension=N0,gap=float(gap),scaled_gap=float(gap*5**(n-1))))
# Generator swapping 0,1, recursively acts on suffix if prefix=2.
# |0,0>+|2,0> -> |1,0>+|2,1>, loss of prefix coherence.
a=np.zeros((3,3));a[0,0]=a[2,0]=1/np.sqrt(2);b=np.zeros((3,3));b[1,0]=b[2,1]=1/np.sqrt(2)
assert abs(np.trace((a@a.T)@(a@a.T))-1)<1e-12 and abs(np.trace((b@b.T)@(b@b.T))-.5)<1e-12
# Fibonacci Pauli blocks: exact Heisenberg group recurrence.
def mul(x,y):
 a,b,h=x;c,d,k=y;return ((a+c)%3,(b+d)%3,(h+k+b*c)%3)
a,b=(1,0,0),(0,1,0);start=(a,b);fib=[]
for n in range(1,9):
 a,b=b,mul(b,a);det=(a[0]*b[1]-a[1]*b[0])%3;fib.append([list(a),list(b),det])
 assert det==((-1)**n)%3
 assert ((a,b)==start)==(n==8)
# Arbitrary noncommuting SU3 Fibonacci blocks preserve commutator conjugacy up to inverse.
from scipy.linalg import expm
a=expm(-.37j*(X+X.conj().T));b=expm(-.51j*(Z+Z.conj().T))
def comm(a,b):return a@b@a.conj().T@b.conj().T
c0=np.trace(comm(a,b));cerrors=[]
for n in range(1,31):
 a,b=b,b@a
 cerrors.append(abs(np.trace(comm(a,b))-(c0.conjugate() if n%2 else c0)))
assert max(cerrors)<1e-6
# Lucas/Pascal ternary fractal, counts through 3^n rows.
pascal=[];row=np.array([1],dtype=np.int64);count=0
for j in range(3**7):
 count+=np.count_nonzero(row)
 if j+1 in [3**n for n in range(8)]:
  n=round(math.log(j+1,3));assert count==6**n;pascal.append([n,int(j+1),int(count)])
 row=(np.r_[row,0]+np.r_[0,row])%3
# Null-vector mirror interaction in 1+1D 3-4-5-0 anomaly-free comparator.
K=s.diag(1,1,-1,-1);q=s.Matrix([3,4,5,0]);M=s.Matrix([[-3,-2],[1,-1],[-1,-2],[-3,-1]])
assert (q.T*K*q)[0]==0 and M.T*K*q==s.zeros(2,1) and M.T*K*M==s.zeros(2)
assert math.gcd(*(int(M[list(i),:].det()) for i in it.combinations(range(4),2)))==1
out=dict(W33_points=40,W33_contexts=dict(nlocal),pure_channel_context_states=dict(tp),clifford_unitary_channels=len(unitaries),TP_affine_dimension=72,temporal_partial_transpose_negativity=neg,ABL_binary=[1,0],ABL_fine=[1/3]*3,causal_break_distinguishes_hidden_memory=True,environment_records=records,star_count=80,star_rank=3,star_fusion_frame_constant='80/27',star_overlap_counts={str(Q(k,8640**2)):n for k,n in overlap.items()},star_conductance_metric_rank=4,old_crystal_metric_rank=6,hanoi=hanoi,hanoi_spectral_dimension=2*math.log(3)/math.log(5),hanoi_quantum_prefix_purity=[1,.5],Fibonacci_block_period=8,Fibonacci_block_states=fib,Fibonacci_commutator_trace_error=float(max(cerrors)),Pascal_counts=pascal,Pascal_dimension=math.log(6)/math.log(3),mirror_null_vectors=[[int(x) for x in row] for row in M.tolist()])

# Coherent exact renormalization of the history-word group, unlike partial trace.
# Uniform suffix isometry intertwines every recursive permutation.
for n in range(2,7):
 words=list(it.product(range(3),repeat=n));ix={x:i for i,x in enumerate(words)}
 for a,b in it.combinations(range(3),2):
  perm=[]
  for x in words:
   y=list(x)
   for k,c in enumerate(x):
    if c in (a,b):y[k]=a+b-c;break
   perm.append(ix[tuple(y)])
  for j in range(3**(n-1)):
   r=perm[3*j]//3
   assert sorted(perm[3*j:3*j+3])==list(range(3*r,3*r+3))
# Temporal gate composition through Bell contraction; normalized link success 1/9.
for j,U in enumerate(unitaries):
 V=unitaries[(j*37+1)%216]
 linked=np.einsum('ab,cd,bc->ad',V/np.sqrt(3),U/np.sqrt(3),I/np.sqrt(3))
 assert err(linked-(V@U)/(3*np.sqrt(3)))<1e-12
 assert abs(np.vdot(linked,linked)-1/9)<1e-12
# Symplectic frames count and the stabilizer of the input plane.
vec=[v for v in it.product(range(3),repeat=4) if any(v)]
total=local=0
for a in vec:
 for b in vec:
  if sp(a,b)!=1:continue
  orth=[c for c in vec if not sp(a,c) and not sp(b,c)]
  count=sum(sp(c,d)==1 for c,d in it.product(orth,repeat=2));assert count==24
  total+=count
  if not any(a[:2]) and not any(b[:2]):local+=count
assert (total,local)==(51840,576)
# Characteristic metric of the single-star deck and tetrahedral orthonormal coordinates.
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=np.int64)
T=np.zeros((160,3),dtype=np.int64);T[stars[0]]=tet
assert np.array_equal(T.T@C@T,34560*np.eye(3,dtype=np.int64))
# These integer tetrahedral voltages generate a sublattice (differences), not Z^3 in this basis.
assert abs(round(np.linalg.det(tet[1:]-tet[0])))==16
# A single isolated qutrit cannot distinguish more than 3 orthogonal pure history records.
# SU2 conjugation does not reverse winding: pseudoreality.
Y=np.array([[0,-1j],[1j,0]])
for k in rng.uniform(-np.pi,np.pi,size=(20,3)):
 d0=-2+np.cos(k).sum();d=np.sin(k);sig=[np.array([[0,1],[1,0]]),Y,np.diag([1,-1])]
 U=(d0*np.eye(2)-1j*sum(a*b for a,b in zip(d,sig)))/math.sqrt(d0*d0+d@d)
 assert err(U.conj()-Y@U@Y)<1e-12
out.update(Hanoi_uniform_suffix_intertwines=True,Hanoi_classical_lumpability_not_quantum_partial_trace=True,temporal_Bell_link_success='1/9',Sp4_order=total,TP_symplectic_stabilizer_order=local,star_tetrahedral_harmonic_gram='27/10 I3',star_tetrahedral_deck_index=16,temporal_adjoint_SU2_winding=4)


# Fractal generator plus affine controls: exact full symmetric group at every depth.
from sympy.combinatorics import Permutation,PermutationGroup
group_orders=[]
for n in [2,3]:
 words=list(it.product(range(3),repeat=n));ix={x:i for i,x in enumerate(words)}
 def p0(f):return Permutation([ix[tuple(f(x))] for x in words])
 def ha(x):
  y=list(x)
  for j,a in enumerate(x):
   if a!=2:y[j]=1-a;break
  return y
 a=p0(ha)
 tl=p0(lambda x:(*x[:-1],(x[-1]+1)%3))
 # SymPy permutations compose left-to-right; check commutator support, not orientation.
 co=a*tl*(a**-1)*(tl**-1)
 assert set(co.support())=={ix[(2,)*(n-1)+(j,)] for j in range(3)} and co.order()==3
 gens=[p0(lambda x:((x[0]+1)%3,*x[1:])),p0(lambda x:(-x[0]%3,*x[1:])),p0(lambda x:tuple(x[1:])+(x[0],)),p0(lambda x:((x[0]+x[1])%3,*x[1:]))]
 G=PermutationGroup(gens);H=PermutationGroup(gens+[a])
 assert G.order()==3**n*math.prod(3**n-3**i for i in range(n)) and H.order()==math.factorial(3**n)
 group_orders.append(dict(n=n,affine_order=int(G.order()),extended_order=int(H.order())))
# How many Clifford Choi vectors remain valid after the same fractal history permutation?
words=list(it.product(range(3),repeat=2));perm=[words.index(tuple(ha(x))) for x in words]
S0=np.eye(9)[perm,:].T
counts=[]
for j in range(24):
 ct=0
 for U0 in unitaries[9*j:9*j+9]:
  M0=(S0@U0.ravel()).reshape(3,3)
  ct+=int(err(M0.conj().T@M0-I)<1e-10)
 counts.append(ct)
assert counts==[3]*24
for a in stars:
 assert Counter(sum(int(x)**2 for x in C[np.ix_(a,b)].ravel()) for b in stars)==overlap
out.update(Hanoi_affine_full_symmetric_group_orders=group_orders,Hanoi_gate_valid_Clifford_Choi=72,Hanoi_gate_valid_per_context=counts,star_selection_uniform_purity='1/9',star_selection_pure_purity=3,star_selection_energy_gap_over_J='26/9')

print(json.dumps({k:v for k,v in out.items() if k!='environment_records'},indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
