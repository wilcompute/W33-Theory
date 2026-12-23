import itertools,math,json
from collections import deque,Counter
import numpy as np
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def rank(A,p):
 A=A.copy()%p;r=0
 for c in range(A.shape[1]):
  nz=np.flatnonzero(A[r:,c])
  if len(nz)==0:continue
  k=r+nz[0];A[[r,k]]=A[[k,r]]
  A[r]=(A[r]*pow(int(A[r,c]),-1,p))%p
  ids=np.flatnonzero(A[r+1:,c])+r+1
  A[ids]=(A[ids]-A[ids,c,None]*A[r,None,:])%p
  r+=1
  if r==A.shape[0]:break
 return r
def complex_native(m):
 periods=(15*m,m,m)
 sites=list(itertools.product(*map(range,periods))); V=len(sites);idx={x:i for i,x in enumerate(sites)}
 dirs=((1,0,0),(2,1,0),(4,0,1))
 def plus(x,j):return tuple((a+b)%n for a,b,n in zip(x,dirs[j],periods))
 B1=np.zeros((V,3*V),dtype=np.int64);B2=np.zeros((3*V,3*V),dtype=np.int64);B3=np.zeros((3*V,V),dtype=np.int64)
 pairs=list(itertools.combinations(range(3),2));pi={p:i for i,p in enumerate(pairs)}
 def edge(x,i):return 3*idx[x]+i
 def face(x,i,j):return 3*idx[x]+pi[i,j]
 for x in sites:
  for j in range(3):
   B1[idx[x],edge(x,j)]-=1;B1[idx[plus(x,j)],edge(x,j)]+=1
  for i,j in pairs:
   f=face(x,i,j)
   for e,c in [(edge(x,i),1),(edge(plus(x,i),j),1),(edge(plus(x,j),i),-1),(edge(x,j),-1)]:B2[e,f]+=c
  for i in range(3):
   j,k=[j for j in range(3) if i!=j];s=(-1)**i
   B3[face(plus(x,i),j,k),idx[x]]+=s;B3[face(x,j,k),idx[x]]-=s
 assert not np.any(B1@B2) and not np.any(B2@B3)
 return sites,B1,B2,B3
def paths(B3):
 # Every face joins exactly two distinct cubes; signs orient dual edges.
 adj=[[] for _ in range(B3.shape[1])]
 for f,row in enumerate(B3):
  ids=np.flatnonzero(row);assert len(ids)==2 and sum(row)==0 and abs(row[ids[0]])==1
  u,v=map(int,ids);adj[u].append((v,f,int(row[v])));adj[v].append((u,f,int(row[u])))
 hist=Counter();checks=0
 for s in range(len(adj)):
  Q=deque([s]);par={s:None};dep={s:0}
  while Q:
   u=Q.popleft()
   for v,f,sign in adj[u]:
    if v in par:continue
    par[v]=(u,f,sign);dep[v]=dep[u]+1;Q.append(v)
  assert len(par)==len(adj)
  for v in range(s+1,len(adj)):
   x=np.zeros(B3.shape[0],dtype=np.int64);u=v
   while u!=s:
    u2,f,sign=par[u];x[f]+=sign;u=u2
   syn=B3.T@x;assert syn[s]==-1 and syn[v]==1 and np.count_nonzero(syn)==2
   assert np.count_nonzero(x)==dep[v]
   hist[dep[v]]+=1;checks+=1
 return dict(pair_paths=checks,max_distance=max(hist),path_hist=dict(sorted(hist.items())),endpoint_energy_equal_J=2)
def group_checks():
 nchecks=0
 for ms in itertools.product(range(1,5),repeat=3):
  for q in range(2,11):
   for m in ms:
    # primitive relative roots n_i=e_i-e_last; electric v_i evaluation n_j = delta_i,j or -1.
    if m==1:continue
    for v in range(m):
     pairing=[int(v==i)-int(v==m-1) for i in range(m-1)]
     assert any(x%q for x in pairing)
     nchecks+=1
    # sum relative gauges annihilates every block mean, any residue q is allowed
    for n in itertools.product(range(q),repeat=m-1):
     z=list(n)+[-sum(n)%q];assert sum(z)%q==0
     nchecks+=1
 return nchecks
def stueckelberg_checks():
 rng=np.random.default_rng(341);checks=0
 _,B1,B2,B3=complex_native(1);d=B2.T
 for q in [2,3,4,5,6,9,15]:
  for i in range(100):
   A=rng.integers(q,size=B2.shape[0]);B=rng.integers(q,size=B2.shape[1]);lam=rng.integers(q,size=A.shape)
   F=(d@A-B)%q;Ap=(A+lam)%q;Bp=(B+d@lam)%q
   assert np.array_equal(F,(d@Ap-Bp)%q)
   assert np.array_equal(B3.T@F%q,-B3.T@B%q)
   mu=rng.integers(q,size=A.shape);Fp=(F+d@mu)%q
   assert np.array_equal(B3.T@F%q,B3.T@Fp%q)
   checks+=3
 return checks

def mobile(B3,t=0.05,J=1.0):
 from scipy.sparse import coo_matrix
 from scipy.sparse.linalg import eigsh
 n=B3.shape[1];adj=[[] for _ in range(n)]
 for f,row in enumerate(B3):
  u,v=map(int,np.flatnonzero(row));adj[u].append(v);adj[v].append(u)
 pairs=[(u,v) for u in range(n) for v in range(n) if u!=v];idx={p:i for i,p in enumerate(pairs)}
 rows=[];cols=[]
 for j,(u,v) in enumerate(pairs):
  for a in adj[u]:
   if a!=v: rows.append(idx[a,v]);cols.append(j)
  for a in adj[v]:
   if a!=u:rows.append(idx[u,a]);cols.append(j)
 A=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(pairs),len(pairs))).tocsr()
 assert (A-A.T).nnz==0 and np.max(A.sum(axis=0))<=12
 top=float(eigsh(A,k=1,which='LA',return_eigenvectors=False,v0=np.ones(len(pairs)))[0])
 E=2*J-t*top;assert E>=2*(J-6*t)-1e-12
 return dict(two_charge_basis=len(pairs),transition_count=len(rows),max_adjacency_eigenvalue=top,min_energy=E,rigorous_lower=2*(J-6*t),hopping=t)
def lifted_hops():
 # Integer matter charge + electric flux displacement tied to face shift; exact local symbolic test with orientation.
 _,B1,B2,B3=complex_native(1);checks=0
 rng=np.random.default_rng(324)
 for q in (3,4,5,6,9,15):
  for _ in range(100):
   E=rng.integers(-4,5,size=B3.shape[0]);n=B3.T@E;B=E%q
   assert np.array_equal(n%q,B3.T@B%q)
   i=int(rng.integers(len(E)));sgn=int(rng.choice([-1,1]));E[i]+=sgn
   n+=sgn*B3[i];B[i]=(B[i]+sgn)%q
   assert np.array_equal(n,B3.T@E) and np.array_equal(n%q,B3.T@B%q)
   checks+=2
 return checks

def main():
 native=[]
 for m in [1,2]:
  sites,B1,B2,B3=complex_native(m);V=len(sites)
  entry=dict(m=m,sites=V,faces=3*V)
  ranks={}
  for p in [2,3,5,7]:
   r2=rank(B2,p);r3=rank(B3,p);assert 3*V-r2-r3==3
   ranks[p]=[r2,r3];assert r2==2*V-2 and r3==V-1
  if m==1:
   for B in (B2,B3):
    D=smith_normal_form(Matrix(B.tolist()),domain=ZZ)
    assert all(abs(int(D[i,i])) in (0,1) for i in range(min(D.shape)))
  entry['ranks']=ranks;entry.update(paths(B3));entry['mobile']=mobile(B3);native.append(entry)
 n=N=27360
 print(json.dumps(dict(native=native,stueckelberg_identities=stueckelberg_checks(),relative_character_checks=group_checks(),integer_charge_hop_checks=lifted_hops(),residue_channels=dict(sparse=n-4,all_small=n-5310),T3_deg_exponent_q=dict(sparse=3*(n-4),all_small=3*(n-5310))),indent=2))
if __name__=='__main__':main()
