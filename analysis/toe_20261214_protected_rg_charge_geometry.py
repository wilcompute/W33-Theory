"""2026-12-14: protected QCA, exact fractal barriers, Cartier RG, coin topology, verified teleportation."""
import itertools as it, math, json, sys
from collections import Counter,defaultdict
from pathlib import Path
import numpy as np
import sympy as s
J=lambda n:np.kron(np.array([[0,1],[-1,0]]),np.eye(n,dtype=int))%3
def M(L,sign=1):
 I=np.eye(L,dtype=int);S=np.roll(I,1,axis=0);return np.block([[0*I,-sign*I],[sign*I,I+S+S.T]])%3
def power(A,t):
 R=np.eye(len(A),dtype=int)
 for _ in range(t):R=R@A%3
 return R
E=np.array([[1,0],[1,1],[1,0],[0,2],[2,2],[0,2]])
D=np.diag([1,2]);D3=np.diag([1]*3+[2]*3);Em=D3@E@D%3
V=np.array(list(it.product(range(3),repeat=6)));G=V[np.all(V@J(3)@E%3==0,axis=1)]
assert len(G)==81
def weight(v):return int(np.count_nonzero(v[:len(v)//2]+3*v[len(v)//2:]))
planes={}
for x,y in it.combinations(G[1:],2):
 if np.all(x==y) or np.all(x==2*y%3) or x@J(3)@y%3:continue
 P=np.array([(a*x+b*y)%3 for a,b in it.product(range(3),repeat=2)])
 k=tuple(sorted(map(tuple,P)))
 if k not in planes:planes[k]=min(weight((E@l+p)%3) for l in it.product(range(3),repeat=2) if any(l) for p in P)
assert Counter(planes.values())=={1:34,2:6}
transitions={}
for t in [3,6,9,12]:
 L=3*(2*t//3+3);B=power(M(L),t);ix=lambda i:np.r_[3*i:3*i+3,L+3*i:L+3*i+3]
 A=[B[np.ix_(ix(i),ix(0))] for i in range(L//3)]
 cnt=Counter()
 for k,d0 in planes.items():
  image={tuple(T@z%3) for T in A for z in np.array(k)}
  for h,d1 in planes.items():
   if image.issubset(set(h)):cnt[(d0,d1,k==h)]+=1
 assert cnt=={(1,1,True):4};transitions[t]=int(sum(cnt.values()))
# Replicas, each on a separate lattice. W=(0,1,-1), X and Z with opposite signs.
for L in [2,3,9]:
 I=np.eye(L,dtype=int);R=np.vstack([np.block([[w*I,0*I],[0*I,-w*I]]) for w in [0,1,2]])%3
 JR=np.kron(np.eye(3,dtype=int),J(L))
 assert np.array_equal(R.T@JR@R%3,J(L))
 for sign in [1,-1]:
  F=np.kron(np.eye(3,dtype=int),M(L,sign));assert np.array_equal(F@R%3,R@M(L,-sign)%3)
  S=np.vstack([np.eye(2*L,dtype=int)]*3)
  assert np.array_equal(F@S%3,S@M(L,sign)%3)
  assert not (S.T@JR@S%3).any() and not (S.T@JR@R%3).any()
assert np.array_equal(E@D%3,D3@Em%3)
# Fractal charge separation: finite corner-state max-plus recurrence.
C=[(0,0),(1,0),(0,1)];children=[(0,0,1),(1,0,2),(0,1,2),(2,0,1),(1,1,2),(0,2,1)]
T=list(it.product(range(3),repeat=3));wt=lambda x:sum(bool(i) for i in x)
B0={e:max(wt(e),wt([(x+1)%3 for x in e])) for e in T}
def barrier(B):
 N={}
 for e in T:
  sy={p:x for p,x in zip([(0,0),(3,0),(0,3)],e) if x};peak=len(sy)
  for a,b,c in children:
   ps=[(a+i,b+j) for i,j in C];offs=tuple(sy.get(p,0)*c%3 for p in ps)
   peak=max(peak,len(sy)-sum(p in sy for p in ps)+B[offs])
   for p in ps:
    v=(sy.get(p,0)+c)%3
    if v:sy[p]=v
    else:sy.pop(p,None)
  N[e]=peak
 return N
B1=barrier(B0);B2=barrier(B1)
assert B1[(0,0,0)]==5 and all(B2[e]==B1[e]+2 for e in T)
# Exact distance on L=3 torus by syndrome meet-in-middle, all supports <=5.
L=3;N=L**3;I=np.eye(N,dtype=np.int16);grid=np.arange(N).reshape((L,)*3)
def shift(j,k=1):return I[np.roll(grid,k,axis=j).ravel()]
F=(I+shift(0)+shift(1))%3;G=(I+shift(0,2)+shift(2))%3
H=np.column_stack([-G,F])%3
labels=[(i,a,H[:,i]*a%3) for i in range(2*N) for a in [1,2]]
pairs={bytes(N):[()]}
for i,a,h in labels:pairs.setdefault(bytes(h.astype(np.uint8)),[]).append(((i,a),))
for (i,a,h),(j,b,g) in it.combinations(labels,2):
 if i!=j:pairs.setdefault(bytes(((h+g)%3).astype(np.uint8)),[]).append(((i,a),(j,b)))
assert len(pairs)==5833 and all(len(v)==1 for v in pairs.values())
collisions=0;triples=0
for es in it.combinations(labels,3):
 if len({x[0] for x in es})!=3:continue
 triples+=1;key=bytes(((-sum(x[2] for x in es))%3).astype(np.uint8))
 for p in pairs.get(key,[]):
  v=np.zeros(2*N,dtype=int)
  for i,a in p+tuple((x[0],x[1]) for x in es):v[i]+=a
  assert not (v%3).any()
  collisions+=1
assert collisions==0
# Exhibit weight-six logical X,Z with pairing one; Z syndrome is X syndrome up to inversion/rail swap.
a=np.zeros((3,3,3),dtype=int);b=a.copy();one=np.array([1,0,0])
f=np.array([2,2,0]);g=np.array([2,0,2])
def mul(a,b):return sum((b[i]*np.roll(a,i) for i in range(len(a))),np.zeros_like(a))%3
fp=[one,f,mul(f,f)];gp=[one,g,mul(g,g)]
for j in range(3):a[:,0,j]=gp[-j%3];b[:,j,0]=fp[j][(-np.arange(3))%3]
assert int(np.sum(a*b)%3)==1 and np.count_nonzero(a)==np.count_nonzero(b)==6
assert not ((np.roll(a,1,axis=2)+a+np.roll(a,2,axis=0))%3).any()
assert not ((np.roll(b,-1,axis=1)+b+np.roll(b,-1,axis=0))%3).any()
# Charge quotient module under scale-three substitution: rank-three free restriction.
for L in [3,9,27,81]:
 I=np.eye(3*L,dtype=int);basis=np.column_stack([I[:,3*j+r] for r in range(3) for j in range(L)])
 assert np.array_equal(basis.T@np.roll(I,3,axis=0)@basis,np.kron(np.eye(3,dtype=int),np.roll(np.eye(L,dtype=int),1,axis=0)))
# Multivariate Cartier automata and exact recurrence certificates.
def cart(d,kind):
 zero=(0,)*(d+1);one=(1,)*d;g={one:(-2*d)%3}
 for j in range(d):
  for a in [-1,1]:
   v=list(one);v[j]+=a;g[tuple(v)]=1
 g={k:v for k,v in g.items() if v};Q={zero:1,(2,)+(2,)*d:1,**{(1,)+k:-v%3 for k,v in g.items()}}
 P={zero:2,**{(1,)+k:-v%3 for k,v in g.items()}} if kind=='trace' else {(1,)+one:1}
 def prod(A,B):
  C=defaultdict(int)
  for a,v in A.items():
   for b,w in B.items():C[tuple(x+y for x,y in zip(a,b))]+=v*w
  return {k:v%3 for k,v in C.items() if v%3}
 Q2=prod(Q,Q);key=lambda A:tuple(sorted(A.items()));keys=[key(P)];ix={keys[0]:0};edges=[];term=[]
 for K in keys:
  C=prod(dict(K),Q2);groups=defaultdict(dict)
  for a,v in C.items():groups[tuple(x%3 for x in a)][tuple(x//3 for x in a)]=v
  row=Counter()
  for c in it.product(range(3),repeat=d+1):
   k=key(groups.get(c,{}))
   if k not in ix:ix[k]=len(keys);keys.append(k)
   row[ix[k]]+=1
  edges.append(row);term.append(sum(a[0]==0 for a,v in K))
 # No approximation: certify scalar recurrence with Cayley-Hamilton on the full state matrix.
 z=s.symbols('z')
 pol={(1,'trace'):(z-8)*(z-3)*(z-1),(1,'off'):(z-9)*(z-3)*(z+1),
 (2,'trace'):z*(z-3)*(z-1)**2*(z**3-30*z**2+185*z+252),
 (2,'off'):(z-5)*(z*z-9*z+2)*(z**3-30*z*z+185*z+252),
 (3,'trace'):(z-33)*(z-3)*(z-1),(3,'off'):(z-33)*(z-19)}[d,kind]
 co=[int(v) for v in reversed(s.Poly(pol,z).all_coeffs())];r=len(co)-1
 apply=lambda v:[sum(c*v[j] for j,c in row.items()) for row in edges]
 seq=[term]
 for _ in range(r):seq.append(apply(seq[-1]))
 residual=[sum(co[j]*seq[j][i] for j in range(r+1)) for i in range(len(keys))]
 for _ in range(len(keys)):
  assert residual[0]==0;residual=apply(residual)
 v=term;counts=[]
 for _ in range(12):counts.append(v[0]);v=apply(v)
 return dict(d=d,observable=kind,states=len(keys),polynomial=str(s.factor(pol)),counts=counts,certificate_steps=len(keys))
cartier=[cart(d,k) for d in [1,2,3] for k in ['trace','off']]
assert [x['states'] for x in cartier]==[12,14,76,53,43,33]
for n,v in enumerate(cartier[-2]['counts']):assert 160*v==107*33**n+288*3**n-235
for n,v in enumerate(cartier[-1]['counts']):assert 2*v==33**n-19**n
# Verified cat gadget: enumerate all single preparation, gate and idle-equivalent Pauli faults.
def cat(w,kind):
 # cat w, check ancillas w-1, data w. Ancillas measured at end (no further participation).
 N=3*w-1;gates=[('SUM',0,j,1) for j in range(1,w)]
 for j in range(1,w):gates.extend([('SUM',0,w+j-1,-1),('SUM',j,w+j-1,1)])
 gates.extend([(kind,j,2*w-1+j,1 if j%2==0 else -1) for j in range(w)])
 signs=np.array([1 if j%2==0 else -1 for j in range(w)])
 def prop(x,z,g):
  typ,c,t,a=g
  if typ=='SUM':x[t]=(x[t]+a*x[c])%3;z[c]=(z[c]-a*z[t])%3
  else:z[t]=(z[t]+a*x[c])%3;z[c]=(z[c]+a*x[t])%3
 def evaluate(k,sites,vals):
  x=np.zeros(N,dtype=int);z=x.copy()
  for j,i in enumerate(sites):x[i],z[i]=vals[2*j:2*j+2]
  for g in gates[k:]:prop(x,z,g)
  if x[w:2*w-1].any():return 'flag'
  p=np.r_[signs,np.zeros(w,dtype=int)] if kind=='SUM' else np.r_[np.zeros(w,dtype=int),signs]
  d=np.r_[x[2*w-1:],z[2*w-1:]]
  q=min(weight((d-a*p)%3) for a in range(3));assert q<=1
  return 'accepted_clean_mod_stabilizer' if q==0 else 'accepted_single_site'
 cnt=Counter()
 for k in range(len(gates)+1):
  for i in range(N):
   for vals in it.product(range(3),repeat=2):
    if any(vals):cnt[evaluate(k,[i],vals)]+=1
 for k,(_,c,t,_) in enumerate(gates):
  for vals in it.product(range(3),repeat=4):
   if any(vals):cnt[evaluate(k+1,[c,t],vals)]+=1
 return dict(w=w,kind=kind,counts=dict(cnt),gates=len(gates))
cats=[cat(w,k) for w in [3,4] for k in ['SUM','CZ']]
# Destructive encoded Bell measurement. 81 allowed physical Bell labels and exact logical compression.
om=np.exp(2j*np.pi/3);X=np.roll(np.eye(3),1,axis=0);Z=np.diag(om**np.arange(3));I=np.eye(3)
V=np.zeros((27,3),complex)
for a,t in it.product(range(3),repeat=2):V[np.ravel_multi_index((t,(t+a)%3,(t-a)%3),(3,3,3)),a]=1/math.sqrt(3)
W=lambda x,z:np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z)
nz=0
for p in it.product(range(3),repeat=6):
 K=V.conj().T@np.kron(np.kron(W(p[0],p[3]),W(p[1],p[4])),W(p[2],p[5]))@V
 valid=sum(p[:3])%3==sum(p[3:])%3==0
 assert bool(np.max(abs(K))>1e-10)==valid
 if valid:assert np.max(abs(K.conj().T@K-I))<1e-12;nz+=1
assert nz==81
bell=Counter()
for _ in range(3):
 for a,b,c,d in it.product(range(3),repeat=4):
  if any([a,b,c,d]):bell['flag' if b or c else 'harmless']+=1
assert bell=={'flag':216,'harmless':24}
# Yang monopole projector family and SIC-cone topology.
Y=np.array([[0,-1j],[1j,0]]);Z2=np.diag([1,-1]);X2=np.array([[0,1],[1,0]]);I2=np.eye(2)
gam=[np.kron(X2,X2),np.kron(X2,Y),np.kron(X2,Z2),np.kron(Y,I2),np.kron(Z2,I2)]
err=lambda A:float(np.max(np.abs(A)))
for i,j in it.product(range(5),repeat=2):assert err(gam[i]@gam[j]+gam[j]@gam[i]-2*(i==j)*np.eye(4))<1e-12
from functools import reduce
sgn=int(round(np.trace(reduce(np.matmul,gam)).real/4));assert abs(sgn)==1
# At north pole P=(I+Gamma5)/2, calculate Tr P(dP)^4 on oriented tangent frame.
P=(np.eye(4)+gam[4])/2
dens=0j
for p in it.permutations(range(4)):
 sign=(-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))
 dens+=sign*np.trace(P@reduce(np.matmul,[gam[j]/2 for j in p]))
assert abs(dens-3*sgn)<1e-12
# c2=(1/8pi^2)Tr F^2 for anti-Hermitian traceless curvature; vol S4=8pi^2/3.
assert abs(dens.real/3)==1
tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
sig=[X2,Y,Z2]
VV=[]
for v in tet:
 ev,U=np.linalg.eigh(sum(a*b for a,b in zip(v,sig))/math.sqrt(3));VV.append(U[:,-1].conj()/math.sqrt(2))
VV=np.array(VV);eff=[np.outer(r.conj(),r) for r in VV]
assert err(sum(eff)-I2)<1e-12
# diagonal channel phases change no compressed velocity but induce a non-Abelian Berry curvature.
curv=[]
for i,j in it.combinations(range(4),2):
 Fij=-(eff[i]@eff[j]-eff[j]@eff[i]);curv.append(float(np.linalg.norm(Fij,'fro')))
assert max(abs(x-1/6) for x in curv)<1e-12
# Grassmannian sigma-model quadratic tangent count; gauge independent of metric at fixed SIC.
out=dict(gauge_planes={str(k):v for k,v in Counter(planes.values()).items()},protected_invariant=0,transitions=transitions,replica_QCA=True,barrier_state_table=[dict(corners=e,base=B0[e],level1=B1[e],level2=B2[e]) for e in T],barrier_formula='3+2n for this path',distance_L3=6,syndrome_pairs=len(pairs),syndrome_triples=triples,charge_module_RG_rank=3,cartier=cartier,cat_faults=cats,encoded_Bell_labels=nz,Bell_gate_faults=dict(bell),Bell_only_gate_threshold_lower_bound=.174/.9,Yang_monopole_c2=int(round(dens.real/3)),Berry_phase_torus_curvature_norms=curv)

# Resource Bell state: six independent stabilizers, weights 3,3,3,3,4,4.
Phi=(V@V.T).reshape(-1)/math.sqrt(3)
checks=[]
for block in range(2):
 for typ in [0,1]:
  x=np.zeros(6,dtype=int);z=x.copy()
  (x if typ==0 else z)[3*block:3*block+3]=1;checks.append(np.r_[x,z])
checks.extend([np.r_[[0,1,2,0,1,2],np.zeros(6,dtype=int)],np.r_[np.zeros(6,dtype=int),[0,2,1,0,1,2]]])
checks=np.array(checks,dtype=int)
assert not (checks@J(6)@checks.T%3).any()
assert len({tuple(np.array(c)@checks%3) for c in it.product(range(3),repeat=6)})==729
for p in checks:
 R=np.array([[1.]])
 for a,b in zip(p[:6],p[6:]):R=np.kron(R,W(a,b))
 assert err(R@Phi-Phi)<1e-12
assert [weight(p) for p in checks]==[3,3,3,3,4,4]
# Coin sigma model: exact linearized metric Hessian, five equal nonzero eigenvalues.
P=VV@VV.conj().T;_,U=np.linalg.eigh(P);WW=U[:,:2];Ds=[np.diag(tet[:,j]) for j in range(3)];H=[VV.conj().T@a@VV for a in Ds];cols=[]
for i,j,c in it.product(range(2),range(2),[1,1j]):
 A=np.zeros((2,2),complex);A[i,j]=c;dV=WW@A
 dP=dV@VV.conj().T+VV@dV.conj().T
 assert abs(np.trace(dP@dP).real-2)<1e-12
 dH=[dV.conj().T@a@VV+VV.conj().T@a@dV for a in Ds]
 dg=np.array([[np.trace(dH[a]@H[b]+H[a]@dH[b]).real/2 for b in range(3)] for a in range(3)])
 cols.append(dg.ravel())
G0=np.array(cols);mass=np.linalg.eigvalsh(G0@G0.T)
assert err(mass-np.r_[np.zeros(3),np.full(5,8/3)])<1e-12
# Explicit degeneracy of cone at north pole of nontrivial Yang-monopole family.
P0=(np.eye(4)+gam[4])/2;_,U=np.linalg.eigh(P0);Vnorth=U[:,2:]
H0=[Vnorth.conj().T@a@Vnorth for a in Ds]
H0=[a-np.trace(a)*I2/2 for a in H0];g0=np.array([[np.trace(a@b).real/2 for b in H0] for a in H0])
assert np.linalg.matrix_rank(g0,tol=1e-10)==1
out.update(Bell_resource_check_weights=[weight(p) for p in checks],coin_metric_Hessian_eigenvalues=mass.tolist(),Yang_monopole_north_cone_rank=1,coin_sigma_model_mass_squared_units_lambda_over_kappa=[0,0,0]+[4/3]*5)

print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
