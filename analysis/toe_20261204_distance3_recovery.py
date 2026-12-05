"""Full [[7,1,3]] qutrit CSS recovery and second-order dressed-noise tests."""
import numpy as np,itertools as it,json
from pathlib import Path
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply
X=np.array([[1,0,0,1,0,1,1],[0,1,0,2,1,0,2],[0,0,1,1,2,2,0]])
Z=np.array([[2,0,0,1,0,1,2],[1,2,2,1,2,1,0],[2,2,0,2,1,1,1]])
assert not np.any(X@Z.T%3)
F=np.array(list(it.product(range(3),repeat=3)));states=np.array(list(it.product(range(3),repeat=7)));N=len(states);pw=3**np.arange(6,-1,-1);p3=3**np.arange(2,-1,-1);w=np.exp(2j*np.pi/3)
sh=F@X%3;oid=np.full(N,-1);offset=np.zeros((N,3),int);reps=[]
for x in states:
 k=x@pw
 if oid[k]>=0:continue
 j=len(reps);reps.append(x);ids=((x+sh)%3)@pw;oid[ids]=j;offset[ids]=F
reps=np.array(reps);assert len(reps)==81
zs=reps@Z.T%3;D=np.repeat(np.count_nonzero(zs,axis=1),27)+np.tile(np.count_nonzero(F,axis=1),81)
Pids=np.flatnonzero(D==0);P=np.eye(N,dtype=complex)[:,Pids]
assert len(Pids)==3
synd=np.column_stack([np.repeat(zs,27,axis=0),np.tile(F,(81,1))]);syndid=synd@3**np.arange(5,-1,-1)
bi=np.tile(F,(81,1));oi=np.repeat(np.arange(81),27);cols=np.arange(N)
def pauli(a,b):
 y=(reps+a)%3;ids=y@pw;new=oid[ids][oi]*27+((bi-X@b)%3)@p3
 ph=w**((np.repeat(reps@b,27)+np.sum(((bi-X@b)%3)*offset[ids][oi],axis=1))%3)
 return new,ph
def mat(a,b):
 dst,ph=pauli(a,b);return coo_matrix((ph,(dst,cols)),shape=(N,N)).tocsr()
zero=np.zeros(7,int);unit=np.eye(7,dtype=int);err=[];V=0
for j,e in enumerate(unit):
 V=V+mat(e,zero)+mat(2*e,zero)+mat(zero,e)+mat(zero,2*e)
 for a,b in it.product(range(3),repeat=2):
  if a or b:err.append((j,a,b,a*e,b*e))
assert np.max(abs((V-V.conj().T).data),initial=0)<1e-10
lookup={0:(Pids,np.ones(3))};single=[]
for j,a,b,x,z in err:
 dest,ph=pauli(x,z);s=int(syndid[dest[Pids[0]]]);assert s not in lookup
 lookup[s]=(dest[Pids],ph[Pids]);single.append(s)
assert len(lookup)==57
fails=0;total=0
for (j,a,b,x,z),(k,c,d,y,t) in it.combinations(err,2):
 if j==k:continue
 dest,ph=pauli((x+y)%3,(z+t)%3);s=int(syndid[dest[Pids[0]]]);total+=1
 if s not in lookup:lookup[s]=(dest[Pids],ph[Pids])
 dest0,p0=lookup[s];C=np.zeros((3,3),complex)
 for l,dst in enumerate(dest[Pids]):
  ii=np.flatnonzero(dest0==dst);assert len(ii)==1;C[ii[0],l]=ph[Pids[l]]*p0[ii[0]].conjugate()
 if abs(np.trace(C))<3-1e-8:fails+=1
for js in it.combinations(range(7),3):
 if len(lookup)==729:break
 for es in it.product(range(1,9),repeat=3):
  x=zero.copy();z=zero.copy()
  for j,e in zip(js,es):x[j],z[j]=divmod(e,3)
  dst,ph=pauli(x,z);s=int(syndid[dst[Pids[0]]]);lookup.setdefault(s,(dst[Pids],ph[Pids]))
assert len(lookup)==729
I=np.stack([lookup[s][0] for s in range(729)]);Ph=np.stack([lookup[s][1] for s in range(729)])
def recovered(T):
 C=Ph.conj()[:,:,None]*T[I,:];tr=np.trace(C,axis1=1,axis2=2)
 return float(np.sum(abs(tr)**2)/9),float(np.sum(abs(C)**2)/3)
for j,a,b,x,z in err:
 f,t=recovered(mat(x,z)@P);assert abs(f-1)<1e-10 and abs(t-1)<1e-10
witness=None
for js in it.combinations(range(7),3):
 for a in it.product((1,2),repeat=3):
  x=zero.copy();x[list(js)]=a
  if np.any(Z@x%3):continue
  d,p=pauli(x,zero)
  if not np.array_equal(d[Pids],Pids):witness=x.tolist();break
 if witness:break
assert witness
def invad(A):
 A=A.tocoo();gap=D[A.row]-D[A.col];ok=gap!=0
 return coo_matrix((A.data[ok]/gap[ok],(A.row[ok],A.col[ok])),shape=A.shape).tocsr()
H0=diags(D,dtype=float);K=invad(V);C=H0@K-K@H0;R=.5*(C@K-K@C)-(V@K-K@V);K2=-invad(R)
assert np.max(abs((K2+K2.conj().T).data),initial=0)<1e-9
results=[]
for h in (.005,.01,.02,.04):
 e,Q=eigsh(H0-h*V,k=4,which='SA',tol=1e-11,v0=np.cos(np.arange(N)*.271)+.1);o=np.argsort(e);Q=Q[:,o[:3]];u,s,v=np.linalg.svd(Q.conj().T@P);Q=Q@u@v
 A=h*K+h*h*K2;Q1=expm_multiply(-h*K,Q);Q2=expm_multiply(-A,Q)
 def residual(Q):return float(np.linalg.norm(Q-P@(P.conj().T@Q),2))
 tests=[]
 for j,a,b in [(0,1,0),(0,0,1),(0,1,1),(3,1,1)]:
  E=mat(a*unit[j],b*unit[j]);bare=recovered(expm_multiply(-A,E@Q))[0];dressed=recovered(E@Q2)[0]
  tests.append(dict(j=j,a=a,b=b,bare_fidelity=bare,dressed_fidelity=dressed))
 results.append(dict(h=h,gap=float(e[o[3]]-e[o[2]]),first_residual=residual(Q1),second_residual=residual(Q2),tests=tests));print(results[-1],flush=True)
out=dict(X=X.tolist(),Z=Z.tolist(),dimension=N,syndromes=len(lookup),single_errors=len(err),weight_two_total=total,weight_two_failures=fails,logical_weight_three=witness,scan=results)
print(json.dumps(out));(Path(__file__).resolve().parents[1]/'data/toe_20261204_distance3_recovery.json').write_text(json.dumps(out,indent=2)+'\n')
