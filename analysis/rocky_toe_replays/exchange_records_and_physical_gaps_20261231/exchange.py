"""Exact two-body locality obstruction and charge-retaining scalar leakage comparator."""
import numpy as np, scipy.sparse as sp,itertools as it,json,math
from fractions import Fraction
from scipy.sparse.linalg import expm_multiply
pi=math.pi
def affine():
 p=list(it.product(range(3),repeat=2));ix={x:i for i,x in enumerate(p)}
 C={}
 for j,d in enumerate(x for x in p if any(x) and next(z for z in x if z)!=2):
  unused=set(p)
  while unused:
   x=min(unused);line=[tuple((x[k]+r*d[k])%3 for k in range(2)) for r in range(3)]
   ls=[ix[x] for x in line];sg=(-1)**sum(a>b for a,b in it.combinations(ls,2))
   C.setdefault(tuple(sorted(ls)),np.zeros(4,dtype=np.int64))[j]=sg
   unused.difference_update(line)
 return C
def basis(N):
 s=list(it.combinations(range(18),N));loc={x:i for i,x in enumerate(s)}
 nB=np.array([sum(i>=9 for i in x) for x in s]);r=[];c=[];v=[]
 for j,x in enumerate(s):
  for u in x:
   if u>=9 or u+9 in x:continue
   i=loc[tuple(sorted((set(x)-{u})|{u+9}))]
   assert nB[i]==nB[j]+1
   r.append(i);c.append(j);v.append((-1)**sum(u<k<u+9 for k in x))
 T=sp.csr_matrix((v,(r,c)),shape=(len(s),len(s)),dtype=float)
 return s,loc,nB,T+T.T
def lossops(s6,loc5):
 L=[]
 for u in range(18):
  a=[];b=[];v=[]
  for j,s in enumerate(s6):
   if u in s:
    k=s.index(u);a.append(loc5[s[:k]+s[k+1:]]);b.append(j);v.append((-1)**k)
  L.append(sp.csr_matrix((v,(a,b)),shape=(len(loc5),len(s6)),dtype=np.int64))
 return L
def mx(x):return float(np.max(np.abs(x)))
def main():
 s6,i6,b6,K6=basis(6);s5,i5,b5,K5=basis(5)
 C=affine();P=np.zeros((len(s6),16),dtype=np.int64)
 for a,b in it.product(C,C):P[i6[a+tuple(i+9 for i in b)]]=np.kron(C[a],C[b])
 Rr=np.zeros_like(P);Ri=np.zeros_like(P)
 for j in np.where(np.any(P,axis=1))[0]:
  s=s6[j]
  for mask in range(64):
   vs=[(i+9)%18 if (mask>>k)&1 else i for k,i in enumerate(s)]
   if len(set(vs))!=6:continue
   sg=(-1)**sum(a>b for a,b in it.combinations(vs,2));i=i6[tuple(sorted(vs))]
   k=mask.bit_count()%4
   (Rr if k%2==0 else Ri)[i]+=sg*(1 if k<2 else -1)*P[j]
 L=lossops(s6,i5)
 # Use Gaussian integers exactly (complex128 represents all bounded integer products here exactly).
 Y=np.hstack([l@(Rr+1j*Ri) for l in L])
 assert np.all(Y.real==Y.real.astype(np.int64)) and np.all(Y.imag==Y.imag.astype(np.int64))
 assert mx(Y.conj().T@Y-192*np.eye(288))==0
 A=Y[:,:144];B=Y[:,144:];common=np.where(np.any(A,axis=1)&np.any(B,axis=1))[0]
 masks=np.array([sum(1<<k for k in s) for s in s5]);active=np.where(np.any(Y,axis=1))[0]
 w={};examples={}
 for r in common:
  neigh=[j for j in active if int(masks[j]^masks[r]).bit_count()<=4]
  z=Y[neigh,:]
  for c in np.where((A[r]!=0)&(B[r]!=0))[0]:
   if np.all(z[:,c]*Y[r,c+144]==z[:,c+144]*Y[r,c]):
    a=int(abs(Y[r,c])**2);b=int(abs(Y[r,c+144])**2);key=(int(c//16),int(b5[r]))
    w.setdefault(key,[0,Fraction(0)]);w[key][0]+=1;w[key][1]+=Fraction(a*b,a+b)
    if c==97 and b5[r] not in examples:
     ai=Y[r,c];bi=Y[r,c+144]
     examples[int(b5[r])]=dict(row=int(r),determinant=list(s5[r]),active_neighbors=len(neigh),column_A=97,column_B=241,A=[int(ai.real),int(ai.imag)],B=[int(bi.real),int(bi.imag)])
 assert len(w)==36
 sq=Fraction(0);count=0;per=[]
 for i in range(9):
  weights=[w[i,b][1] for b in (1,2,3,4)];counts=[w[i,b][0] for b in (1,2,3,4)]
  assert weights==[96,288,288,96] and counts==[48,144,144,48]
  ds=[-5,-1,1,5];mean=sum(a*b for a,b in zip(weights,ds))/sum(weights)
  sq+=sum(a*(b-mean)**2 for a,b in zip(weights,ds));count+=sum(counts)
  per.append(dict(flavor=i,counts=counts,weights=[int(a) for a in weights],optimal_shift_difference=int(mean)))
 lower=sq*3/(24**2*288)
 assert count==3456 and lower==Fraction(7,8)
 # New reservoir-extended collision: data and reservoir have same charge and
 # spatial orbital evolution. Transfer with which-site coherence commutes with
 # BOTH total site counts and collective orbital hopping, exactly.
 g=pi/4;tau=pi/3
 f=lambda m: (5*m*m+16*((m+1)%3-1)**2)/3
 e6=np.array([f(int(k)-3) for k in b6])
 e5=np.concatenate([np.array([f(int(k)+site-3) for k in b5]) for site in (0,1)])
 assert [f(k) for k in range(4)]==[0,7,12,15]
 K5r=sp.kron(sp.eye(2),K5,format='csr')+sp.kron(sp.csr_matrix([[0,1],[1,0]]),sp.eye(len(s5)),format='csr')
 def rot(K,t,X):return expm_multiply(1j*t*K,X,traceA=0.) if t else X.copy()
 def F(i,X,site=None):
  a=L[i]@X;b=L[i+9]@X
  # common fermion ordering sign from reservoir creation is global
  if site==0:b*=0
  if site==1:a*=0
  return np.vstack([a,b])
 # Check exact commutators as sparse operator identities for all flavors.
 commchecks=[]
 for i in range(9):
  W=sp.vstack([L[i],L[i+9]],format='csr')
  T=K5r@W-W@K6
  D=sp.diags(e5)@W-W@sp.diags(e6)
  assert T.nnz==0 and (D.nnz==0 or np.max(np.abs(D.data))==0)
  commchecks.append(dict(flavor=i,hopping_residual=0,hold_residual=0,transfer_entries=W.nnz))
 P=P/3;R=(Rr+1j*Ri)/24
 mid=np.exp(-1j*tau*e6)[:,None]*R;U=rot(K6,g,mid)
 sw=np.eye(16).reshape(4,4,4,4).transpose(0,1,3,2).reshape(16,16)
 target=(np.eye(16)+sw)/2+np.exp(2j*pi/3)*(np.eye(16)-sw)/2
 assert mx(U-P@target)<1e-13
 Efin=np.sqrt(3)*np.hstack([l@U for l in L]);assert mx(Efin.conj().T@Efin-np.eye(288))<1e-13
 def after(stage,t,X):
  if stage=='first':X=rot(K5r,g-t,X)
  if stage in ('first','hold'):
   X=np.exp(-1j*(tau if stage=='first' else tau-t)*e5)[:,None]*X
   return rot(K5r,g,X)
  return rot(K5r,g-t,X)
 def decode(X):
  out=0.;proj=0.
  for k in (0,1):
   M=Efin.conj().T@X[k*len(s5):(k+1)*len(s5)]
   Q=np.einsum('aii->a',M.reshape(18,16,16))/16
   out+=float(np.sum(abs(Q)**2));proj+=float(np.sum(abs(M)**2))/16
  return out,proj
 tests=[]
 for stage,t in [('first',0),('first',g/2),('hold',tau/2),('last',g/2),('last',g)]:
  if stage=='first':W=rot(K6,t,P)
  elif stage=='hold':W=np.exp(-1j*t*e6)[:,None]*R
  else:W=rot(K6,t,mid)
  i=6
  Z=after(stage,t,F(i,W));ref=F(i,U)
  err=mx(Z-ref);assert err<1e-13
  fs,ps=decode(np.sqrt(3/2)*Z)
  B=after(stage,t,F(i,W,0));fb,pb=decode(np.sqrt(3)*B)
  tests.append(dict(stage=stage,time=t,scalar_transfer_residual=err,scalar_decoded_entanglement_fidelity=fs,scalar_projection=ps,site_resolved_A_fidelity=fb,site_resolved_A_projection=pb))
 # Exact probability witness for two flavor-scalar transfers with separate reservoir
 # flavor records: four possible site assignments. Fock occupations of data code.
 # Initial pair-code integer P numerator /3; norm numerator /9.
 intP=np.rint(P*3).astype(np.int64)
 multi=[]
 for i,j in it.combinations(range(9),2):
  # sum over reservoir site records; after trace contributions orthogonal
  n=np.zeros(16,dtype=np.int64)
  for k,s in enumerate(s6):
   if not np.any(intP[k]):continue
   for a,b in it.product((0,1),repeat=2):
    if i+9*a in s and j+9*b in s:n+=intP[k]**2
  assert sorted(set(n))==[2,5,8]
  multi.append(dict(flavors=[i,j],norm_numerators=n.tolist()))
 print(json.dumps(dict(locality=dict(detectors=len(common),witness_count=count,examples=examples,species=per,unnormalized_weighted_square=int(sq),normalized_mean_squared_derivative_lower=str(lower),rms_lower=math.sqrt(float(lower)),max_body_excluded=2),reservoir=dict(parent_basis=len(s6),daughter_plus_reservoir_basis=2*len(s5),hold_energies=[f(k) for k in range(4)],gate_residual=mx(U-P@target),exact_commutators=commchecks,tests=tests),two_transfer=dict(pairs=len(multi),norm_denominator=9,allowed_values=[2,5,8],details=multi)),indent=2))
if __name__=='__main__':main()
