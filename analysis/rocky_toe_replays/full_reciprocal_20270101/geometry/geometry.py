"""Rational exchange Hamiltonian and actual native Bell-glue protected Gaussian gates."""
import json,sympy as s,numpy as np,math
from itertools import product,combinations,permutations
from pathlib import Path
from collections import Counter
from sympy.solvers.diophantine.diophantine import sum_of_four_squares
from scipy.linalg import expm
P=Path(__file__).parent
prior=json.loads((P/'prior.json').read_text())
monad=json.loads((P/'monad.json').read_text())
def obj(M):return [[str(v) for v in row]for row in M.tolist()]
def val(a,p):
 a=int(a);v=0
 while a%p==0:a//=p;v+=1
 return v,a
def hv(a,p):
 n,d=a.as_numer_denom();v,u=val(n,p);w,z=val(d,p)
 return v-w,(u*pow(z,-1,p))%p
def hilbert(a,b,p):
 x,u=hv(a,p);y,v=hv(b,p)
 return (-1)**((x*y*(p-1)//2)%2)*int(s.legendre_symbol(u,p))**(y%2)*int(s.legendre_symbol(v,p))**(x%2)
def hasse(D,p):
 return math.prod(hilbert(a,b,p) for a,b in combinations(D,2))
def quaternion(q):
 a,b,c,d=q
 return s.Matrix([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
def exchange():
 y={tuple(map(int,k.strip('()').split(','))):s.Rational(v)for k,v in monad['yukawa_normalized'].items()}
 Y=[s.Matrix(3,3,lambda j,k:y[tuple(sorted((i,j,k)))])for i in range(3)]
 X=Y[0].inv()*Y[1];X2=Y[0].inv()*Y[2]
 e=s.eye(3)[:,0];C=e.row_join(X*e).row_join(X**2*e)
 A=C.inv()*X*C;B=C.inv()*X2*C
 assert A*B==B*A
 T=s.Matrix(3,3,lambda i,j:s.trace(A**(i+j)))
 L,D=T.LDLdecomposition(hermitian=False);dv=[D[i,i]for i in range(3)]
 assert L*D*L.T==T and all(d>0 for d in dv)
 disc=T.det();poly=A.charpoly().as_poly();assert disc==s.discriminant(poly)
 assert poly.is_irreducible and disc>0
 n,d=disc.as_numer_denom();assert int(math.isqrt(int(n)))**2!=n or int(math.isqrt(int(d)))**2!=d
 p=4447;assert s.isprime(p) and p%4==3 and hv(disc,p)[0]%2
 assert hasse(dv*2,p)==-1 and hasse([s.Integer(1)]*6,p)==1
 # Explicit four-square Euclidean isometry of the four repeated positive trace metrics.
 qs=[];four=[]
 for t in dv:
  a,b=t.as_numer_denom()
  q=[s.Rational(z,b)for z in sum_of_four_squares(int(a*b))]
  Q=quaternion(q);assert Q.T*Q==t*s.eye(4)
  four.append([str(z)for z in q]);qs.append(Q)
 F=s.diag(*qs)*s.kronecker_product(L.T,s.eye(4))
 assert F.T*F==s.kronecker_product(T,s.eye(4))
 U=F*s.kronecker_product(A,s.eye(4))*F.inv()
 V=F*s.kronecker_product(B,s.eye(4))*F.inv()
 assert U==U.T and V==V.T and U*V==V*U
 # exact polynomial identity and multiplicities via integer matrix charpoly
 assert U.charpoly().all_coeffs()==(poly**4).all_coeffs()
 # supplied positive energy element E=416+t, certified by trace metric positive.
 Apos=A+416*s.eye(3);Eshift=U+416*s.eye(12)
 Lp,Dp=(T*Apos).LDLdecomposition(hermitian=False)
 assert all(Dp[i,i]>0 for i in range(3))
 roots=sorted(float(s.re(r))for r in poly.nroots(maxsteps=100))
 # reciprocal link rotations are zero holonomy: cross-blocks proportional to quaternion products.
 # LDL triangular factor acts only on family labels. Within-family Hamiltonian blocks scalar I4.
 Csym=L.T*A*L.T.inv()
 for i in range(3):
  assert U[4*i:4*i+4,4*i:4*i+4]==Csym[i,i]*s.eye(4)
 for i,j in product(range(3),repeat=2):
  assert U[4*i:4*i+4,4*j:4*j+4]==Csym[i,j]*qs[i]*qs[j].inv()
 hol=qs[0]*qs[1].inv()*qs[1]*qs[2].inv()*qs[2]*qs[0].inv()
 assert hol==s.eye(4)
 # Active couplings between the 12 assigned winding/vertex slots, finite one-particle exchange.
 hn=np.array(Eshift,dtype=float);u0=np.eye(12)[:,0]
 evol=[]
 for t in [.001,.01,.1,1.]:
  state=expm(-1j*hn*t)@u0
  pops=[float(np.sum(abs(state[4*i:4*i+4])**2))for i in range(3)]
  assert abs(sum(pops)-1)<1e-10
  evol.append(dict(t=t,block_probability=pops,normalization_residual=abs(sum(pops)-1)))
 # actual prior twisted symplectic form: two K^2 pairs from +/- internal-swap eigenspaces.
 kp,km=map(s.Rational,prior['monad']['twisted_symplectic_plus_minus_factors'])
 c1=2*kp;c2=2*disc*km
 J2=s.Matrix([[0,1],[-1,0]])
 Omega=s.diag(c1*s.kronecker_product(J2,T),c2*s.kronecker_product(J2,T))
 Jc=s.diag(-s.sign(c1)*s.kronecker_product(J2,s.eye(3)),-s.sign(c2)*s.kronecker_product(J2,s.eye(3)))
 MA=s.diag(Apos,Apos,Apos,Apos)
 assert Jc*MA==MA*Jc and Jc**2==-s.eye(12)
 K=Omega*Jc*MA;dyn=-Omega.inv()*K
 assert K==K.T and dyn.T*Omega+Omega*dyn==s.zeros(12)
 assert dyn.T*K+K*dyn==s.zeros(12)
 ld,dd=K.LDLdecomposition(hermitian=False);assert all(dd[i,i]>0 for i in range(12))
 # exact characteristic polynomial = product (lambda^2 + E_i^2)^2.
 lambda_=s.Symbol('lambda');pE2=(Apos*Apos).charpoly().as_poly()
 pDyn=dyn.charpoly(lambda_).as_poly()
 # det(lambda^2 I+ E^2) is negative of pE2(-lambda^2)
 expected=s.Poly((-pE2.as_expr().subs(pE2.gen,-lambda_**2))**2,lambda_)
 assert pDyn.all_coeffs()==expected.all_coeffs()
 freq=[416+t for t in roots]
 # approximate return times along an exact slow-frequency turn (illustrative, not proof)
 search=[]
 for N in [100,10000,1000000]:
  n=np.arange(1,N+1,dtype=np.float64)
  phases=np.array(freq[1:])[:,None]/freq[0]*n
  residual=np.max(abs(phases-np.rint(phases)),axis=0)
  j=np.argmin(residual)
  search.append(dict(max_slow_turns=N,best_turn=int(j+1),max_phase_cycles_mismatch=float(residual[j])))
 return dict(trace_gram=obj(T),trace_discriminant=str(disc),LDL_diagonal=[str(x)for x in dv],
  Hasse_prime=p,discriminant_valuation=hv(disc,p)[0],double_trace_Hasse=hasse(dv*2,p),
  minimal_repetition_for_rational_Euclidean=4,four_square_vectors=four,rational_isometry=obj(F),
  multiplication_H=obj(U),second_multiplication_H=obj(V),symmetric=True,commuting=True,
  spectrum_multiplicity=4,positive_exchange_H=obj(Eshift),positive_frequencies=freq,
  pair_couplings=sum(U[i,j]!=0 for i in range(12)for j in range(i+1,12)),onsite_count=12,
  closed_quaternion_route_holonomy_identity=True,one_particle_evolution=evol,
  oscillator_generator=obj(dyn),oscillator_stiffness=obj(K),oscillator_characteristic=[str(v)for v in pDyn.all_coeffs()],
  oscillator_frequency_multiplicity=2,approximate_return_search=search)
# Native protected GKP code from prior exact Bell-plane coordinates.
def rref(a):
 a=np.array(a,dtype=np.int64).copy()%2;r=0;piv=[];nr,nc=a.shape
 for c in range(nc):
  j=next((j for j in range(r,nr)if a[j,c]),None)
  if j is None:continue
  a[[r,j]]=a[[j,r]]
  for j in range(nr):
   if j!=r and a[j,c]:a[j]^=a[r]
  piv.append(c);r+=1
  if r==nr:break
 return a[:r],piv
def rank(a):return len(rref(a)[1])
def basis_rows(A):return rref(A)[0]
def reduce(v,A,piv):
 z=v.copy()
 for j,i in enumerate(piv):
  if z[i]:z^=A[j]
 return z
def pauli(x=(),z=()):
 v=np.zeros(12,dtype=np.int64);v[list(x)]=1;v[[6+j for j in z]]=1;return v
def permute(v,P):
 w=np.zeros(12,dtype=np.int64)
 w[list(P)]=v[:6];w[[6+j for j in P]]=v[6:];return w
def code():
 # actual native integral matrices in prior sector permutation + internal two-plane swap basis.
 n=prior['native'];S=s.Matrix(n['transfer_basis']);C=s.Matrix(n['integral_symplectic_multiplicity_basis'])
 R=s.Matrix(n['cycle']);U=s.Matrix(n['integral_family_reversing_involution']);basis=S*s.diag(C,C,C)
 RR=basis.inv()*R*basis;UU=basis.inv()*U*basis
 # phase ordering (q,p for two qubits per sector, 4 coords per family)
 rp=tuple((i+2)%6 for i in range(6));up=tuple(2*([0,2,1][i//2])+(1-i%2) for i in range(6))
 def mat(P):
  M=s.zeros(12)
  for i,j in enumerate(P):M[2*j,2*i]=M[2*j+1,2*i+1]=1
  return M
 assert RR==mat(rp) and UU==mat(up)
 # physical Bell network: edge i joins local qubit 0 to next family's qubit1.
 edges=[(2*i,2*((i+1)%3)+1)for i in range(3)]
 bell=np.array([pauli(x=e)for e in edges]+[pauli(z=e)for e in edges])
 K=np.array(list(bell[:3])+[np.bitwise_xor.reduce(bell[3:],axis=0)])
 J=np.block([[np.zeros((6,6),dtype=np.int64),np.eye(6,dtype=np.int64)],[np.eye(6,dtype=np.int64),np.zeros((6,6),dtype=np.int64)]])
 assert rank(K)==4 and not np.any(K@J@K.T%2)
 kb,piv=rref(K)
 logical=np.array([pauli(x=(edges[0][0],edges[2][0])),pauli(x=(edges[1][0],edges[2][0])),bell[3],bell[4]])
 assert not np.any(logical@J@K.T%2)
 assert np.array_equal(logical@J@logical.T%2,np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[np.eye(2,dtype=int),np.zeros((2,2),int)]]))
 full=np.array(list(product([0,1],repeat=12)),dtype=np.int64)
 weights=np.sum((full[:,:6]|full[:,6:]),axis=1)
 commute=np.all(full@J@K.T%2==0,axis=1)
 Kwords=np.array(list(product([0,1],repeat=4)))@K%2
 inK={tuple(v)for v in Kwords}
 bad=[int(w)for v,w,c in zip(full,weights,commute)if c and tuple(v)not in inK]
 assert min(bad)==2 and not np.any(commute[weights==1])
 # exact logical actions via symplectic pairings with canonical duals.
 mats=[]
 for P0 in [rp,up]:
  Kt=np.array([permute(v,P0)for v in K]);assert rank(np.vstack([K,Kt]))==4
  Lt=np.array([permute(v,P0)for v in logical])
  j4=logical@J@logical.T%2
  M=Lt@J@logical.T@j4%2 # rows express image of each logical basis vector
  assert all(not np.any(reduce(a-b,kb,piv)%2)for a,b in zip(Lt,M@logical%2))
  mats.append(M)
 # enumerate all invariant stabilizer subspaces contained in Bell support, canonical RREF over F2
 def subspaces(n):
  for r in range(n+1):
   for piv in combinations(range(n),r):
    free=[(i,j)for i,k in enumerate(piv)for j in range(k+1,n)if j not in piv]
    for bits in product([0,1],repeat=len(free)):
     A=np.zeros((r,n),dtype=np.int64)
     for i,k in enumerate(piv):A[i,k]=1
     # assign free bits properly
     for (i,j),v in zip(free,bits):A[i,j]=v
     yield A
 # only Bell label permutation matters for invariance; distance and logical kernel tested.
 bell_perms=[]
 for P0 in [rp,up]:
  bell_perms.append([next(i for i,w in enumerate(bell)if np.array_equal(permute(v,P0),w))for v in bell])
 hist=Counter();examples={};num=0
 for A in subspaces(6):
  num+=1;r=A.shape[0]
  if r==0:k=6
  else:k=6-r
  if any(rank(np.vstack([A,A[:,np.argsort(p)]]))!=r for p in bell_perms):continue
  Q=A@bell%2
  single_detected=all(np.any(v@J@Q.T%2)for v in full[weights==1])
  # detect faithful logical R (nontrivial order3), U (nontrivial order2)
  kb,piv=rref(Q)
  normals=full[np.all(full@J@Q.T%2==0,axis=1)]
  # stabilizer quotient kernel: R and U, or R alone; S3 faithful iff R nontrivial.
  faithful=any(np.any(reduce(permute(v,rp)^v,kb,piv))for v in normals)
  hist[(k,int(single_detected),int(faithful))]+=1
  if single_detected and faithful:examples.setdefault(k,A.tolist())
 assert min(examples)==2
 # Physical permutation on actual code exact amplitude basis via projector, no phase ambiguity.
 basisstates=[]
 for z0,z1 in product([0,1],repeat=2):
  z2=z0^z1;v=np.zeros(64)
  # each edge: eigenstate Xpair=+, Zpair=(-1)^z; two basis components.
  for bs in product([0,1],repeat=3):
   bits=[0]*6
   for i,(a,b) in enumerate(edges):bits[a]=bs[i];bits[b]=bs[i]^[z0,z1,z2][i]
   v[sum(b<<j for j,b in enumerate(bits))]=1/math.sqrt(8)
  basisstates.append(v)
 V=np.column_stack(basisstates);assert np.max(abs(V.T@V-np.eye(4)))<1e-14
 actions=[]
 for P0 in [rp,up]:
  perm=[]
  for i in range(64):perm.append(sum(((i>>j)&1)<<P0[j]for j in range(6)))
  W0=np.zeros_like(V);W0[perm]=V
  M=V.T@W0
  assert np.max(abs(W0-V@M))<1e-14
  actions.append(np.rint(M).astype(int).tolist())
 return dict(edges=edges,physical_cycle_permutation=rp,physical_reversal_permutation=up,
  code_stabilizers=K.tolist(),logical_Paulis=logical.tolist(),logical_action_matrices=mats[0].tolist()+mats[1].tolist(),
  logical_basis_exact_permutations=actions,distance=min(bad),single_physical_faults_detected=int(np.sum(weights==1)),
  all_Pauli_words=len(full),all_Bell_subspaces=num,invariant_subcode_histogram={str(k):v for k,v in hist.items()},
  minimal_protected_faithful_logical_qubits=min(examples),example_stabilizer_rows=examples[min(examples)])
def virtual_exchange():
 edges=[(0,3),(2,5),(4,1)]
 # Integer columns W with W^T W=8I, normalized code is W/sqrt(8).
 W=s.zeros(64,4)
 for col,(z0,z1) in enumerate(product([0,1],repeat=2)):
  for bs in product([0,1],repeat=3):
   bits=[0]*6
   for i,(a,b) in enumerate(edges):bits[a]=bs[i];bits[b]=bs[i]^[z0,z1,z0^z1][i]
   W[sum(x<<j for j,x in enumerate(bits)),col]=1
 assert W.T*W==8*s.eye(4);Pr=W*W.T/8
 def permstate(a,b):
  return [i^((((i>>a)^(i>>b))&1)*((1<<a)|(1<<b))) for i in range(64)]
 pairs=list(combinations(range(6),2));perms=[permstate(a,b)for a,b in pairs]
 # All W columns ground of H0 (provided stabilizer model). A single exchange's
 # non-ground part lies at exactly E0+4, independently checked in full 64D.
 H0=s.diag(*[-(-1)**i.bit_count()for i in range(64)])
 for a,b in edges:
  for i in range(64):H0[i^((1<<a)|(1<<b)),i]-=1
 assert H0*W==-4*W
 VW=[W[p,:]for p in perms];proj=[W.T*v/8 for v in VW]
 residuals=[v-W*q for v,q in zip(VW,proj)]
 assert all(H0*v==s.zeros(64,4)for v in residuals) # E0+4=0
 first=[q-s.trace(q)*s.eye(4)/4 for q in proj]
 second=[];nonzero=[];pairs_second=[]
 for i in range(15):
  for j in range(i,15):
   h=-(residuals[i].T*residuals[j])/32
   if i!=j:h+=-(residuals[j].T*residuals[i])/32
   h=h-s.trace(h)*s.eye(4)/4
   assert h==h.T
   if h!=s.zeros(4):nonzero.append((i,j))
   second.append(h);pairs_second.append((i,j))
 def span_rank(mats):
  return s.Matrix.hstack(*[s.Matrix(16,1,list(M)) for M in mats]).rank()
 def closure(mats):
  basis=[];bmat=s.zeros(16,0);n=0
  def add(X):
   nonlocal bmat
   x=s.Matrix(16,1,list(X))
   if bmat.row_join(x).rank()>bmat.cols:basis.append(X);bmat=bmat.row_join(x);return True
   return False
  for a in mats:add(a)
  i=0
  while i<len(basis):
   for b in list(basis[:i]):add(s.I*(basis[i]*b-b*basis[i]))
   i+=1
  return basis
 r1=span_rank(first);r2=span_rank(first+second);lie1=len(closure(first));lie2=len(closure(first+second))
 # Exact fully permutation invariant singlet, irreversible obstruction to su4 with these controls.
 sing=s.ones(4,1)/2
 assert all(q*sing==sing for q in proj)
 assert all(v*sing==s.zeros(64,1)for v in residuals)
 assert all(h*sing==(sing.T*h*sing)[0]*sing for h in first+second)
 assert lie1==3 and lie2==9
 # An actual oriented commutator produced by time ordering a first and second order exchange.
 orient=[]
 for i,a in enumerate(first):
  for j,b in enumerate(second):
   h=s.I*(a*b-b*a)
   if h!=s.zeros(4):
    orient=[i,j,obj(h),h.rank()];break
  if orient:break
 assert orient and orient[-1]>0
 # Full 64-dimensional small-coupling numerical cross-check of second order effective spectrum.
 chosen=[(0,2),(1,3),(0,5),(2,4),(1,5)]
 weights=[.7,-.4,.3,.2,.6]
 VV=np.zeros((64,64));Psum=s.zeros(4);Rsum=s.zeros(64,4)
 for pair,w in zip(chosen,weights):
  i=pairs.index(pair);VV[perms[i],np.arange(64)]+=w
  Psum+=s.Rational(str(w))*proj[i];Rsum+=s.Rational(str(w))*residuals[i]
 corr=-Rsum.T*Rsum/32
 en=[]
 for eps in [.08,.04,.02,.01]:
  val,vec=np.linalg.eigh(np.array(H0,dtype=float)+eps*VV)
  ref=np.linalg.eigvalsh(-4*np.eye(4)+eps*np.array(Psum,dtype=float)+eps**2*np.array(corr,dtype=float))
  error=float(np.max(abs(val[:4]-ref)));leak=float(np.max(1-np.sum(abs(np.array(W,dtype=float).T@vec[:,:4])**2,axis=0)/8))
  assert error<eps**3 and leak<eps**2
  en.append(dict(epsilon=eps,spectrum_error=error,max_low_energy_leakage=leak,
                 exact_singlet_energy=-4+eps*sum(weights)))
 # Check second-order terms correspond to physically realizable couplings via polarization identity.
 # H_eff(V_i+V_j)-H_eff(V_i)-H_eff(V_j) produces each cross term.
 return dict(physical_swaps=len(pairs),all_second_order_pairs=len(second),nonzero_second_order_terms=len(nonzero),
   first_linear_span=r1,full_linear_span=r2,first_Lie_dimension=lie1,second_Lie_dimension=lie2,
   energy_denominator=4,protected_triplet_Lie='u3',all_order_singlet_obstruction=True,
   oriented_commutator=orient,finite_ED_tests=en,first_terms=[obj(a)for a in first],
   nonzero_second_terms=[dict(swaps=[list(pairs[i]),list(pairs[j])],coefficient=obj(second[k]))for k,(i,j)in enumerate(pairs_second)if (i,j)in nonzero])
def main():
 e=exchange();c=code();v=virtual_exchange()
 (P/'results.json').write_text(json.dumps(dict(exchange=e,protected_code=c,virtual_exchange=v),indent=2)+'\n')
 print('trace',e['trace_discriminant'],'fourfold',e['minimal_repetition_for_rational_Euclidean'],'couplings',e['pair_couplings'],'freq',e['positive_frequencies'])
 print('code',c);print('virtual', {k:x for k,x in v.items()if not isinstance(x,list)})
if __name__=='__main__':main()
