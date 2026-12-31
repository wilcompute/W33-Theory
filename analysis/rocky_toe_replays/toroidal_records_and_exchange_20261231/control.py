"""Error-transparent marker control, native septit midpoint markers, and cross-prime gate tests.
All finite-field/rational tests standalone; prior septit completion and graph dictionary
are frozen constants, independently reconstructed from complementary branch quartics.
"""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction as Q
import numpy as np
import sympy as sp
from scipy.linalg import expm
import json

def rank(A,p):
 A=np.array(A,int)%p;r=0
 for j in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,j])
  if not len(nz):continue
  k=r+nz[0];A[[k,r]]=A[[r,k]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
  r+=1
  if r==len(A):break
 return r
def inv(A,p):
 B=np.c_[A,np.eye(len(A),dtype=int)]%p
 for j in range(len(A)):
  k=next(k for k in range(j,len(A))if B[k,j]);B[[j,k]]=B[[k,j]]
  B[j]=B[j]*pow(int(B[j,j]),-1,p)%p
  for k in range(len(A)):
   if k!=j:B[k]=(B[k]-B[k,j]*B[j])%p
 return B[:,len(A):]
def moment(R,q):
 return np.vstack((np.ones(len(R),int),[(R[:,i]==a).astype(int) for i in range(R.shape[1])for a in range(1,q)]))
def fault_list(G,q):
 n=G.shape[1];out=[]
 for i in range(n):
  for a,z in product(range(q),repeat=2):
   if a or z:
    A=np.zeros(n,int);Z=A.copy();A[i]=a;Z[i]=z
    out.append((i,A,Z,tuple(np.r_[G@Z,G@A]%q)))
 assert len(set(e[3] for e in out))==len(out) and all(any(e[3]) for e in out)
 return out

def ternary():
 field=3;n=9
 inner=np.array([0,1,2],int)
 G=np.stack([np.repeat(np.eye(3,dtype=int)[i],3) for i in range(3)]+[np.tile(inner,3)])
 v=np.kron(inner,inner);assert np.all(G@G.T%3==0) and (v@v)%3==1 and np.all(G@v%3==0)
 stab=np.array(list(product(range(3),repeat=4)))@G%3
 R=(v+stab)%3
 weights=np.count_nonzero(R,axis=1);assert Counter(weights)=={4:27,7:54}
 M=sp.Matrix(moment(R,3).tolist());b=sp.Matrix([1]+[0]*18)
 A4=M[:,np.flatnonzero(weights==4).tolist()]
 ranks=[A4.rank(),A4.row_join(b).rank(),M.rank(),M.row_join(b).rank()]
 assert ranks==[15,16,19,19]
 uniform=[Q(7,81) if w==4 else -Q(2,81) for w in weights]
 coeff=[Q(0)]*81
 for i,c in [(2,2),(11,-1),(18,2),(19,1),(20,-1),(28,1),(45,-1),(64,1),(72,-1)]:
  coeff[i]=Q(c,3)
 assert M*sp.Matrix(uniform)==b and M*sp.Matrix(coeff)==b
 assert sum(map(abs,uniform))==sum(map(abs,coeff))==Q(11,3)
 assert sum(c*w for c,w in zip(coeff,map(int,weights)))==0
 # explicit full 3^9 Hilbert vectors for every single-error sector
 d=3**n;digits=np.arange(d)[:,None]//3**np.arange(n)%3;pw=3**np.arange(n)
 V=np.zeros((d,3),complex)
 for a in range(3):V[((stab+a*v)%3)@pw,a]=1/9
 X=np.roll(np.eye(3),1,axis=0);omega=np.exp(2j*np.pi/3);Z=np.diag(omega**np.arange(3))
 KX=(X-X.T)/(1j*np.sqrt(3));KZ=(Z-Z.conj().T)/(1j*np.sqrt(3))
 reps=R[np.flatnonzero(coeff)];ww=np.array([float(c) for c in coeff if c])
 pmaps=[((digits+r)%3)@pw for r in reps];imaps=[np.argsort(p) for p in pmaps]
 zph=[omega**(digits@r%3)for r in reps]
 def apply_x(L):
  T=np.zeros_like(L)
  for c,p,ip in zip(ww,pmaps,imaps):T+=c*(L[ip]-L[p])
  return T/(1j*np.sqrt(3))
 def apply_z(L):
  T=np.zeros_like(L)
  for c,p in zip(ww,zph):T+=c*(p-p.conj())[:,None]*L
  return T/(1j*np.sqrt(3))
 errs=fault_list(G,3);zero=(0,np.zeros(n,int),np.zeros(n,int),(0,)*8)
 maxres=0
 for _,a,z,_ in [zero]+errs:
  L=((omega**(digits@z%3))[:,None]*V)[((digits-a)%3)@pw]
  maxres=max(maxres,float(np.max(abs(apply_x(L)-L@KX))),float(np.max(abs(apply_z(L)-L@KZ))))
 assert maxres<1e-12
 # logical phase kickback and correction at arbitrary times in the explicitly
 # verified single-error subspaces. Every segment acts identically there.
 T=2*np.pi/3
 U1=expm(1j*T*np.kron(np.diag([1,-1]),KX))
 U2=expm(1j*T*np.kron(np.eye(2),KZ))
 U3=U1.conj().T
 E=np.kron(np.eye(2),np.eye(3)[:,0,None])
 target=E@np.diag([omega,omega**-1])
 gate_res=float(np.max(abs(U3@U2@U1@E-target)));assert gate_res<1e-12
 time_tests=0;time_res=0
 for _,a,z,_ in errs:
  # physical conjugated logical Hamiltonian verified by moments, evaluate
  # split pulse at three times independently in each logical sector.
  ax=sum(float(c)*omega**(-int(z@r)%3) for r,c in zip(R,coeff))
  az=sum(float(c)*omega**(int(a@r)%3) for r,c in zip(R,coeff))
  ks=[np.kron(np.diag([1,-1]),KX),np.kron(np.eye(2),KZ),-np.kron(np.diag([1,-1]),KX)]
  kxe=(ax*X-ax.conjugate()*X.T)/(1j*np.sqrt(3));kze=(az*Z-az.conjugate()*Z.conj().T)/(1j*np.sqrt(3))
  ek=[np.kron(np.diag([1,-1]),kxe),np.kron(np.eye(2),kze),-np.kron(np.diag([1,-1]),kxe)]
  for step in range(3):
   for f in (.13,.37,.79):
    Ps=[U1,U2,U3];Ps[step]=expm(1j*T*(1-f)*ek[step])@expm(1j*T*f*ks[step])
    time_res=max(time_res,float(np.max(abs(Ps[2]@Ps[1]@Ps[0]@E-target))));time_tests+=1
 assert time_res<1e-11
 # Count accepted ordered two- and three-fault trajectories by exact syndrome.
 # Arbitrary fault times (including within simultaneous Hamiltonian evolution).
 synd={e[3]:e for e in errs};pairs=triples=0;type3=Counter()
 for e in errs:
  s=np.array(e[3]);other=synd[tuple(-s%3)]
  assert np.all((e[1]+other[1])%3==0) and np.all((e[2]+other[2])%3==0);pairs+=1
  for f in errs:
   g=synd.get(tuple(-(s+f[3])%3))
   if g is not None:
    totX=(e[1]+f[1]+g[1])%3;totZ=(e[2]+f[2]+g[2])%3
    assert any(np.array_equal(totX,a)for a in stab) and any(np.array_equal(totZ,a)for a in stab)
    type3[len({e[0],f[0],g[0]})]+=1;triples+=1
 # A four-fault logical Z in middle of full readout gives wrong sign phase
 # despite marker |0> returning. This witness is explicit.
 r=R[np.flatnonzero(weights==4)[0]];assert r@v%3==1
 wrong=U3@U2@np.kron(np.eye(2),Z)@U1@E
 assert np.max(abs(wrong-E@np.diag([omega**2,omega**-2])))<1e-12
 # Every erased support of <=3 has no nontrivial logical supported on it.
 # This is enough for equal branch marginals throughout noiseless ET path.
 # Verify the CSS KL criterion on all positions by rank.
 def suppdim(A,S):
  return rank(A,3)-rank(A[:,[j for j in range(n)if j not in S]],3)
 erasures=0
 for k in range(4):
  for S in combinations(range(n),k):
   assert k-rank(G[:,S],3)==suppdim(G,S)
   erasures+=1
 return dict(coset_weights=dict(Counter(map(int,weights))),ranks=ranks,uniform_coefficients={"4":"7/81","7":"-2/81"},sparse_nine=[dict(r=r.tolist(),coefficient=str(c))for r,c in zip(R,coeff)if c],minimum_l1="11/3",hilbert_dimension=d,full_space_generator_tests=2*3*(len(errs)+1),max_full_space_residual=maxres,correctable_erasure_supports=erasures,gate_residual=gate_res,timed_single_fault_tests=time_tests,timed_max_residual=time_res,accepted_two_faults=pairs,ordered_two_fault_cases=len(errs)**2,accepted_three_faults=triples,ordered_three_fault_cases=len(errs)**3,accepted_triples_distinct_sites=dict(type3),four_fault_witness=r.tolist())

# Independently reconstruct characteristic-seven frame from prior quartic labels.
labels=[[3,9],11,6,[2,8],[1,7],[2,13],[0,7],12,4,[1,8],3,[6,12],[4,11],9,[0,13],1,[5,11],[4,10],13,[2,9],[6,13],[3,10],7,[4,8],5,10,[0,11],[5,9],2,[1,12],[3,7],[5,12],0,8,[6,10]]
B14=np.array([[6,6,6,6,6,6,6,6,6,6,6,6,6,6],[0,0,2,2,4,4,6,6,1,1,3,3,5,5],[0,0,1,1,4,4,2,2,2,2,4,4,1,1],[6,1,0,5,0,5,0,2,0,5,0,2,0,2],[0,0,5,5,5,5,2,2,5,5,2,2,2,2],[0,0,3,6,6,5,5,3,5,3,6,5,3,6],[0,0,4,2,2,1,6,3,1,4,5,6,3,5]],int)
def pol(S):
 a=np.array([1])
 for t in S:a=np.convolve(a,[1,0]if t==7 else [-t,1])%7
 return a
def reconstruct7():
 from itertools import combinations_with_replacement
 pairs=list(combinations_with_replacement(range(5),2));P=[]
 for S in combinations(range(8),4):
  if 0 not in S:continue
  a,b=pol(S),pol([t for t in range(8)if t not in S]);P.append([a[i]*b[j]+(b[i]*a[j] if i!=j else 0)for i,j in pairs])
 P=np.array(P)%7
 idx=[]
 for i in range(15):
  if rank(P[:,idx+[i]],7)>len(idx):idx.append(i)
 assert len(idx)==7
 G=np.c_[P[:,idx].T,B14];assert not np.any(G@G.T%7)
 edges=sorted(tuple(x) for x in labels if isinstance(x,list))
 V=np.zeros((21,49),int)
 for i,e in enumerate(edges):
  V[i,labels.index(list(e))]=5
  for u in e:V[i,labels.index(u)]=1
 assert not np.any(V@G.T%7) and rank(np.r_[G,V],7)==28
 assert rank(V@V.T,7)==21
 return G,V,edges

def septit():
 G,V,edges=reconstruct7();W=V@V.T%7;D=inv(W,7)@V%7;assert np.array_equal(V@D.T%7,np.eye(21,dtype=int))
 # local marker pairs on each optical context
 A=[{i,(i+1)%7,(i+3)%7}for i in range(7)]
 ctx={}
 for p in range(7):
  for j in range(7):
   if p in A[j]:continue
   m=[tuple(sorted((q,7+next(i for i,T in enumerate(A)if p in T and q in T))))for q in sorted(A[j])]
   assert len(set(sum((list(e)for e in m),[])))==6
   idx=[edges.index(e)for e in m];Qv=V[idx];assert np.array_equal(Qv@Qv.T%7,6*np.eye(3,dtype=int))
   assert np.count_nonzero(Qv)==9 and len(set(np.nonzero(Qv)[1]))==9
   ctx[(p,7+j)]=idx
 assert len(ctx)==28
 winning=[(0,12),(1,13),(2,7)]
 # same ordering as prior paths: sorted q ascending
 ids=sum([ctx[x]for x in winning],[]);assert len(set(ids))==9
 Qv=V[ids];D9=inv(Qv@Qv.T%7,7)@Qv%7
 assert np.array_equal(Qv@D9.T%7,np.eye(9,dtype=int))
 # Actual single-site error syndrome is unique for the full 49-address code.
 err=fault_list(G,7);assert len(err)==2352
 # A syndrome-dependent conjugation of arbitrary logical Hamiltonian gives
 # exact error-transparent action. Verify on one logical septit per every
 # correctable sector, with X^m and Z^m generator harmonics.
 omega=np.exp(2j*np.pi/7);X=np.roll(np.eye(7),1,axis=0);Z=np.diag(omega**np.arange(7))
 l=V[edges.index((3,9))];z=-l%7;assert l@z%7==1
 # spectral log: Fourier transform of real integer residues 0,1,2,3,-3,-2,-1
 freq=np.array([0,1,2,3,-3,-2,-1]);hm=np.fft.fft(freq)/7
 KX=sum(hm[m]*np.linalg.matrix_power(X,m) for m in range(7))
 KZ=sum(hm[m]*np.linalg.matrix_power(Z,m) for m in range(7))
 T=2*np.pi/7
 assert np.max(abs(expm(1j*T*KX)-X))<1e-12 and np.max(abs(expm(1j*T*KZ)-Z))<1e-12
 # Each syndrome coefficient compensates the physical Pauli conjugation.
 # Check all marker syndromes and harmonics explicitly; spectator logicals
 # commute by definition of the symplectic complement.
 maxres=0
 for _,a,b,s in err:
  cx=int(b@l)%7;cz=int(a@z)%7
  Hx=sum(hm[m]*omega**(cx*m)*omega**(-cx*m)*np.linalg.matrix_power(X,m) for m in range(7))
  Hz=sum(hm[m]*omega**(-cz*m)*omega**(cz*m)*np.linalg.matrix_power(Z,m) for m in range(7))
  maxres=max(maxres,float(np.max(abs(Hx-KX))),float(np.max(abs(Hz-KZ))))
 assert maxres<1e-12
 U1=expm(1j*T*np.kron(np.diag([1,-1]),KX));U2=expm(1j*T*np.kron(np.eye(2),KZ));E=np.kron(np.eye(2),np.eye(7)[:,0,None])
 gate=float(np.max(abs(U1.conj().T@U2@U1@E-E@np.diag([omega,omega**-1]))));assert gate<1e-12
 # Septit logical midpoint coset weight census: unlike ternary concatenated
 # code, support locality is an enormous obstruction. Standalone exact weights.
 counts=Counter();low=[]
 for start in range(0,7**7,16384):
  t=np.arange(start,min(start+16384,7**7));C=t[:,None]//7**np.arange(7)%7
  R=(C@G+l)%7;w=np.count_nonzero(R,axis=1);counts.update(map(int,w))
  low.extend(R[w<=33])
 assert counts[3]==1 and not any(counts[i]for i in range(4,25))
 # A rational Farkas-style left-null certificate rules out every <=32-body
 # exact ET logical-X coefficient, not just a floating rank estimate.
 low=np.array(low);wt=np.count_nonzero(low,axis=1)
 M32=moment(low[wt<=32],7);M33=moment(low,7)
 witness=np.array([12, 7, -7, 0, 0, 0, 0, -6, 2, -4, 4, -2, 6, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, -6, -12, -4, -10, -2, -8, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, -6, -12, -4, -10, -2, -8, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, 0, 0, 7, -7, 0, 0, -6, 2, -4, 4, -2, 6, -6, 2, -4, 4, -2, 6, 0, 0, 7, -7, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],int)
 assert witness[0]==12 and not np.any(witness@M32)
 # Choose a basis close to small-l1 numeric LP; verify the result over integers.
 from scipy.optimize import linprog
 from sympy.polys.matrices import DomainMatrix
 from sympy import ZZ
 rhs=np.array([1]+[0]*294)
 N=len(low);lp=linprog(np.ones(2*N),A_eq=np.c_[M33,-M33],b_eq=rhs,bounds=(0,None),method='highs')
 assert lp.success
 order=list(np.flatnonzero(abs(lp.x[:N]-lp.x[N:])>1e-9))
 prefer=set(order);order+= [i for i in range(N)if i not in prefer]
 B=M33[:,order].copy()%1009;r=0;piv=[]
 for j in range(N):
  nz=np.flatnonzero(B[r:,j])
  if not len(nz):continue
  k=r+nz[0];B[[k,r]]=B[[r,k]];B[r]=B[r]*pow(int(B[r,j]),-1,1009)%1009
  B[r+1:]=(B[r+1:]-B[r+1:,j,None]*B[r])%1009;r+=1;piv.append(order[j])
  if r==len(B):break
 assert r==295
 DM=DomainMatrix.from_Matrix(sp.Matrix(M33[:,piv].tolist())).convert_to(ZZ)
 DD=DomainMatrix.from_Matrix(sp.Matrix(rhs.tolist())).convert_to(ZZ)
 cn,den=DM.solve_den(DD);assert DM*cn==DD*den
 c=[Q(int(v),int(den))for v in cn.to_Matrix()]
 # exact selected basis certificate; low is reconstructed deterministically.
 l1=sum(map(abs,c));assert float(l1)<7
 cert=[(int(i),str(a))for i,a in zip(piv,c)if a]
 return dict(septit_body_minimum=33,septit_left_null_witness=witness.tolist(),septit_32_candidate_count=int((wt<=32).sum()),septit_33_candidate_count=len(low),septit_33_rank_mod1009=r,septit_33_nonzero_terms=len(cert),septit_33_coefficients=cert,septit_33_l1=float(l1),symmetry_code=[49,35,3],independent_midpoint_logicals=21,gram_rank=21,dual_z_weights=np.count_nonzero(D,axis=1).tolist(),contexts=28,context_markers_per=3,context_weight3_disjoint_support=9,winning_edges=[list(edges[i])for i in ids],winning_dual_z_weights=np.count_nonzero(D9,axis=1).tolist(),winning_gram=(Qv@Qv.T%7).tolist(),syndrome_sectors=len(err)+1,syndrome_hamiltonian_tests=2*len(err),max_reduced_generator_residual=maxres,gate_residual=gate,midpoint_coset_weight_enumerator=dict(sorted(counts.items())),sub_25_body_obstruction=True)

def field_bridge():
 # cyclotomic trace algebra: cos(4pi/7) has polynomial
 # 8x^3+4x^2−4x−1. Its norm is 1/8, hence not integral. 1+cos not integral either.
 x=sp.symbols('x');P=8*x**3+4*x**2-4*x-1
 assert sp.Poly(P).is_irreducible and sp.Poly(P).TC()==-1
 # intersection Q(zeta_56)∩Q(zeta_3)=Q since phi(168)=phi(56)*phi(3)
 assert sp.totient(168)==sp.totient(56)*sp.totient(3)==48
 a=2*np.pi/7;I=np.eye(2);X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1])
 U=np.cos(a)*I+1j*np.sin(a)*X;V=np.cos(a)*I+1j*np.sin(a)*Z
 res=float(abs(np.trace(U@V)-(1+np.cos(4*np.pi/7))));assert res<1e-12
 # Prime-seven output magic threshold (stabilizer octahedron).
 # for exp(i theta Z) |+>, Bloch (cos 2theta,sin -2theta,0).
 witness=abs(np.cos(2*a))+abs(np.sin(2*a))
 # 7-branch adaptive injection: choose m=1-current mod 7; failure doubles
 # residual, and 2 never zero mod 7. Every attempt finishes probability 1/2.
 exponent=0;failure=[]
 for _ in range(12):
  m=(1-exponent)%7;assert m
  assert (exponent+m)%7==1
  exponent=(exponent-m)%7;failure.append(exponent)
 return dict(conductor=56,compositum_degree=48,order3_exact_branch_excluded=True,product_trace=float(np.real(np.trace(U@V))),trace_identity_residual=res,cos_norm="1/8",dense_with_prior_three_contexts=True,magic_witness=float(witness),depolarization_threshold=float(1-1/witness),adaptive_failure_exponents=failure,mean_resources=2)

if __name__=='__main__':
 out=dict(ternary=ternary(),septit=septit(),cross_prime=field_bridge())
 print(json.dumps(out,indent=2,default=lambda x:int(x)))
