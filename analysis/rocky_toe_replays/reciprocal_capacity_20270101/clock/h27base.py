"""Exact modular certificate of intrinsic ternary clock and Fourier exchange on S11 invariant four-replica memory.
Represent amplitudes in unnormalized orbit sums; all matrix entries integral.
A full traceless rank mod a prime is a rational and real/complex Lie-rank lower bound.
"""
import numpy as np
from itertools import product,combinations
from collections import Counter
import math,json
from fractions import Fraction
from scipy.sparse import coo_matrix
B=list(product(range(2),repeat=4));ixB={b:i for i,b in enumerate(B)}
def gen(n,ws,i=0):
 if i==15:
  if all(w==n*b for w,b in zip(ws,B[i])):yield (n,)
  return
 b=B[i];hi=min([n]+[w if v else n-w for w,v in zip(ws,b)])
 for r in range(hi+1):
  nw=tuple(w-r*v for w,v in zip(ws,b))
  if any(w<0 or w>n-r for w in nw):continue
  if any(w and not any(x[j] for x in B[i+1:]) for j,w in enumerate(nw)):continue
  if any(w!=n-r and all(x[j] for x in B[i+1:]) for j,w in enumerate(nw)):continue
  for tail in gen(n-r,nw,i+1):yield (r,)+tail
def partitions(n,lo=1):
 if n==0:yield ()
 for i in range(lo,n+1):
  for r in partitions(n-i,i):yield (i,)+r
def char(cyc):
 a=[1]+[0]*5
 for j in cyc:
  for k in range(5,j-1,-1):a[k]+=a[k-j]
 return a[5]-a[4]
def z(cyc):
 return math.prod(k**m*math.factorial(m) for k,m in Counter(cyc).items())
assert math.comb(11,5)-math.comb(11,4)==132
dim_exact=sum(Fraction(char(cyc)**4,z(cyc)) for cyc in partitions(11))
assert dim_exact==27
assert sum(Fraction(char(cyc)**2,z(cyc)) for cyc in partitions(11))==1
A=list(gen(11,(5,)*4));ind={a:i for i,a in enumerate(A)}
def sz(a):return math.factorial(11)//math.prod(math.factorial(x) for x in a)
N=[sz(a) for a in A];DQs=[]
for k in range(4):
 ws=[5]*4;ws[k]=4
 E=list(gen(11,tuple(ws)));J={e:j for j,e in enumerate(E)};EN=[sz(e) for e in E]
 rows=[];cols=[];d=[];dt=[]
 for i,a in enumerate(A):
  for l,b in enumerate(B):
   if not b[k] or not a[l]:continue
   c=list(b);c[k]=0;m=ixB[tuple(c)];e=list(a);e[l]-=1;e[m]+=1;j=J[tuple(e)]
   q=a[l]*N[i];assert q%EN[j]==0
   rows.append(j);cols.append(i);d.append(q//EN[j]);dt.append(a[l])
 D=coo_matrix((d,(rows,cols)),shape=(len(E),len(A)),dtype=np.int64).tocsr()
 Dt=coo_matrix((dt,(cols,rows)),shape=(len(A),len(E)),dtype=np.int64).tocsr()
 DQs.append((D,Dt@D))
 print('D',k,len(E),D.nnz,flush=True)
def pair_matrix(ab):
 rows=[];cols=[];data=[]
 for i,a in enumerate(A):
  accum=Counter();non=[l for l,m in enumerate(a) if m]
  accum[i]=sum(math.comb(a[l],2) for l in non)
  for l,m in combinations(non,2):
   b=list(B[l]);c=list(B[m])
   for k in ab:b[k],c[k]=c[k],b[k]
   g,h=ixB[tuple(b)],ixB[tuple(c)];e=list(a)
   e[l]-=1;e[m]-=1;e[g]+=1;e[h]+=1;j=ind[tuple(e)]
   accum[j]+=a[l]*a[m]
  assert sum(accum.values())==55
  for j,v in accum.items():
   if v:
    q=v*N[i];assert q%N[j]==0
    rows.append(j);cols.append(i);data.append(q//N[j])
 return coo_matrix((data,(rows,cols)),shape=(len(A),len(A)),dtype=np.int64).tocsr()
pairs=[(0,1),(0,2),(0,3)]
Ms=[pair_matrix(ab) for ab in pairs]
for ab,M in zip(pairs,Ms):
 complement=tuple(k for k in range(4) if k not in ab)
 assert (M-pair_matrix(complement)).nnz==0
# Hermiticity in the unnormalized orbit basis, where Gram metric is diag(N).
for M in Ms:
 co=M.tocoo()
 # Every entry exactly satisfies Gram symmetry.
 R=M.T.tocsr()
 assert np.array_equal(co.data*np.asarray(N,dtype=np.int64)[co.row],
                        np.asarray(R[co.row,co.col]).ravel()*np.asarray(N,dtype=np.int64)[co.col])
def swap(ab):
 l,m=ab;ids=[]
 for a in A:
  c=[0]*16
  for b,x in zip(B,a):
   b=list(b);b[l],b[m]=b[m],b[l];c[ixB[tuple(b)]]=x
  ids.append(ind[tuple(c)])
 return np.array(ids)
Ss=[swap(ab) for ab in [(0,1),(1,2),(2,3)]]
# basis matrix over F_p: deterministic modular pivot; select independent rows
def pivotrows(X,p):
 V=X.copy();m,n=V.shape;idx=list(range(m));r=0
 for j in range(n):
  a=np.flatnonzero(V[r:,j]%p)
  if not len(a):continue
  k=r+int(a[0]);V[[k,r]]=V[[r,k]];idx[k],idx[r]=idx[r],idx[k]
  V[r]=V[r]*pow(int(V[r,j]),-1,p)%p
  V[r+1:]=(V[r+1:]-V[r+1:,j,None]*V[r])%p
  r+=1
  if r==m:break
 return idx[:r]
def inv(X,p):
 d=len(X);V=np.concatenate((X,np.eye(d,dtype=np.int64)),axis=1)
 for i in range(d):
  k=i+int(np.flatnonzero(V[i:,i])[0]);V[[k,i]]=V[[i,k]]
  V[i]=V[i]*pow(int(V[i,i]),-1,p)%p
  cs=V[:,i].copy();cs[i]=0;V=(V-cs[:,None]*V[i])%p
 assert np.array_equal(V[:,:d],np.eye(d,dtype=np.int64))
 return V[:,d:]
def logical(p):
 rng=np.random.default_rng(2527)
 Y=rng.integers(0,p,(len(A),32),dtype=np.int64)
 for D,Q in DQs:
  for k in range(5,0,-1):Y=(Y-pow(k*(k+2),-1,p)*(Q@Y%p))%p
 c=pivotrows(Y.T,p);assert len(c)==27
 Y=Y[:,c];r=pivotrows(Y,p);assert len(r)==27
 Y=Y@inv(Y[r],p)%p
 assert all(not np.any(D@Y%p) for D,Q in DQs)
 G=[];T=[]
 for M in Ms:
  W=M@Y%p;X=W[r];assert not np.any((Y@X-W)%p);G.append(X)
 for ids in Ss:
  W=Y[ids];X=W[r];assert not np.any((Y@X-W)%p);T.append(X)
 return G,T
def matpow(A,d,p):
 B=np.eye(len(A),dtype=np.int64)
 for _ in range(d): B=B@A%p
 return B
def modular(p):
 C,S=logical(p);R=S[1]@S[2]%p
 I=np.eye(27,dtype=np.int64)
 assert np.array_equal(matpow(R,3,p),I)
 assert np.array_equal(S[0]@S[2]%p,I) # kernel double transposition (01)(23)
 Ri=R@R%p
 cycle=[next(j for j in range(3) if np.array_equal(R@C[i]@Ri%p,C[j])) for i in range(3)]
 print("cycle",p,cycle,flush=True)
 if cycle==[2,0,1]:
  R,Ri=Ri,R;cycle=[1,2,0]
 assert cycle==[1,2,0]
 w=next(pow(x,(p-1)//3,p) for x in range(2,p) if pow(x,(p-1)//3,p)!=1)
 assert (w*w+w+1)%p==0
 P=[(I+pow(w,-j,p)*R+pow(w,-2*j,p)*(R@R%p))*pow(3,-1,p)%p for j in range(3)]
 assert all(len(pivotrows(Q,p))==9 for Q in P)
 assert all(np.array_equal(Q@Q%p,Q) for Q in P)
 out=[]
 Fs=[]
 for d in range(1,9):
  F=sum(pow(w,-j,p)*matpow(C[j],d,p) for j in range(3))%p
  assert np.array_equal(R@F@Ri%p,w*F%p)
  rank=len(pivotrows(F,p))
  ranks=[len(pivotrows(P[(j+1)%3]@F@P[j]%p,p)) for j in range(3)]
  print("rank",p,d,rank,ranks,flush=True)
  out.append([d,rank,ranks])
  Fs.append(F)
 best=None
 for coeff in product(range(3),repeat=3):
  if not any(coeff):continue
  F=sum(a*B for a,B in zip(coeff,Fs))%p
  if len(pivotrows(F,p))==27:
   best=list(coeff);break
 return dict(prime=p,klein_four_kernel_verified=True,copy_clock_ranks=[len(pivotrows(Q,p)) for Q in P],omega=w,cycle=cycle,Fourier_channel_ranks=out,first_invertible_combination=best)
def numeric():
 import scipy.linalg as la
 from scipy.sparse import diags
 sqrtN=np.sqrt(np.array(N,dtype=float));M1=diags(sqrtN);M2=diags(1/sqrtN)
 rng=np.random.default_rng(2527)
 Y=rng.normal(size=(len(A),35))
 for D,Q in DQs:
  H=M1@Q@M2
  for k in range(5,0,-1):Y-=H@Y/(k*(k+2))
 V,s,_=la.svd(Y,full_matrices=False);assert s[26]>1e-3 and s[27]<1e-7
 V=V[:,:27];Cs=[V.T@(M1@M@M2@V) for M in Ms];Sw=[V.T@V[ids] for ids in Ss]
 R=Sw[1]@Sw[2];Ri=R.T;I=np.eye(27)
 if np.linalg.norm(R@Cs[0]@Ri-Cs[1])>1e-8:R,Ri=Ri,R
 assert all(np.linalg.norm(R@Cs[j]@Ri-Cs[(j+1)%3])<1e-8 for j in range(3))
 w=np.exp(2j*np.pi/3);P=[(I+w**(-j)*R+w**(-2*j)*(R@R))/3 for j in range(3)]
 T=sum(w**(-j)*Cs[j] for j in range(3))
 a,sv,b=la.svd(T);U=a@b
 assert np.linalg.norm(R@U-w*U@R)<1e-9
 X=U@(I-P[1])+(U.conj().T@U.conj().T)@P[1]
 # reflection interchanges the two nontrivial clock sectors: fixes C0.
 S=Sw[0]
 assert np.linalg.norm(S@Cs[0]@S-Cs[0])<1e-8
 assert np.linalg.norm(S@Cs[1]@S-Cs[2])<1e-8
 assert np.linalg.norm(S@R@S-R.conj().T)<1e-8
 assert np.linalg.norm(S@X@S-X.conj().T)<1e-8
 assert np.linalg.norm(X.conj()-X.conj().T)<1e-8
 pow3=U@U@U
 eps=dict(polar_unitarity=float(np.linalg.norm(U@U.conj().T-I)),covariance=float(np.linalg.norm(R@U-w*U@R)),order_three=float(np.linalg.norm(X@X@X-I)),weyl=float(np.linalg.norm(R@X-w*X@R)),X_unitarity=float(np.linalg.norm(X@X.conj().T-I)),R_order_three=float(np.linalg.norm(R@R@R-I)),reflection_R=float(np.linalg.norm(S@R@S-R.conj().T)),reflection_X=float(np.linalg.norm(S@X@S-X.conj().T)),complex_conjugation_X=float(np.linalg.norm(X.conj()-X.conj().T)))
 assert max(eps.values())<1e-8
 # The clock and shift identify tensor factors without choosing a logical basis:
 # choose any orthonormal frame in P0, and X^j transports it to sectors j.
 ev,Q=la.eigh((P[0]+P[0].conj().T)/2);Q=Q[:,-9:]
 B=np.concatenate([Q,X@Q,X@X@Q],axis=1)
 xx=np.roll(np.eye(3),1,axis=0);zz=np.diag([1,w,w*w])
 eR=float(np.linalg.norm(B.conj().T@R@B-np.kron(zz,np.eye(9))))
 eX=float(np.linalg.norm(B.conj().T@X@B-np.kron(xx,np.eye(9))))
 assert max(eR,eX,np.linalg.norm(B.conj().T@B-I))<1e-8
 # Measure natural uncorrected central monodromy U^3, which is generally a
 # nontrivial fiber operator (not identity and not necessarily scalar).
 mon=Q.conj().T@pow3@Q
 phase=np.sort(np.angle(la.eigvals(mon)))
 # Exact group order numerically distinguish the 27 Weyl monomials.
 gs=[w**c*np.linalg.matrix_power(X,a)@np.linalg.matrix_power(R,b)
     for a,b,c in product(range(3),repeat=3)]
 sep=min(np.linalg.norm(a-b) for j,a in enumerate(gs) for b in gs[:j])
 # We also evaluate whether the apparent clock is a single dynamically closed
 # factor for the raw pair operators. In frame B the best local clock-only
 # approximation is partial trace over its 9D commutant factor.
 cb=[B.conj().T@C@B for C in Cs]
 # H27 twirling gives an exact conditional expectation onto the multiplicity
 # algebra. The twirls of C0,C1,C2 are identical, but powers can differ.
 def fiber(C):return np.einsum('arbs->rs',C.reshape(3,9,3,9)*np.eye(3)[:,None,:,None])/3
 Hf=[fiber(np.linalg.matrix_power(cb[0],k))/55**k for k in range(1,5)]
 assert all(np.linalg.norm(fiber(C)-fiber(cb[0]))<1e-8 for C in cb)
 def lrank(G):
  # Real Lie rank via skew-Hermitian matrices in complex Frobenius metric.
  d=G[0].shape[0];n=d*d
  V=[];Q=[]
  G=[1j*(C-np.trace(C)/d*np.eye(d)) for C in G]
  def add(C):
   v=C.reshape(-1).copy()
   for _ in range(2):
    if Q:
     q=np.array(Q);v-=q.T@(q.conj()@v)
   t=np.linalg.norm(v)
   if t>1e-9:
    q=v/t;Q.append(q);V.append(q.reshape(d,d))
  for C in G:add(C)
  i=0
  while i<len(V) and len(V)<n-1:
   A=V[i]
   for C in G:add(A@C-C@A)
   i+=1
  return len(V)
 franks=[lrank(Hf[:k]) for k in range(1,5)]
 Sf=fiber(np.kron(np.array([[1,0,0],[0,0,1],[0,1,0]]),np.eye(9))@(B.conj().T@S@B))
 J=np.array([[1,0,0],[0,0,1],[0,1,0]])
 assert np.linalg.norm(B.conj().T@S@B-np.kron(J,Sf))<1e-8
 se=np.linalg.eigvalsh((Sf+Sf.conj().T)/2)
 assert sum(se>0)==7 and sum(se<0)==2
 assert all(np.linalg.norm(Sf@C-C@Sf)<1e-8 for C in Hf)
 Ho=1j*fiber(cb[0]@cb[1]-cb[1]@cb[0])/55**2
 oddnorm=float(np.linalg.norm(Ho))
 assert np.linalg.norm(Sf@Ho@Sf+Ho)<1e-8
 oddrank=lrank(Hf[:2]+[Ho])
 print('fiber l-ranks',franks,'odd norm',oddnorm,'odd rank',oddrank,flush=True)
 leak=[]
 for C in cb:
  cc=C.reshape(3,9,3,9)
  small=np.einsum('arbr->ab',cc)/9
  leak.append(float(np.linalg.norm(C-np.kron(small,np.eye(9)))/np.linalg.norm(C)))
 # T clock transition block singular spectra
 blocks=[np.linalg.svd((B.conj().T@T@B)[9*((j+1)%3):9*((j+1)%3+1),9*j:9*(j+1)],compute_uv=False).tolist() for j in range(3)]
 return dict(Fourier_singular_values=sv.tolist(),Fourier_condition=float(sv[0]/sv[-1]),polar_cycle_residual=float(np.linalg.norm(pow3-I)),polar_nonscalar_monodromy_residual=float(np.linalg.norm(mon-np.trace(mon)/9*np.eye(9))),polar_monodromy_eigenphases=phase.tolist(),clock_shift_identity_residuals=eps,tensor_factor_residuals=[eR,eX],Weyl_group_min_pair_Frobenius_separation=float(sep),raw_class_sum_non_clock_fraction=leak,fiber_twirled_power_lie_ranks=franks,fiber_reflection_eigenvalue_multiplicities=[7,2],fiber_oriented_commutator_norm=oddnorm,fiber_Lie_rank_with_orientation=oddrank,fiber_twirled_power_commutator_norm=float(np.linalg.norm(Hf[0]@Hf[1]-Hf[1]@Hf[0])),Fourier_transition_block_singular_values=blocks)
if __name__=="__main__":
 out=dict(exact=[modular(p) for p in (271,277)],numeric=numeric())
 print(json.dumps(out,indent=2))
 open('h27.json','w').write(json.dumps(out,indent=2)+'\n')

