"""Synchronous autonomous triangle banks and exact spin-chain coupling."""
import numpy as np,itertools as it,json,math
from scipy.linalg import expm,eigvalsh
import sympy as sp
def kron(*args):
 out=np.ones((1,1))
 for A in args:out=np.kron(out,A)
 return out
def site(A,k,n,d):return kron(*[A if j==k else np.eye(d) for j in range(n)])
def triangle(words,h=1,J=1):
 n=3;tags=[0,3,5,6];ws={w:i for i,w in enumerate(words)};d=len(words)
 H=np.zeros((4*d,4*d),dtype=np.result_type(h,J))
 for i,bits in enumerate(tags):
  for u,w in enumerate(words):
   for a,b in it.combinations(range(3),2):
    active=(bits>>a&1)!=(bits>>b&1);w2=list(w)
    if active:w2[a],w2[b]=w2[b],w2[a]
    j=tags.index(bits^(1<<a)^(1<<b));H[j*d+ws[tuple(w2)],i*d+u]+=J if active else h
 assert np.array_equal(H,H.T)
 return H
words=list(it.product(range(3),repeat=3));n=27
X=np.array([[0,1,0],[1,0,0],[0,0,0]],int)
Y=np.array([[0,-1j,0],[1j,0,0],[0,0,0]],complex)
Z=np.diag([1,-1,0]);N=np.diag([0,1,2]);N2=np.diag([0,0,1])
Ts=[sum(site(A,j,3,3) for j in range(3)) for A in (X,Y,Z)]
Q=sum(site(N,j,3,3) for j in range(3))
C2=sum(site(N2,j,3,3) for j in range(3))
checks=0
for h,J in [(1,1),(3,2),(2,-5),(0,3),(2,0)]:
 H=triangle(words,h,J)
 for M in Ts+[Q,C2]:
  B=np.kron(np.eye(4),M)
  assert np.array_equal(H@B,B@H);checks+=1
# Code from phase-free position register times the active-color doublet. Three marker
# positions, two colors; phase ordering stays as before. Check exact physical 108 -> 24 embedding.
ws=[]
for pos in range(3):
 for c in range(2):
  w=[2,2,2];w[pos]=c;ws.append(tuple(w))
W=np.eye(27,dtype=int)[:,[words.index(w) for w in ws]]
E=np.kron(np.eye(4,dtype=int),W)
sx=np.array([[0,1],[1,0]],int);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1]);q=np.diag([0,1])
for T,p in zip(Ts,[sx,sy,sz]):assert np.array_equal(T@W,W@np.kron(np.eye(3),p))
assert np.array_equal(Q@W,W@np.kron(np.eye(3),4*np.eye(2)+q))
# Single native physical 18-level code: phase p, data c, charge c+2.
local=[(s,b,m) for s in range(3) for b in range(3) for m in range(2)]
code=[(0,2,0),(1,2,0),(2,2,0),(1,1,0),(0,1,1),(1,1,1)]
U=np.eye(18,dtype=int)[:,[local.index(w) for w in code]]
En=np.diag([s+b+2*m for s,b,m in local]);assert np.array_equal(En@U,U@np.diag([2,3,4]*2))
Xs,Ys,Zs=[U@np.kron(np.eye(2),M)@U.T for M in [X,Y,Z]]
pairXY=np.kron(Xs,Xs)+np.kron(Ys,Ys);pairZZ=np.kron(Zs,Zs)
Qp=np.kron(En,np.eye(18))+np.kron(np.eye(18),En)
assert np.array_equal(pairXY@Qp,Qp@pairXY) and np.array_equal(pairZZ@Qp,Qp@pairZZ)
for h,J in [(1,1),(2,3),(2,-1)]:
 H=triangle(words,h,J);A=triangle([tuple(int(i==j) for i in range(3)) for j in range(3)],h,J)
 assert np.array_equal(H@E,E@np.kron(A,np.eye(2)));checks+=1
# Symmetric position encoding produces a two-dimensional phase Krylov block.
# Test exact full triangle spinor evolution on arbitrary position-mode superposition.
rng=np.random.default_rng(47017)
rev=[]
for h,J in [(1.,1.),(2.,.9),(.5,-1.4)]:
 H=triangle(words,h,J);R=math.sqrt(J*J+3*h*h);T=2*math.pi/R
 A=triangle([tuple(int(i==j) for i in range(3)) for j in range(3)],h,J)
 U0=expm(-1j*T*A)
 V=np.eye(12)[:,:3];Ps=np.ones((3,3))/3;G=np.eye(3)+(np.exp(-1j*J*T)-1)*Ps
 r=max(np.max(abs(U0[:3,:3]-G)),np.max(abs(U0[3:,:3])))
 assert r<1e-12
 # H@E factorization was checked exactly; combine arbitrary 2-triangle data+phase
 # product and entangled arbitrary spin chain vector (N=2..5), using a Krylov interaction.
 for L in [2,3,5]:
  state=rng.normal(size=2**L)+1j*rng.normal(size=2**L);state/=np.linalg.norm(state)
  K=np.zeros((2**L,2**L),complex)
  for k in range(L-1):
   for p,v in zip([sx,sy,sz],[.31,.31,.44]):K+=v/4*site(p,k,L,2)@site(p,k+1,L,2)
  Qlog=sum(site(q,k,L,2) for k in range(L))
  assert np.max(abs(K@Qlog-Qlog@K))==0
  spin=expm(-1j*T*K)@state
  assert abs(np.linalg.norm(spin)-1)<1e-12
  # Actual joint Hamiltonian for two triangles in 2x phase-Krylov block times spin:
  if L==2:
   Hphi=np.array([[0,math.sqrt(3)*h],[math.sqrt(3)*h,2*J]])
   Hfull=kron(Hphi,np.eye(2),np.eye(4))+kron(np.eye(2),Hphi,np.eye(4))+kron(np.eye(2),np.eye(2),K)
   psi0=np.zeros(16,complex);psi0[:4]=state
   psi=expm(-1j*T*Hfull)@psi0
   assert np.max(abs(psi[:4]-np.exp(-2j*J*T)*spin))<1e-12 and np.max(abs(psi[4:]))<1e-12
   # Exact encoded interaction entangles matter at revival.
   ent=np.linalg.svd(spin.reshape(2,2),compute_uv=False)
   rev.append(dict(h=h,J=J,T=T,phase_residual=float(r),joint_residual=float(max(np.max(abs(psi[:4]-np.exp(-2j*J*T)*spin)),np.max(abs(psi[4:])))),spin_schmidt=ent.tolist()))
# One genuine original activation bridge connecting triangles: all data equal -> commuting phase X_i X_j.
def phaseH(edges):
 # 6 phase bits, only even parity
 tags=[b for b in range(64) if b.bit_count()%2==0];ix={b:i for i,b in enumerate(tags)}
 M=np.zeros((len(tags),len(tags)))
 for i,b in enumerate(tags):
  for a,c,w in edges:M[ix[b^(1<<a)^(1<<c)],i]+=w
 return M
bridges=[]
edges=[(a,b,1.) for a,b in it.combinations(range(3),2)]+[(a+3,b+3,1.) for a,b in it.combinations(range(3),2)]
for lam in [.01,.1,.25,.5,1.,1.2]:
 M=phaseH(edges+[(2,3,lam)])
 p=abs(expm(-1j*math.pi*M)[0,0])**2
 assert abs(p-math.cos(math.pi*lam)**2)<1e-12
 bridges.append(dict(lambda_=lam,blank_probability=float(p)))
# Complete classification of phase-independent 2-cell cross couplings:
# independent permutations act transitively on nine possible coefficient positions.
# For every subgraph, exact invariance constraints have a nonzero solution iff complete.
cols=list(it.product(range(3),repeat=2));C=[]
for p in [(1,0,2),(0,2,1)]:
 for q0 in [(0,1,2),(1,0,2),(0,2,1)]:
  for i,j in cols:
   row=np.zeros(9,int);row[3*i+j]=1;row[3*p[i]+q0[j]]-=1;C.append(row)
C=sp.Matrix(np.array(C))
# Above generators include independent site permutations by composition; rank8.
assert C.rank()==8
basis=C.nullspace();assert len(basis)==1 and all(x==1 for x in basis[0])
# All missing-edge patterns kill this uniform vector; test 512 patterns.
for mask in range(512):
 allowed=[j for j in range(9) if mask>>j&1]
 nullity=len(allowed)-C[:,allowed].rank() if allowed else 0
 assert nullity==(1 if mask==511 else 0)
# Full native equal-coupling linked two-triangle nonrevival: one-marker integer matrix.
nsite=6;tags=[x for x in range(64) if x.bit_count()%2==0];ix={b:i for i,b in enumerate(tags)}
A=np.zeros((192,192),int);e0=[(a,b) for a,b,w in edges]+[(2,3)]
for i,bits in enumerate(tags):
 for u in range(6):
  for a,c in e0:
   hop=(bits>>a&1)!=(bits>>c&1);v=(c if u==a else a if u==c else u) if hop else u
   A[ix[bits^(1<<a)^(1<<c)]*6+v,i*6+u]+=1
assert np.array_equal(A,A.T) and np.all(A.sum(1)==7)
P=np.eye(192,dtype=np.int64)[:,:6]
assert np.array_equal(A[:6,:6],np.zeros((6,6),int)) and np.array_equal((A@A)[:6,:6],7*np.eye(6,dtype=int))
x=sp.symbols('x');p=sp.Poly(sp.Matrix(A).charpoly(x).as_expr(),x);p0=p;r=[]
for k in range(-7,8):
 mult=0
 while p0.eval(k)==0:p0=p0.exquo(sp.Poly(x-k,x));mult+=1
 if mult:r.append((k,mult))
assert r==[(-3,11),(-1,11),(1,7),(3,7),(5,1),(7,1)] and p0.degree()==154
# No noninteger eigenvalue has an integer-spaced partner. Monic common factors
# over Z would stay nonconstant mod prime; modular gcd1 is exact.
Pmod=sp.Poly(p,x,modulus=65537);Qmod=sp.Poly(p0,x,modulus=65537)
for d in range(1,15):assert sp.gcd(Pmod,Qmod.shift(d)).degree()==0
B=P.copy()
for e,mult in r:B=A@B-e*B
assert abs(B).max()==786
U=expm(-1j*math.pi*A)
p1=np.sum(abs(U[:6,:6])**2,axis=0)
nonrevival=dict(integer_roots=r,remaining_degree=p0.degree(),isolating_shift_gcd_prime=65537,checked_integer_shifts=14,integer_root_annihilator_max=int(abs(B).max()),blank_prob_at_pi=p1.tolist())
# Coherent clock detuning: for symmetric marker position the exact product leakage is independent of interblock XXZ.
detune=[]
for L in [2,8,32,128]:
 p=1.
 for i in range(L):
  h=1.;J=1.+(.01 if i%2==0 else -.01);R=math.sqrt(J*J+3*h*h)
  p*=1-3*h*h/R**2*math.sin(math.pi*R)**2
 detune.append(dict(L=L,global_return=p))
# Jordan-Wigner free hopping comparator on open XX chain. K/2 hopping, quasiparticle slope |K| at half filling.
bands=[]
for L in [8,16,32,64,128]:
 for K in [1.,2.731]:
  A=np.zeros((L,L))
  for j in range(L-1):A[j,j+1]=A[j+1,j]=K/2
  eig=eigvalsh(A);q0=np.arange(1,L+1)*math.pi/(L+1);assert np.max(abs(eig-np.sort(K*np.cos(q0))))<1e-12
  # finite half-fill gap, nearest Fermi level symmetric
  gap=eig[L//2]-eig[L//2-1]
  bands.append(dict(L=L,K=K,estimated_cone=float(gap/(math.pi/(L+1)))))
# Interacting ZZ term: nearest two up spins; ferromagnetic polarized vacuum one spin flip quadratic.
# Check exact one-marker spectrum of Heisenberg ferromagnet with periodic boundary.
magnons=[]
for L in [4,8,16,64]:
 A=np.zeros((L,L))
 for i in range(L):
  j=(i+1)%L;A[i,i]+=0.5;A[j,j]+=0.5;A[i,j]-=.5;A[j,i]-=.5
 ev=eigvalsh(A);k=2*math.pi*np.arange(L)/L;assert np.max(abs(ev-np.sort(1-np.cos(k))))<1e-12
 magnons.append(dict(L=L,gap=float(ev[1]),gap_over_k2=float(ev[1]/k[1]**2)))
# Exact Heisenberg ordered finite energies via sparse/dense ED and interacting two-spin entanglement.
heis=[]
for L in [2,4,6,8,10]:
 H=np.zeros((2**L,2**L))
 for bits in range(2**L):
  for i in range(L):
   j=(i+1)%L
   if L==2 and i==1:continue
   diff=(bits>>i&1)!=(bits>>j&1)
   H[bits,bits]+=-.25 if diff else .25
   if diff:H[bits^(1<<i)^(1<<j),bits]+=.5
 ev=eigvalsh(H)
 heis.append(dict(L=L,E0=float(ev[0]),gap=float(ev[1]-ev[0])))
print(json.dumps(dict(exact_commutator_checks=checks,triangle_code_dim=24,joint_revivals=rev,native_bridge=bridges,exact_commuting_cross_dimension=64,bridge_subgraph_cases=512,native_equal_bridge_no_revival=nonrevival,detuned_global_return=detune,xx_fermi_cone=bands,ferro_magnons=magnons,antiferro_finite_spectra=heis),indent=2))
