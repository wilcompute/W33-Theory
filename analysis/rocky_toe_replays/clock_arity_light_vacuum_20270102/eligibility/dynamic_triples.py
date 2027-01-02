"""Dynamical incomplete-triple geometry, full charge and fixed-kinetic selector."""
import itertools as it,math,json
from collections import Counter,defaultdict
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.sparse import csr_matrix,diags,bmat,eye,coo_matrix
from scipy.sparse.linalg import eigsh

C=(3-math.sqrt(5))/2
K=3+2*math.sqrt(2)

def geometry(x):
 x=tuple(map(int,x));N=len(x);assert N%3==0 and all(len(set(x[i:i+3]))==3 for i in range(0,N,3))
 a=defaultdict(list);b=defaultdict(list)
 for i,u in enumerate(x):
  a[u].append(i)
  p=i//3*3;j,k=[x[q]for q in range(p,p+3)if q!=i]
  b[tuple(sorted((j,k)))].append(N+i)
 edges={ (i,N+i)for i in range(N)};sing=set(edges)
 def cycle(groups):
  for g in groups.values():
   if len(g)>1:
    for u,v in zip(g,g[1:]+g[:1]):yield tuple(sorted((u,v)))
 se=set(cycle(a));pe=set(cycle(b));edges|=se|pe;sing|=se
 L=np.zeros((2*N,2*N))
 for i,j in edges:L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
 assert L.diagonal().max()<=3 and np.all(L.sum(axis=1)==0)
 # Exact singleton-cycle comparison spectrum.
 e=[]
 for g in a.values():
  r=len(g)
  if r==1:lam=np.zeros(1)
  elif r==2:lam=np.array([0.,2.])
  else:lam=4*np.sin(np.pi*np.arange(r)/r)**2
  lo=(lam+2-np.sqrt(lam*lam+4))/2
  hi=(lam+2+np.sqrt(lam*lam+4))/2
  e.extend(np.r_[lo,hi].tolist())
 e=np.sort(e);d=N-len(a)
 E0=float(e[:N].sum())
 assert E0>=C*d-1e-9
 return L,edges,d,E0

def bitmask(edges,N):
 return sum(1<<(i*(2*N)+j)for i,j in edges)

def triple_cayley(N):
 tr=list(it.permutations(range(N),3));ix={t:i for i,t in enumerate(tr)};nbr=[];changes=[]
 for t in tr:
  out=[]
  for i in range(3):
   for x in range(N):
    if x not in t:
     z=list(t);z[i]=x;out.append(ix[tuple(z)])
  nbr.append(out)
 return np.array(tr),np.array(nbr,dtype=np.int32)

def census6():
 N=6;T=N//3;tr,nb=triple_cayley(N);q=len(tr);S=q*q
 states=np.array(list(it.product(range(q),repeat=2)),np.int32)
 E=[];d=[];masks=[];err=0.
 for i,j in states:
  L,edges,dd,e0=geometry(np.r_[tr[i],tr[j]])
  e=float(np.linalg.eigvalsh(L)[:N].sum());assert e>=e0-1e-10
  assert e>=C*dd-1e-10 and ((abs(e)<1e-8)==(dd==0))
  E.append(e);d.append(dd);masks.append(bitmask(edges,N))
 E=np.array(E);d=np.array(d);targets=[]
 targets.append((nb[states[:,0]]*q+states[:,1,None]));targets.append((states[:,0,None]*q+nb[states[:,1]]))
 dest=np.concatenate(targets,axis=1);D=dest.shape[1];assert D==N*(N-3)
 diff=d[dest]-d[:,None]
 down=(diff<0).sum(axis=1);same=(diff==0).sum(axis=1)
 assert np.all(abs(diff)<=1)and np.all(down<=2*d*d)and np.all(same<=3*N*d)
 maxedit=max((masks[i]^masks[int(j)]).bit_count()for i,js in enumerate(dest)for j in js)
 assert maxedit<=18
 A=csr_matrix((np.ones(S*D),(np.repeat(np.arange(S),D),dest.ravel())),shape=(S,S))
 assert (A-A.T).nnz==0
 bound=A-diags(N*(K*d+math.sqrt(2)))
 v0=np.ones(S)
 opmax=float(eigsh(bound,k=1,which='LA',return_eigenvectors=False,v0=v0)[0]);assert opmax<1e-8
 rows=[]
 for J in (.005,.01,.03,.05,.06,.1,.3,1.,3.,10.):
  H=diags(E)-J/N*A
  vals,V=eigsh(H,k=2,which='SA',v0=v0,tol=1e-11)
  p=V[:,0]**2;md=float(p@d);rank=float(p[d==0].sum())
  ex=float(V[:,0]@A@V[:,0]);assert ex<=N*(K*md+math.sqrt(2))+1e-6
  margin=C-J*K
  proof=math.sqrt(2)*J/margin if margin>0 else None
  if proof is not None:assert md<=proof+1e-6
  rows.append(dict(J=J,ground_shifted_energy=float(vals[0]),effective_geometry_gap=float(vals[1]-vals[0]),
    defect_expectation=md,perfect_matching_probability=rank,proved_defect_upper=proof,operator_residual=float(np.linalg.norm(H@V[:,0]-vals[0]*V[:,0]))))
 return dict(N=N,states=S,transitions=S*D,perfect_matchings=int(np.count_nonzero(d==0)),maximum_edge_toggles=maxedit,
   largest_operator_bound_residual=opmax,minimum_energies_by_defect=[dict(d=int(j),min=float(E[d==j].min()),states=int(np.count_nonzero(d==j)))for j in sorted(set(d))],
   quantum_effective_geometry=rows)

def random_controls():
 rng=np.random.default_rng(20270101);out=[]
 for N in (9,12,18,30,60,120):
  maxedit=0;emin=1e9;cnt=0
  for k in range(80):
   x=np.concatenate([rng.choice(N,3,replace=False)for _ in range(N//3)])
   L,edges,d,E0=geometry(x);e=float(np.linalg.eigvalsh(L)[:N].sum());assert e>=E0-1e-8
   if d:emin=min(emin,e/d)
   j=int(rng.integers(N));start=j//3*3;y=x.copy()
   y[j]=rng.choice(list(set(range(N))-set(x[start:start+3])))
   LL,ee,dd,_=geometry(y);assert abs(dd-d)<=1
   maxedit=max(maxedit,len(ee^edges));assert maxedit<=18
   cnt+=1
  out.append(dict(N=N,random_configurations=cnt,minimum_energy_per_defect=emin,max_edge_toggles=maxedit))
 return out

def fock(H):
 N=len(H)//2;states=[sum(1<<i for i in c)for c in it.combinations(range(2*N),N)];ix={x:i for i,x in enumerate(states)}
 rows=[];cols=[];v=[]
 hops=list(zip(*np.nonzero(np.triu(H,1))))
 for k,x in enumerate(states):
  rows.append(k);cols.append(k);v.append(sum(H[j,j]for j in range(2*N)if x>>j&1))
  for i,j in hops:
   i=int(i);j=int(j)
   if ((x>>i)^(x>>j))&1:
    y=x^(1<<i)^(1<<j);s=(-1)**((x&((1<<j)-(1<<(i+1)))).bit_count())
    rows.append(ix[y]);cols.append(k);v.append(s*H[i,j])
 A=coo_matrix((v,(rows,cols)),shape=(len(states),len(states))).tocsr();assert (A-A.T).nnz==0
 return A
def coupled_pair():
 N=6;x=np.arange(N);y=x.copy();y[0]=3
 A,_,d0,_=geometry(x);B,_,d1,_=geometry(y);assert (d0,d1)==(0,1)
 a=fock(A);b=fock(B);n=a.shape[0];I=eye(n,format='csr')
 ea,va=np.linalg.eigh(A);eb,vb=np.linalg.eigh(B);E0=ea[:N].sum();E1=eb[:N].sum()
 s=float(abs(np.linalg.det(va[:,:N].T@vb[:,:N])))
 assert E1>0
 out=[]
 for J in (.005,.05,.5,1.,3.):
  # one reversible slot-change edge; reproduce coefficient J/N.
  h=J/N
  H=bmat([[a+h*I,-h*I],[-h*I,b+h*I]],format='csr')
  v0=np.random.default_rng(237).normal(size=2*n)
  vals,V=eigsh(H,k=2,which='SA',tol=1e-11,v0=v0)
  psi=V[:,0].reshape(2,-1);rho=psi@psi.T
  low=np.linalg.eigvalsh([[E0+h,-h],[-h,E1+h]])[0]
  up=np.linalg.eigvalsh([[E0+h,-h*s],[-h*s,E1+h]])[0]
  assert low-1e-8<=vals[0]<=up+1e-8
  out.append(dict(J=J,energy=float(vals[0]),recolor_probability=float(rho[1,1]),geometry_purity=float(np.trace(rho@rho)),
    lower_static_compression=float(low),upper_Slater_projection=float(up),residual=float(np.linalg.norm(H@V[:,0]-vals[0]*V[:,0]))))
 return dict(states=2*n,matter_ground_protected=float(E0),matter_ground_defect=float(E1),conditional_slater_overlap=s,controls=out)

def entropy():
 # Labelled injective physical addresses: fixed beta small defect density.
 results=[]
 for J in (.01,.03,.05):
  margin=C-J*K
  for beta in (10.,100.,1000.):
   results.append(dict(J=J,beta=beta,large_N_defect_density_upper=min(1,(1+math.log(4))/(beta*margin))))
 # Global relabel gauge removes N! multiplicity. For N6 inspect exact
 # set partitions of slot positions via canonical first-occurrence labels.
 rows=[]
 for N in (3,6,9,12):
  # dynamic DP count orbit set partitions of labelled slots, with
  # no block containing two slots in any triple. Process one triple
  # at a time: choose which of its 3 slots attach to distinct old
  # blocks, all others introduce distinct canonical new blocks.
  levels={0:1}
  for _ in range(N//3):
   nxt=defaultdict(int)
   for b,c in levels.items():
    for k in range(min(3,b)+1):
     ways=math.comb(3,k)*math.prod(range(b-k+1,b+1))
     nxt[b+3-k]+=c*ways
   levels=nxt
  total=sum(levels.values());assert levels[N]==1
  rows.append(dict(N=N,anonymous_label_orbits=total,perfect_matching_orbits=1,distribution_by_duplicate_excess={str(N-b):v for b,v in sorted(levels.items())}))
 return dict(labelled_bound=results,gauge_partition_counts=rows)
def main():
 assert C>0 and C-.05*K>0
 out=dict(constants=dict(c=C,kinetic_coefficient=K,threshold=C/K,J_example=.05,bound_at_example=math.sqrt(2)*.05/(C-.05*K)),
   exhaustive_n6=census6(),larger_random=random_controls(),coupled_CAR=coupled_pair(),thermal=entropy())
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS triple geometry',out['exhaustive_n6']['states'],out['exhaustive_n6']['transitions'],'max toggles',out['exhaustive_n6']['maximum_edge_toggles'])
 print('coupled CAR',out['coupled_CAR']['states'],'threshold',C/K)
if __name__=='__main__':main()
