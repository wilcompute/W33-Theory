"""Gauge-dressed moving affine loss-code: continued error transparency.
Standalone; run with OPENBLAS_NUM_THREADS=1.
"""
import itertools as it, math,json
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import svd
pi=math.pi
def affine():
 p=list(it.product(range(3),repeat=2)); ix={x:i for i,x in enumerate(p)}
 ds=[x for x in p if any(x) and next(z for z in x if z)!=2]
 C={}
 for j,d in enumerate(ds):
  unused=set(p)
  while unused:
   x=min(unused);line=[tuple((x[k]+r*d[k])%3 for k in range(2)) for r in range(3)]
   ls=[ix[x] for x in line];sg=(-1)**sum(a>b for a,b in it.combinations(ls,2))
   C.setdefault(tuple(sorted(ls)),np.zeros(4,dtype=np.int64))[j]=sg
   unused.difference_update(line)
 return C
def basis(N):
 s=list(it.combinations(range(18),N)); loc={x:i for i,x in enumerate(s)}; nB=np.array([sum(i>=9 for i in x) for x in s]);r=[];c=[];z=[]
 for j,x in enumerate(s):
  for u in x:
   if u>=9 or u+9 in x:continue
   i=loc[tuple(sorted((set(x)-{u})|{u+9}))]
   assert nB[i]==nB[j]+1
   r.append(i);c.append(j);z.append((-1)**sum(u<k<u+9 for k in x))
 T=sp.csr_matrix((z,(r,c)),shape=(len(s),len(s)),dtype=np.float64)
 return s,loc,nB,T+T.T,len(z)
def lossops(s6,loc5):
 L=[]
 for u in range(18):
  a=[];b=[];v=[]
  for j,s in enumerate(s6):
   if u in s:
    k=s.index(u);a.append(loc5[s[:k]+s[k+1:]]);b.append(j);v.append((-1)**k)
  L.append(sp.csr_matrix((v,(a,b)),shape=(len(loc5),len(s6)),dtype=np.int64))
 return L
def mx(x):
 return float(np.max(np.abs(x)))
def main():
 s6,i6,b6,K6,edges6=basis(6);s5,i5,b5,K5,edges5=basis(5)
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
 L=lossops(s6,i5); P=P/3; R=(Rr+1j*Ri)/24
 assert mx(R.conj().T@R-np.eye(16))<1e-13
 def ll(X):return np.hstack([l@X for l in L])
 def es(A,B):return A[0].T@B[0]+A[1].T@B[1],A[0].T@B[1]-A[1].T@B[0]
 Y=(sp.hstack([l@sp.csr_matrix(Rr) for l in L],format='csr'),sp.hstack([l@sp.csr_matrix(Ri) for l in L],format='csr'))
 ee=es(Y,Y);assert (ee[0]-192*sp.eye(288,dtype=np.int64)).nnz==0 and ee[1].nnz==0
 # At fixed daughter occupancy n_B, loss A and B components arise from parent
 # n_B and n_B+1. Each is mutually orthogonal by the integer cross certificate.
 # Define projector onto each entire syndrome/logical subspace (not an input-dependent projector).
 qs={}; ranks=[]; conflicts={}
 phase=lambda m: (0,1,6,25.5)[abs(int(m))]
 for b in range(6):
  rows=np.where(b5==b)[0]
  A=tuple(x[rows,:144] for x in Y);B=tuple(x[rows,144:] for x in Y)
  x=es(A,B);assert x[0].nnz==0 and x[1].nnz==0
  out=[]
  for label,mat in [('A',A),('B',B)]:
   z=mat[0].toarray()+1j*mat[1].toarray()
   if np.count_nonzero(z)==0:q=np.zeros((len(rows),0),complex)
   else:
    u,s,v=svd(z,full_matrices=False)
    q=u[:,s>1e-8]
   qs[b,label]=q
   out.append((q.shape[1],int(np.count_nonzero(np.any(z,axis=1)))))
  qa,qb=qs[b,'A'],qs[b,'B']
  assert qa.shape[1]==0 or qb.shape[1]==0 or mx(qa.conj().T@qb)<1e-13
  overlap=int(np.count_nonzero(np.any(A[0].toarray()!=0,axis=1)|np.any(A[1].toarray()!=0,axis=1))) # report actual row overlap
  ra=np.any(A[0].toarray()!=0,axis=1)|np.any(A[1].toarray()!=0,axis=1)
  rb=np.any(B[0].toarray()!=0,axis=1)|np.any(B[1].toarray()!=0,axis=1)
  A_support=(A[0].toarray()!=0)|(A[1].toarray()!=0)
  B_support=(B[0].toarray()!=0)|(B[1].toarray()!=0)
  A_sites=np.any(A_support.reshape(len(rows),9,16),axis=2)
  B_sites=np.any(B_support.reshape(len(rows),9,16),axis=2)
  for i,j in it.product(range(9),repeat=2):
   if np.any(A_sites[:,i]&B_sites[:,j]):
    conflicts.setdefault((i,j),[]).append((b,phase(b-2)-phase(b-3)))
  ranks.append(dict(N_B=b,A_rank=out[0][0],B_rank=out[1][0],A_rows=out[0][1],B_rows=out[1][1],common_rows=int(np.sum(ra&rb)),A_energy=phase(b-3),B_energy=phase(b-2)))
 e6=np.array([phase(m-3) for m in b6])
 # H5=sum E_A P_A+E_B P_B in each charge sector; arbitrary zero complement.
 def hold5(X,t,repair=True):
  Z=np.empty_like(X)
  for b in range(6):
   rows=np.where(b5==b)[0];x=X[rows]
   if not repair:Z[rows]=np.exp(-1j*t*phase(b-3))*x;continue
   z=x.copy()
   for q,e in [(qs[b,'A'],phase(b-3)),(qs[b,'B'],phase(b-2))]:
    if q.shape[1]:z+=(np.exp(-1j*t*e)-1)*(q@(q.conj().T@x))
   Z[rows]=z
  return Z
 tau=pi/3;g=pi/4
 def rot(K,t,X):return expm_multiply(1j*t*K,X,traceA=0.) if t else X.copy()
 U6=rot(K6,g,np.exp(-1j*tau*e6)[:,None]*R)
 G=P.conj().T@U6
 sw=np.eye(16).reshape(4,4,4,4).transpose(0,1,3,2).reshape(16,16)
 target=(np.eye(16)+sw)/2+np.exp(2j*pi/3)*(np.eye(16)-sw)/2
 assert mx(G-target)<1e-13
 # Final decoder: canonical static syndrome isometry; remove intended gate on logical output.
 Efin=np.sqrt(3)*ll(U6)
 assert mx(Efin.conj().T@Efin-np.eye(288))<1e-13
 # Event at any time: calculate chosen output mode loss, continue data-sector dynamics then decode
 rows=[]
 for stage,ts in [('first',[0,g/3,2*g/3,g]),('hold',[0,tau/3,2*tau/3,tau]),('last',[0,g/3,2*g/3,g])]:
  for t in ts:
   if stage=='first':W=rot(K6,t,P)
   elif stage=='hold':W=np.exp(-1j*t*e6)[:,None]*R
   else:W=rot(K6,t,np.exp(-1j*tau*e6)[:,None]*R)
   X=np.sqrt(3)*ll(W)
   if stage=='first':X=rot(K5,g-t,X)
   if stage in ('first','hold'):
    dt=tau if stage=='first' else tau-t
    Z=rot(K5,g,hold5(X,dt))
    B=rot(K5,g,hold5(X,dt,False))
   else:Z=rot(K5,g-t,X);B=Z
   def diag(U):
    M=Efin.conj().T@U
    # syndrome-only matrix; desired logical acts identically in each block
    blocks=M.reshape(18,16,18,16)
    Q=np.einsum('aibi->ab',blocks)/16
    res=mx(blocks-Q[:,None,:,None]*np.eye(16)[None,:,None,:])
    projected=np.sum(abs(M)**2,axis=0)
    return res,float(np.min(projected)),float(np.sum(abs(Q)**2)/18)
   q=diag(Z);bad=diag(B)
   assert q[0]<1e-12 and abs(q[2]-1)<1e-12
   rows.append(dict(stage=stage,t=round(t,8),repaired_error= q[0],repaired_min_projected=q[1],repaired_entanglement_fidelity=q[2],bare_entanglement_fidelity=bad[2],bare_min_projected=bad[1]))
 incompatible=[(i,j,k) for (i,j),k in conflicts.items() if len(set(x[1] for x in k))>1]
 assert incompatible
 output=dict(diagonal_no_go_pairs=len(incompatible),diagonal_no_go_example=incompatible[0],basis6=len(s6),basis5=len(s5),hops6=edges6,hops5=edges5,exact_cross_entries=6*144*144,per_occupancy=ranks,
   tested_unknown_time_events=len(rows)*18,tests=rows,worst_repaired_residual=max(x['repaired_error'] for x in rows),worst_bare_fidelity=min(x['bare_entanglement_fidelity']for x in rows))
 print(json.dumps(output,indent=2))
if __name__=='__main__':main()
