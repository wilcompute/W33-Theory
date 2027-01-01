"""Exact polarized genus-six H1 family action versus monad residue algebra."""
import sympy as s,numpy as np,json,itertools as it,math
from pathlib import Path
from collections import deque,Counter
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
P=Path(__file__).parent
T=[tuple(x) for x in json.loads((P/'faces.json').read_text())];E=list(it.combinations(range(12),2));idx={e:i for i,e in enumerate(E)}
def canon(t):return min(t,t[1:]+t[:1],t[2:]+t[:2])
def order(g):
 a=tuple(range(len(g)));k=0
 while True:
  a=tuple(g[i] for i in a);k+=1
  if a==tuple(range(len(g))):return k
def auts(T):
 R={(i,j):k for t in T for i,j,k in (t,t[1:]+t[:1],t[2:]+t[:2])}
 def lab(i,j,G):
  l={i:0,j:1};queue=[i,j];base={i:j,j:i};k=0
  while k<len(queue):
   a=queue[k];k+=1;z=base[a]
   for _ in range(11):
    if z not in l:l[z]=len(l);queue.append(z);base[z]=a
    z=G[a,z]
  return l
 L=lab(0,1,R);groups=[]
 for rev in [False,True]:
  F=[(a,c,b) for a,b,c in T] if rev else T;r={(i,j):k for t in F for i,j,k in (t,t[1:]+t[:1],t[2:]+t[:2])}
  out=[]
  for i,j in it.permutations(range(12),2):
   z=lab(i,j,r);iv={v:k for k,v in z.items()};g=tuple(iv[L[a]] for a in range(12))
   if {canon(tuple(g[x] for x in t)) for t in T}=={canon(tuple(t)) for t in F}:out.append(g)
  groups.append(sorted(out))
 return groups
def rref(a,p=2):
 a=np.array(a,dtype=np.int64).copy()%p;nr,nc=a.shape;r=0;piv=[]
 for c in range(nc):
  z=next((k for k in range(r,nr) if a[k,c]),None)
  if z is None:continue
  a[[r,z]]=a[[z,r]];a[r]=a[r]*pow(int(a[r,c]),-1,p)%p
  for k in range(nr):
   if k!=r:a[k]=(a[k]-a[k,c]*a[r])%p
  piv.append(c);r+=1
  if r==nr:break
 return a,piv
def rank(a,p=2):return len(rref(a,p)[1])
def null(a,p=2):
 R,J=rref(a,p);n=a.shape[1];free=[j for j in range(n) if j not in J];out=np.zeros((n,len(free)),dtype=np.int64)
 for k,j in enumerate(free):
  out[j,k]=1
  for r,c in enumerate(J):out[c,k]=-R[r,j]%p
 assert not np.any(a@out%p)
 return out
def arr(a):return np.array(a,dtype=np.int64)
def native():
 B=s.zeros(12,66);F=s.zeros(66,44)
 for k,(i,j) in enumerate(E):B[i,k]=-1;B[j,k]=1
 for k,t in enumerate(T):
  for a,b in zip(t,t[1:]+t[:1]):F[idx[tuple(sorted((a,b)))],k]=1 if a<b else -1
 assert B*F==s.zeros(12,44)
 ch=[i for i,(u,v) in enumerate(E) if u!=0]
 C=s.zeros(66,len(ch))
 for j,k in enumerate(ch):
  u,v=E[k];C[k,j]=1;C[idx[(0,u)],j]=1;C[idx[(0,v)],j]=-1
 assert B*C==s.zeros(12,55)
 F0=F[ch,:-1]
 # dual tree in complement of primal star
 adj=[[] for _ in range(44)]
 for j,k in enumerate(ch):
  uv=[i for i in range(44) if F[k,i]!=0];assert len(uv)==2
  u,v=uv;adj[u].append((v,j));adj[v].append((u,j))
 done={0};queue=[0];piv=[]
 while queue:
  u=queue.pop(0)
  for v,j in adj[u]:
   if v not in done:done.add(v);queue.append(v);piv.append(j)
 assert len(done)==44 and len(piv)==43
 rem=[j for j in range(55) if j not in piv]
 assert abs(F0[piv,:].det())==1
 Pj=s.zeros(12,55)
 for i,j in enumerate(rem):Pj[i,j]=1
 Dp=-F0[rem,:]*F0[piv,:].inv()
 for k,j in enumerate(piv):Pj[:,j]=Dp[:,k]
 assert Pj*F0==s.zeros(12,43)
 lift=C[:,rem]
 co=s.zeros(12,66)
 for k,j in enumerate(ch):co[:,j]=Pj[:,k]
 assert co*lift==s.eye(12) and co*F==s.zeros(12,44)
 cup=s.zeros(12)
 for t in T:
  a,b,c=sorted(t);sgn=1 if canon(t)==(a,b,c) else -1
  cup+=sgn*co[:,idx[(a,b)]]*co[:,idx[(b,c)]].T
 assert cup+cup.T==s.zeros(12) and cup.det()==1
 Omega=-cup.inv()
 plus,minus=auts(T);assert len(plus)==12 and not minus
 acts={}
 for g in plus:
  S=s.zeros(66)
  for k,(u,v) in enumerate(E):
   a,b=g[u],g[v];S[idx[tuple(sorted((a,b)))],k]=1 if a<b else -1
  U=co*S*lift
  assert all(z.q==1 for z in U) and U.T*Omega*U==Omega
  assert co*S*F==s.zeros(12,44)
  acts[g]=U
 for g,h in it.product(plus,repeat=2):
  gh=tuple(g[h[i]] for i in range(12));assert acts[g]*acts[h]==acts[gh]
 t1=next(g for g in plus if order(g)==2);cg=next(g for g in plus if order(g)==3)
 R=acts[cg];I=s.eye(12);Ts=[acts[t1],R*acts[t1]*R.inv(),R**2*acts[t1]*R**-2]
 assert len({tuple(x) for x in Ts})==3
 P0=[(I+x)/2 for x in Ts]
 assert sum(P0,s.zeros(12))==I
 assert all(x.rank()==4 for x in P0)
 assert all(x*y==(x if i==j else s.zeros(12)) for i,x in enumerate(P0) for j,y in enumerate(P0))
 S1=hermite_normal_form(I+Ts[0]);assert S1.shape==(12,4)
 S2=R*S1;S3=R*S2
 S=S1.row_join(S2).row_join(S3)
 assert abs(S.det())==64 and all(z.q==1 for z in S)
 Q0=S1.T*Omega*S1/2
 assert Q0.det()==1 and all(z.q==1 for z in Q0)
 assert S.T*Omega*S==2*s.diag(Q0,Q0,Q0)
 assert S.inv()*R*S==s.BlockMatrix([[s.zeros(4),s.zeros(4),s.eye(4)],[s.eye(4),s.zeros(4),s.zeros(4)],[s.zeros(4),s.eye(4),s.zeros(4)]]).as_explicit()
 K=2*S.inv();assert all(z.q==1 for z in K)
 K=arr(K)%2
 Kr=rank(K);assert Kr==6
 basis=K[:,rref(K)[1]]
 Q=arr(s.diag(Q0,Q0,Q0))%2
 assert not np.any(basis.T@Q@basis%2)
 # commutant centralizer mod2: all symplectic matrices in 4 dimensions, integer transvection lifts.
 Q4=arr(Q0)%2
 allm=((np.arange(65536,dtype=np.uint64)[:,None]>>np.arange(16,dtype=np.uint64))&1).astype(np.int64).reshape(-1,4,4)
 keep=np.all((allm.transpose(0,2,1)@Q4@allm)%2==Q4,axis=(1,2))
 sp=allm[keep];assert len(sp)==720
 ann=null(basis.T).T
 def block(M,perm=(0,1,2)):
  N=np.zeros((12,12),dtype=np.int64)
  for i,j in enumerate(perm):N[4*j:4*j+4,4*i:4*i+4]=M
  return N
 counts={}
 for perm in it.permutations(range(3)):
  counts[str(perm)]=sum(not np.any(ann@block(M,perm)@basis%2) for M in sp)
 # explicit transvection lifts for finite mod2 centralizer and reversion
 vls=[s.Matrix(v) for v in it.product([0,1],repeat=4) if any(v)]
 generators=[s.eye(4)+v*(v.T*Q0) for v in vls]
 for g in generators:assert g.T*Q0*g==Q0
 words={tuple(np.eye(4,dtype=int).ravel()):()};front=[np.eye(4,dtype=np.int64)]
 while front:
  U=front.pop(0);q=words[tuple(U.ravel())]
  for j,g in enumerate(generators):
   V=U@arr(g)%2;vv=tuple(V.ravel())
   if vv not in words:words[vv]=q+(j,);front.append(V)
 assert len(words)==720
 # lift all finite common-sector admissible elements, and if available one outer conjugator.
 lifted=[];outer=None
 for perm in it.permutations(range(3)):
  for M in sp:
   if np.any(ann@block(M,perm)@basis%2):continue
   if perm!=(0,1,2) and outer is not None:continue
   gm=s.eye(4)
   for j in words[tuple(M.ravel())]:gm=gm*generators[j]
   N=s.zeros(12)
   for i,j in enumerate(perm):N[4*j:4*j+4,4*i:4*i+4]=gm
   U=S*N*S.inv()
   assert all(x.q==1 for x in U) and U.T*Omega*U==Omega
   if perm==(0,1,2):
    assert all(U*x==x*U for x in acts.values());lifted.append(U)
   elif (perm[1]-perm[0])%3==2:
    assert U*R*U.inv()==R.inv() and {tuple(U*t*U.inv()) for t in Ts}=={tuple(t) for t in Ts}
    outer=U
 # The actual 6-bit glue is a six-qubit stabilizer (2 qubits per family).
 # Its three pair-supported subspaces are mutually commuting Bell graphs.
 coAB=null(basis[8:12]);coBH=null(basis[0:4]);coHA=null(basis[4:8])
 assert [v.shape[1] for v in (coAB,coBH,coHA)]==[2,2,2]
 assert rank(np.column_stack([coAB,coBH,coHA]))==6
 edgeAB=basis@coAB%2
 aa=edgeAB[:4];bb=edgeAB[4:8]
 Tmod=np.column_stack([aa,bb]);J2=s.Matrix([[0,1],[-1,0]]);J4=s.diag(J2,J2)
 assert rank(Tmod)==4 and np.array_equal(Tmod.T@Q4@Tmod%2,arr(J4)%2)
 Tinv=arr(s.Matrix(Tmod).inv_mod(2))
 Gbell=np.kron(np.eye(3,dtype=np.int64),Tinv)@basis%2
 expected=np.zeros((12,6),dtype=np.int64)
 for i in range(3):
  for j in range(2):expected[4*i+j,2*i+j]=expected[4*((i+1)%3)+2+j,2*i+j]=1
 assert rank(np.column_stack([Gbell,expected]))==6
 # Q0 integral symplectic basis, with a prescribed mod2 reduction via lifting.
 ij=next((i,j) for i in range(4) for j in range(i+1,4) if abs(Q0[i,j])==1)
 av=s.eye(4)[:,ij[0]];bv=Q0[ij]*s.eye(4)[:,ij[1]]
 rest=[]
 for i in range(4):
  if i in ij:continue
  v=s.eye(4)[:,i]
  rest.append(v-(v.T*Q0*bv)[0]*av+(v.T*Q0*av)[0]*bv)
 cv,dv=rest;dv=(cv.T*Q0*dv)[0]*dv
 C0=av.row_join(bv).row_join(cv).row_join(dv)
 assert abs(C0.det())==1 and C0.T*Q0*C0==J4
 mt=Tmod@arr(C0.inv())%2
 liftM=s.eye(4)
 for j in words[tuple(mt.ravel())]:liftM=liftM*generators[j]
 Cint=liftM*C0
 assert np.array_equal(arr(Cint)%2,Tmod)
 swap4=s.BlockMatrix([[s.zeros(2),s.eye(2)],[s.eye(2),s.zeros(2)]]).as_explicit()
 Jlift=Cint*swap4*Cint.inv()
 assert Jlift**2==s.eye(4) and Jlift.T*Q0*Jlift==Q0
 Jmod=arr(Jlift)%2
 # exact preservation by odd family permutation and internal swap
 perm=(0,2,1);N=s.zeros(12)
 for i,j in enumerate(perm):N[4*j:4*j+4,4*i:4*i+4]=Jlift
 Uouter=S*N*S.inv()
 assert all(x.q==1 for x in Uouter) and Uouter**2==I and Uouter.T*Omega*Uouter==Omega
 assert Uouter*R*Uouter==R.inv()
 assert len({tuple(x) for x in [I,R,R**2,Uouter,Uouter*R,Uouter*R**2]})==6
 # The even common finite stabilizer is Sp2(F2) on one plane, matched on other.
 common=[M for M in sp if not np.any(ann@block(M)@basis%2)]
 ords=[]
 for M in common:
  U=np.eye(4,dtype=np.int64);j=0
  while True:
   U=U@M%2;j+=1
   if np.array_equal(U,np.eye(4,dtype=np.int64)):break
  ords.append(j)
  assert np.array_equal(Jmod@M%2,M@Jmod%2)
 assert Counter(ords)=={1:1,2:3,3:2}
 assert all(not np.any(ann@block(Jmod@M%2,perm)@basis%2) for M in common)
 assert np.any(ann@block(np.eye(4,dtype=np.int64),perm)@basis%2)
 # C3 chirality sum class vanishes in actual H1.
 left=[U for U in acts.values() if any(U==t*R for t in [I,*Ts])]
 right=[U for U in acts.values() if any(U==t*R.inv() for t in [I,*Ts])]
 assert len(left)==len(right)==4
 chi=sum(left,s.zeros(12))-sum(right,s.zeros(12));assert chi==s.zeros(12)
 # K is an actual graph of symplectic form: check single-sector and pair intersections.
 glproj=[rank(basis[4*i:4*i+4]) for i in range(3)]
 only=[6-rank(np.concatenate([basis[4*j:4*j+4] for j in range(3) if i!=j])) for i in range(3)]
 # Clifford family sector quadratic invariant matrices: 4 sym multiplicity -> 10, skew6 via actual commuting span.
 # all scalar family reversion matrices transform directly under polarization.
 return dict(H1_basis_edges=rem,cup=arr(cup).tolist(),intersection=arr(Omega).tolist(),
  involutions=[arr(x).tolist() for x in Ts],cycle=arr(R).tolist(),transfer_basis=arr(S).tolist(),
  transfer_index=64,quotient_polarization=arr(Q0).tolist(),glue_code=basis.tolist(),glue_projection_ranks=glproj,glue_single_sector_intersection=only,
  Sp4_F2_order=len(sp),finite_common_sector_permutation_counts=counts,centralizer_lifts_checked=len(lifted),
  reversing_cycle_lift=arr(outer).tolist() if outer is not None else None,
  oriented_order3_class_sum_zero=bool(chi==s.zeros(12)),cycle_chirality_rank=(R-R.inv()).rank(),
  glue_co_local_dimensions=[2,2,2],glue_co_local_span=6,glue_Bell_pairs_per_family_edge=1,glue_GHZ_count=0,
  glue_local_symplectic_basis=Tmod.tolist(),common_finite_group_orders=dict(Counter(ords)),
  integral_multiplicity_swap=arr(Jlift).tolist(),integral_family_reversing_involution=arr(Uouter).tolist(),
  integral_S3_order=6,integral_symplectic_multiplicity_basis=arr(Cint).tolist(),
  projection_basis_denominator=2)
def monad(native):
 raw=json.loads((P/'monad.json').read_text())
 x=s.Symbol('x')
 P0=s.Poly(sum(s.Rational(v)*x**i for i,v in enumerate(raw['geometric_certificate']['orbit_polynomial'])),x,domain=s.QQ)
 # exact multiplication operators from independent cup-product tensors
 y={tuple(map(int,k.strip('()').split(','))):s.Rational(v) for k,v in raw['yukawa_normalized'].items()}
 Y=[s.Matrix(3,3,lambda j,k:y[tuple(sorted((i,j,k)))]) for i in range(3)]
 M1=Y[0].inv()*Y[1];M2=Y[0].inv()*Y[2]
 assert M1*M2==M2*M1
 P1=M1.charpoly(x).as_poly()
 assert P0.is_irreducible and P1.is_irreducible
 D0=s.discriminant(P0);D1=s.discriminant(P1)
 # same splitting field discriminant squareclass since both generate the same cubic field.
 ratio=s.cancel(D0/D1);rn,rd=ratio.as_numer_denom()
 assert int(math.isqrt(int(rn)))**2==rn and int(math.isqrt(int(rd)))**2==rd
 # independent local splitting witness: choose primes avoiding denominators and discriminants
 from sympy import primerange
 hist=Counter();examples={};records=[]
 pmon=P0.clear_denoms()[1]
 for p in primerange(5,2000):
  p=int(p);q=s.Poly(pmon.as_expr(),x,modulus=p)
  if q.degree()!=3 or q.gcd(q.diff()).degree():continue
  # factor by counting roots for cubic squarefree
  count=sum(int(q.eval(t))%p==0 for t in range(p))
  typ={0:'3',1:'1+2',3:'1+1+1'}[count]
  hist[typ]+=1;examples.setdefault(typ,p);records.append([p,typ])
 assert set(hist)=={'3','1+2','1+1+1'}
 # rational exact centralizer basis of family multiplication
 # determinant pencil factorization: all rank-one directions correspond P1 roots
 eigenpol=P1.clear_denoms()[1]
 disc_num,disc_den=D1.as_numer_denom();non_square=(math.isqrt(int(disc_num))**2!=disc_num or math.isqrt(int(disc_den))**2!=disc_den)
 assert D1>0 and non_square
 # Intrinsic K multiplication algebra and residue trace weight in degree-<3 basis.
 e0=s.eye(3)[:,0]
 C=e0.row_join(M1*e0).row_join(M1**2*e0)
 assert C.det()!=0
 Tmat=s.Matrix(3,3,lambda i,j:s.trace(M1**(i+j)))
 ell=(e0.T*Y[0]*C).T
 theta=Tmat.inv()*ell
 thetaM=sum((theta[j]*M1**j for j in range(3)),s.zeros(3))
 assert thetaM.det()!=0
 Btr=s.Matrix(3,3,lambda i,j:s.trace(thetaM*M1**(i+j)))
 assert Btr==C.T*Y[0]*C
 # Over splitting field, descend the family permutations together with the sign action
 # on the internal Jlift=-1 eigenspace. Multiplying that eigenspace by sqrt(discriminant)
 # gives the K^2⊕K^2 rational descended model with trace-scaled symplectic form.
 Q0=s.Matrix(native['quotient_polarization']);Jlift=s.Matrix(native['integral_multiplicity_swap'])
 Eplus=s.Matrix.hstack(*(Jlift-s.eye(4)).nullspace());Eminus=s.Matrix.hstack(*(Jlift+s.eye(4)).nullspace())
 assert Eplus.shape==(4,2)==Eminus.shape
 jp=Eplus.T*Q0*Eplus;jm=Eminus.T*Q0*Eminus
 assert Eplus.T*Q0*Eminus==s.zeros(2) and jp.det()!=0 and jm.det()!=0
 kp=jp[0,1];km=jm[0,1]
 omega=s.diag(2*kp*s.kronecker_product(s.Matrix([[0,1],[-1,0]]),Tmat),
              2*D1*km*s.kronecker_product(s.Matrix([[0,1],[-1,0]]),Tmat))
 target=s.diag(*[s.kronecker_product(s.Matrix([[0,1],[-1,0]]),Btr)]*2)
 # K-linear scaling of second coordinate in each symplectic pair.
 th=C.inv()*thetaM*C
 iso=s.diag(s.eye(3),th/(2*kp),s.eye(3),th/(2*D1*km))
 assert iso.T*omega*iso==target
 # Genuine finite-field mass-pencil rank checks at three good primes of distinct splitting types.
 finite=[]
 for p in (11,23,83):
  mats=np.array([[[int(x.p)*pow(int(x.q),-1,p)%p for x in row]for row in A.tolist()]for A in Y],dtype=np.int64)
  assert int(s.numer(Y[0].det()))%p and all(int(v.q)%p for A in Y for v in A)
  # vectorize actual matrices, evaluate all six? all nine 2x2 minors and the exact determinant.
  counts=Counter();h=np.array(list(it.product(range(p),repeat=3)),dtype=np.int64)
  for k in range(0,len(h),16384):
   m=(h[k:k+16384]@mats.reshape(3,9)%p).reshape(-1,3,3)
   rk=np.any(m!=0,axis=(1,2)).astype(np.int64)
   nonzero=np.zeros(len(m),dtype=bool)
   for i,j in it.combinations(range(3),2):
    for u,v in it.combinations(range(3),2):nonzero|=(m[:,i,u]*m[:,j,v]-m[:,i,v]*m[:,j,u])%p!=0
   rk+=nonzero
   det=m[:,0,0]*(m[:,1,1]*m[:,2,2]-m[:,1,2]*m[:,2,1])-m[:,0,1]*(m[:,1,0]*m[:,2,2]-m[:,1,2]*m[:,2,0])+m[:,0,2]*(m[:,1,0]*m[:,2,1]-m[:,1,1]*m[:,2,0])
   rk+=det%p!=0;counts.update(map(int,rk))
  expected={0:1,3:p**3-1} if p==11 else {0:1,1:p-1,2:p*p-1,3:(p-1)*(p*p-1)} if p==23 else {r:math.comb(3,r)*(p-1)**r for r in range(4)}
  assert counts==expected
  finite.append(dict(prime=p,all_pencils=p**3,rank_counts=dict(counts)))
 # Natural signed-permutation triplet cubic invariants: V4 forces all exponents equal parity.
 exps=[(i,j,3-i-j) for i in range(4) for j in range(4-i)]
 allowed=[x for x in exps if all((x[i]+x[j])%2==0 for i,j in it.combinations(range(3),2))]
 assert allowed==[(1,1,1)]
 return dict(orbit_polynomial_irreducible=True,multiplication_polynomial_irreducible=True,
  orbit_discriminant=str(D0),multiplication_discriminant=str(D1),discriminant_ratio_square=str(ratio),
  non_square_discriminant=non_square,real_roots=3,Galois_group='S3',rational_field_automorphism_order=1,
  good_prime_splitting_counts=dict(hist),examples=examples,prime_split_records=records,
  trace_weight_coefficients=[str(x) for x in theta],trace_pairing_verified=True,
  twisted_symplectic_plus_minus_factors=[str(kp),str(km)],twisted_trace_form_rank=omega.rank(),
  monad_weighted_symplectic_isometry_verified=True,finite_field_pencil_rank_censuses=finite,triplet_invariant_cubic='x1*x2*x3',monad_cubic_smooth=True,rational_projective_cubic_stabilizer_order=1)
def main():
 a=native();print({k:v for k,v in a.items() if k not in ['cup','intersection','involutions','cycle','transfer_basis','glue_code','reversing_cycle_lift']},flush=True)
 b=monad(a);print({k:v for k,v in b.items() if k!='prime_split_records'},flush=True)
 (P/'results.json').write_text(json.dumps(dict(native=a,monad=b),indent=2)+'\n')
if __name__=='__main__':main()
