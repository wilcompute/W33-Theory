"""Independent direct eigenvector recurrence on selected restricted supports
checks complete sixth-order word census including multi-potential sets."""
import itertools as it,numpy as np,json
from toe_20261215_depth_and_exchange import graph
from toe_20261215_complete_sixth import one,calc,pattern,comps
from toe_20261215_full_next_cut_series import fhat
from pathlib import Path
P=Path(__file__).parent
def direct(N,A,target):
 # find unit pivot coordinates in magnetic lattice by modular elimination.
 B=A.copy()%N;I=[];J=[];r=0;row=list(range(len(A)))
 for j in range(A.shape[1]):
  k=next((i for i in range(r,len(A)) if B[i,j]%3),None)
  if k is None:continue
  B[[r,k]]=B[[k,r]];row[r],row[k]=row[k],row[r]
  B[r]=B[r]*pow(int(B[r,j]),-1,N)%N
  q=B[:,j].copy();q[r]=0;B=(B-q[:,None]*B[r])%N
  I.append(row[r]);J.append(j);r+=1
 assert not np.any(B[r:])
 # pivot rows give unambiguous coordinates for entire orbit (image of A).
 shape=(N,)*r;V=np.indices(shape).reshape(r,-1);# solve using B transformed? generate coefficients of independent cols.
 Pm=A[:,J]%N;Z=(Pm@V)%N;g=N*N*(1-np.cos(2*np.pi*np.arange(N)/N));gap=g[Z].sum(0).reshape(shape)
 # Find column coordinates using pivot row matrix inverse mod N.
 W=Pm[I].copy();Q=np.eye(r,dtype=int)
 for j in range(r):
  k=next(i for i in range(j,r) if W[i,j]%3);W[[j,k]]=W[[k,j]];Q[[j,k]]=Q[[k,j]]
  a=pow(int(W[j,j]),-1,N);W[j]=W[j]*a%N;Q[j]=Q[j]*a%N
  q=W[:,j].copy();q[j]=0;W=(W-q[:,None]*W[j])%N;Q=(Q-q[:,None]*Q[j])%N
 shift=Q@A[I]%N;assert np.array_equal(Pm@shift%N,A%N)
 zero=(0,)*r;assert np.count_nonzero(gap<1e-8)==1;gap[zero]=1
 f=fhat(N)
 def series(q):
  ps=[np.zeros(shape,complex)];ps[0][zero]=1;es=[0.]
  for n in range(1,7):
   u=np.zeros(shape,complex)
   for j in range(A.shape[1]):
    for k in range(1,N):
     u+=f[k]*np.exp(2j*np.pi*k*q/N if j==target else 0)*np.roll(ps[-1],tuple(k*shift[:,j]),axis=tuple(range(r)))
   en=u[zero];es.append(en.real);v=-u
   for k in range(1,n+1):v+=es[k]*ps[n-k]
   v=v/gap;v[zero]=0;ps.append(v)
  return np.array(es)*N*N
 return (series(1)-series(0))[6]
def classify(A,N):
 # brute enumerate closed net harmonics on small support (N3 or N9).
 z=np.array(list(it.product(range(N),repeat=A.shape[1])),int);B=np.unique(A,axis=0);z=np.concatenate([q[np.all(q@B.T%N==0,axis=1)] for q in np.array_split(z,64)])
 result=np.zeros(A.shape[1])
 for net in z:
  if not np.any(net):continue
  d=np.count_nonzero(net)
  # zero-net extra edge either omitted or occurs >=2; nonzero support all >=1.
  for k in range(d,min(6,A.shape[1])+1):
   for extra in it.combinations(np.flatnonzero(net==0),k-d):
    sel=sorted([*np.flatnonzero(net),*extra])
    for counts in comps(6,k):
     if any(net[i]==0 and n==1 for i,n in zip(sel,counts)):continue
     free=6-k;vv=np.array(list(it.product(range(1,N),repeat=free)),dtype=int).reshape(-1,free) if free else np.zeros((1,0),int)
     cols=[];j=0
     for i,n in zip(sel,counts):
      block=vv[:,j:j+n-1];j+=n-1;cols.extend([*block.T,(net[i]-block.sum(1))%N])
     H=np.array(cols).T;H=H[np.all(H!=0,axis=1)];Z=np.broadcast_to(net[sel],(len(H),k))
     result[sel]+=calc(N,pattern(A[:,sel]),counts,H,Z)
 return result
def main():
 E,M,adj,L=graph();low=[v for v,a in enumerate(adj) if len(a)==3];a=low[0];b=adj[a][0][0]
 S=lambda v:set(i for q,i in adj[v])
 cases={'adjacent3_4':sorted(S(a)|S(b)),'disjoint3_3':sorted(S(a)|S(low[1])),'star4_extra':sorted(S(b)|{next(i for q,i in adj[a] if i not in S(b))})}
 rows=[]
 for N in [3,9]:
  for name,s in cases.items():
   A=L[:,s];pattern_rows=np.unique(A,axis=0)
   # classify with reduced matrix for closure but calc needs full L (use A).
   if N==9 and len(s)==6:
    # avoid 9^6 x 1382 dense; enumerate kernel via mod pivot using row basis.
    # classify's matrix multiply uses full A: compress by passing repeated rows
    pass
   # classify closure in chunks via unique rows (patched below)
   val=classify(A,N)
   for j in [0,len(s)-1]:
    d=direct(N,A,j);q=val[j];assert abs(d-q)<max(1e-26,abs(q)*5e-5),(name,N,j,d,q)
    rows.append({'N':N,'case':name,'edges':s,'target':s[j],'explicit_words':float(q),'direct_recurrence':float(d)})
   print('PASS',name,N,flush=True)
 return rows
if __name__=='__main__':(P/'toe_20261215_sixth_independent_controls_results.json').write_text(json.dumps(main(),indent=2)+'\n')
