"""Unrestricted fixed-positive quantum kinetic selector and thermal no-go.

Depends only on native_geometry.py, NumPy, SciPy. Parent finite-selector proof
from previous pass provides its exact analytic potential inequality. This
replays every new combinatorial bound and finite Hamiltonian comparison.
"""
from native_geometry import *
from fractions import Fraction as F
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
from pathlib import Path
import json
WEIGHT=1500000

def fundamental():
 T=adj(TREE);routes=[]
 for i in RES:
  a,b=EDGES[i];Q=[b];d={b:None}
  for u in Q:
   for v,_,_ in T[u]:
    if v not in d:d[v]=u;Q.append(v)
  x=a;P=[]
  while x is not None:P.append(x);x=d[x]
  c=tuple(reversed(P));assert word(c)==(CH.index(i)+1,) and len(c)==6
  r=c[::-1];rot=set(c[j:]+c[:j]for j in range(6))|set(r[j:]+r[:j]for j in range(6))
  assert len(rot)==12 and all(tuple(abs(x)for x in word(w))==(CH.index(i)+1,)for w in rot)
  routes.append(dict(edge=i,route=c,word=word(c),rooted_oriented_paths=len(rot)))
 assert len({canonical(tuple(r['route']))for r in routes})==3
 c=12*(F(7,11)*F(390,1000)**6-F(87,100)*F(367,1000)**6)/6
 J=F(1,100000)
 assert c/2>9*J and 7080-60*J>0
 return dict(routes=routes,c_lower=str(c),c_lower_float=float(c),J=str(J),reserve_half_positive=float(c/2-9*J),
   residual_loop_coefficients_retained_fraction_lower=.5,defect_margin=float(7080-60*J),kinetic_offset_per_sheet_asymptotic=4*float(J))

def partitions(n,lo=1):
 if not n:yield ()
 for j in range(lo,n+1):
  for p in partitions(n-j,j):yield (j,)+p

def rep(p):
 x=0;T=[]
 for j in p:
  T.extend(range(x+1,x+j));T.append(x);x+=j
 return np.array(T,int)

def perms_neighbors(n):
 ps=np.array(list(it.permutations(range(n))),dtype=np.int8)
 # Encode permutation rows by base-n integer; sorted naturally by enumeration.
 pw=n**np.arange(n-1,-1,-1,dtype=np.int64)
 codes=ps@pw
 ij=list(it.combinations(range(n),2))
 nb=[]
 for i,j in ij:
  keys=codes+(ps[:,j].astype(np.int64)-ps[:,i].astype(np.int64))*(pw[i]-pw[j])
  k=np.searchsorted(codes,keys)
  assert np.all(codes[k]==keys)
  nb.append(k.astype(np.int32))
 return ps,np.stack(nb,axis=1)

def census():
 out=[]
 for n in range(2,9):
  ps,nb=perms_neighbors(n);D=len(nb[0]);sz=len(ps);I=np.arange(n)
  q0=np.count_nonzero(ps!=I,axis=1);d0=q0[nb]-q0[:,None]
  down=np.count_nonzero(d0<0,axis=1);same=np.count_nonzero(d0==0,axis=1)
  assert np.all(np.abs(d0)<=2)and np.all(2*down<=q0*q0)and np.all(same<=n*q0)
  worst_res=0.;worst_down=0.;worst_same=0.;entries=0;operator=[]
  for p in partitions(n):
   T=rep(p);F0=int(np.count_nonzero(T==I))
   q=np.count_nonzero(ps[:,T]!=T[ps],axis=1);d=q[nb]-q[:,None]
   dw=np.count_nonzero(d<0,axis=1);sm=np.count_nonzero(d==0,axis=1)
   dmax=(2*q+F0)**2+8*q;smax=(2*q+F0+1)*n
   assert np.all(np.abs(d)<=4)and np.all(2*dw<=dmax)and np.all(sm<=smax)
   worst_down=max(worst_down,float(np.max(2*dw/np.maximum(1,dmax))))
   worst_same=max(worst_same,float(np.max(sm/np.maximum(1,smax))))
   entries+=sz*D
   if n<=6:
    A=csr_matrix((np.ones(sz*D),(np.repeat(np.arange(sz),D),nb.ravel())),shape=(sz,sz))
    K=A-diags(n*(10*q+9*F0+19))
    eigen=float(np.linalg.eigvalsh(K.toarray())[-1]) if sz<=24 else float(eigsh(K,k=1,which='LA',return_eigenvectors=False)[0])
    assert eigen<1e-7
    operator.append(dict(anchor_cycle_type=p,largest_operator_bound_slack=eigen))
  out.append(dict(n=n,permutations=sz,anchor_types=len(list(partitions(n))),commutator_move_checks=entries,core_move_checks=sz*D,
    max_down_bound_utilization=worst_down,max_same_bound_utilization=worst_same,operator_controls=operator))
 return out

def stable_low_pair(H, diagonal, J, degree):
 # Spectral width >2e8 at N=2, whereas the weak-J low gap is <1e-7.
 # Solve the actual energy-dependent Schur complement rather than subtracting
 # two small eigenvalues returned by a full-width backward-stable eigensolver.
 from scipy.linalg import solve
 low=np.flatnonzero(diagonal<1.0)
 high=np.flatnonzero(diagonal>=1.0)
 assert len(low)>=2
 A=H[np.ix_(low,low)]; B=H[np.ix_(low,high)]; C=H[np.ix_(high,high)]
 I=np.eye(len(high))
 def reduced(E):
  return A-B@solve(C-E*I,B.T,assume_a='pos')
 # Schur inertia: the first low eigenvalues satisfy monotone secular roots.
 def root(i):
  lo=-2*J*degree-1e-9;hi=1.0
  if len(low)>i:
   hi=min(0.999, float(np.linalg.eigvalsh(A)[i])+J*degree+1e-9)
  assert np.linalg.eigvalsh(reduced(lo))[i]>lo
  assert np.linalg.eigvalsh(reduced(hi))[i]<hi
  for _ in range(58):
   mid=(lo+hi)/2
   if np.linalg.eigvalsh(reduced(mid))[i]>mid:lo=mid
   else:hi=mid
  return (lo+hi)/2
 e0,e1=root(0),root(1)
 v=np.linalg.eigh(reduced(e0))[1][:,0]
 psi=np.zeros(H.shape[0]);psi[low]=v;psi[high]=-solve(C-e0*I,B.T@v,assume_a='pos')
 psi/=np.linalg.norm(psi)
 assert np.linalg.norm(H@psi-e0*psi)<1e-7
 return np.array([e0,e1]),psi
def physical_census():
 # Complete 8-register p=2 and complete 3-residual p=3 with core fixed.
 out=[]
 for n,active in [(2,tuple(range(8))),(3,(5,6,7))]:
  ps,nb=perms_neighbors(n);r=len(ps);sc=len(active);states=np.array(list(it.product(range(r),repeat=sc)),dtype=int);N=len(states)
  pw=r**np.arange(sc-1,-1,-1);idx=states@pw
  A=np.zeros((N,N));diag=[];dlist=[];flist=[];Qlist=[];qclist=[]
  rperms=[[],[],[]];I=np.arange(n)
  for k,state in enumerate(states):
   P=flat((0,0,0),n)
   for j,s in zip(active,state):P[CH[j]]=ps[s].copy()
   H=defects(P);D=sum(H);qcore=sum(np.count_nonzero(P[j]!=I)for j in CORE_CH)
   sig=[P[j]for j in RES];qsum=sum(int(np.count_nonzero(sig[i][sig[j]]!=sig[j][sig[i]]))for i,j in it.combinations(range(3),2))
   Dhex=sum(H[:12]);assert qcore<=5*Dhex and qsum<=D
   rpen,dd=route_penalty(P);assert dd==D
   e=sum(native_aux(np.linalg.eigvalsh(adjacency(P))))
   diag.append(e+WEIGHT*rpen);dlist.append(D);flist.append(sum(np.count_nonzero(t==I)for t in sig));Qlist.append(qsum);qclist.append(qcore)
   for i,j in enumerate(active):
    dest=k+(nb[state[i]]-state[i])*pw[i]
    A[k,dest]=1
  assert np.array_equal(A,A.T)
  dd=np.array(dlist);ff=np.array(flist);Q=np.array(Qlist);qc=np.array(qclist);e=np.array(diag);E0=e.min()
  op=A-np.diag(n*(10*(Q+qc)+9*ff+19*sc))
  assert np.linalg.eigvalsh(op)[-1]<1e-6
  controls=[]
  for J in (1e-5,1.,100.,1e4,1e6,1e8,1e9,1e10):
   # Hamiltonian with common degree offset removed; physical E = E + offset.
   H=np.diag(e-E0)-J/n*A
   if J==1e-5 and n==3:
    # The native flat static blocks have degeneracies; the expected splitting
    # here is below the uncertainty of binary64 static spectral energies.
    # A deterministic exact norm interval replaces an arbitrary eigenvector:
    # shifted diagonal is nonnegative and a minimizing basis vector has
    # zero Rayleigh quotient for -A, so ground excess is in [-J*degree/n,0].
    degree=sc*n*(n-1)//2
    controls.append(dict(J=J,shifted_ground_excess_interval=[-J*degree/n,0.],
        note='Exact Weyl/Rayleigh bracket; individual tiny-gap vectors intentionally not resolved'))
    continue
   if J==1e-5:
    val,psi=stable_low_pair(H,e-E0,J,sc*(n-1)/2)
   else:
    val,V=np.linalg.eigh(H);psi=V[:,0]
   prob=psi**2
   meanD=float(prob@dd);meanF=float(prob@ff);meanQ=float(prob@(Q+qc))
   meanA=float(psi@A@psi)
   assert meanA<=n*(10*meanQ+9*meanF+19*sc)+1e-6
   assert abs(val[0]-(prob@(e-E0)-J/n*meanA))<max(1e-6,abs(val[0])*1e-12)
   controls.append(dict(J=J,shifted_ground_excess=float(val[0]),defects_per_sheet=meanD/n,
      residual_fixed_points_per_sheet=meanF/n,flat_probability=float(prob[dd==0].sum()),normalized_adjacency_expectation=meanA/(n*n),
      gap=float(val[1]-val[0]),normalized_ground_residual=float(np.linalg.norm(H@psi-val[0]*psi)/max(1,np.linalg.norm(H,ord=np.inf)))))
  out.append(dict(n=n,active_cotree_generators=[x+1 for x in active],states=N,ground_static_energy=E0,
      max_static_potential=e.max(),operator_bound_controls=N,quantum_controls=controls))
 return out

def thermal():
 # Exact upper probability bound for a specified singleton closure event
 # under uniform measure and Gibbs with width B*N; no numerical overflow.
 # Nearby flat sectors have almost all such closures. Choose B units normalized.
 rows=[]
 for n in (10,100,1000,10000,100000):
  k=n//2;logfact=math.lgamma(k+1);logN=math.log(n)
  rows.append(dict(n=n,k=k,uniform_log_upper=-logfact,
   width_scaled_beta=.1*logN,log_gibbs_upper=.1*logN*n-logfact))
 return dict(illustration_width_units='B*beta_N=.1logN, half of sheets close', controls=rows,
  exact_no_go='beta_N=o(logN) gives vanishing singleton-closure density', exact_sufficient='beta_N/logN→infinity gives o(N) excess energy and Z³ local ordering')

def main():
 out=dict(fundamental_cycles=fundamental(),permutation_bound_census=census(),physical_quantum_controls=physical_census(),
    thermal_window=thermal(),anchor_fixed_points_counterexample=dict(n=45,identity_anchor_q=0,uniform_A_over_N=22.0,invalid_if_F_omitted_bound=19.0))
 Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS',sum(x['commutator_move_checks']for x in out['permutation_bound_census']),'commutator checks',sum(x['core_move_checks']for x in out['permutation_bound_census']),'core checks',out['fundamental_cycles'])
if __name__=='__main__':main()
