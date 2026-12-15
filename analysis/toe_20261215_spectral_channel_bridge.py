"""Compare native rank-switch algebra to actual reduced 12-point algebras.
Construct multiplication/trace, Frobenius obstruction, and physical tangent span.
"""
import itertools as it,json,numpy as np,sympy as sp
from collections import Counter
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
P=Path(__file__).parent;p=10009
def rr(A):
 A=np.array(A,dtype=np.int64).copy()%p;r=0;pv=[]
 for j in range(A.shape[1]):
  q=next((i for i in range(r,len(A)) if A[i,j]),None)
  if q is None:continue
  A[[r,q]]=A[[q,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
  for i in range(len(A)):
   if i!=r:A[i]=(A[i]-A[i,j]*A[r])%p
  pv.append(j);r+=1
  if r==len(A):break
 return A[:r],pv
def solve(A,b):
 R,pv=rr(np.column_stack([A,b]));n=A.shape[1]
 if n in pv:return None
 v=np.zeros(n,dtype=int);v[pv]=R[:,n];assert np.array_equal(A@v%p,b%p);return v
def powm(A,k):
 R=np.eye(len(A),dtype=np.int64)
 while k:
  if k&1:R=R@A%p
  A=A@A%p;k//=2
 return R
def scc(A):
 n=len(A);R=A.copy().astype(bool)|np.eye(n,dtype=bool)
 for k in range(n):R|=R[:,k,None]&R[None,k,:]
 seen=set();out=[]
 for j in range(n):
  if j not in seen:
   q=list(map(int,np.flatnonzero(R[j]&R[:,j])));seen.update(q);out.append(q)
 return out
def main():
 E,M,adj,L=graph();A=np.zeros((40,40),int)
 for a,b in E:A[a,b-40]=1
 ch=json.loads((P/'toe_20261215_unimodular_chiral_completion_results.json').read_text());pairs=ch['switch_matching'];R=[a for a,b in pairs];C=[b-40 for a,b in pairs];r=ch['complement_rows'];c=ch['complement_cols_zero_based'];J=np.array(ch['minor_inverse'])
 # original kernel frames normalized on switches coordinates; take last12 for marked.
 left=np.zeros((15,40),int);right=np.zeros((40,15),int)
 left[:,R]=np.eye(15,dtype=int);left[:,r]=-A[np.ix_(R,c)]@J
 right[C,:]=np.eye(15,dtype=int);right[c,:]=-J@A[np.ix_(r,C)]
 assert not np.any(left@A) and not np.any(A@right)
 left=left[3:];right=right[:,3:]
 B=A.copy()
 for j in M:a,b=E[j];B[a,b-40]=0
 assert not np.any(left@B) and not np.any(B@right)
 keep=[i for i in range(160) if i not in M]
 K=np.column_stack([np.outer(left[:,E[i][0]],right[E[i][1]-40]).ravel() for i in keep])
 rank=len(rr(K)[1])
 # gauge gradient null relation for every vertex
 for v in range(80):
  q=sum((K[:,j] for j,i in enumerate(keep) if v in E[i]),np.zeros(144,int));assert not np.any(q)
 # all isolated elementary projected switches accessible in linear span?
 # compute annihilator of span -> quick membership.
 Rt,pv=rr(K.T);free=[j for j in range(144) if j not in pv];N=np.zeros((144,len(free)),int);N[free,np.arange(len(free))]=1;N[pv,:]=-Rt[:,free]%p
 unit=(~np.any(N,axis=1)).reshape(12,12);assert np.all(unit.diagonal())
 direct=A[np.ix_(R[3:],C[3:])]!=0;direct_scc=scc(direct);unit_scc=scc(unit)
 # Construct full native supported multiplication if accessible. Need companion including subdiagonal
 # and last column. Search ordering for accessible permuted companion.
 def comp_order(coeff):
  # required all nonzero last-column entries, so terminal must allow inbound all.
  for end in range(12):
   if not all(unit[i,end] for i in range(12)):continue
   def dfs(path,seen):
    if len(path)==12:return path if path[-1]==end else None
    for q in range(12):
     if q in seen or (q==end and len(path)!=11) or not unit[q,path[-1]]:continue
     ans=dfs(path+[q],seen|{q})
     if ans:return ans
   for start in range(12):
    if start==end:continue
    a=dfs([start],{start})
    if a:return a
  return None
 # independent diagonal and arrowhead edges can realize any monic degree12 polynomial.
 # Choose center with pair both directions. If full star, set A[0,j]=1,
 # A[j,0]= -P(d_j)/prod_{k!=j}(d_j-d_k), center trace adjustment.
 center=next((i for i in range(12) if all(unit[i,j] and unit[j,i] for j in range(12))),None)
 rows=[]
 for q in json.loads((P/'toe_20261215_matter_evaluation_map_results.json').read_text())['rows']:
  co=np.array(q['R12_quotient'],dtype=int);T=np.zeros((12,12),dtype=int);T[1:,:-1]=np.eye(11,dtype=int);T[:,-1]=-co[:-1]%p
  # trace pairing in monomial basis, Frobenius matrix on powers t^i.
  Pows=[powm(T,i) for i in range(23)];G=np.array([[np.trace(Pows[i+j])%p for j in range(12)] for i in range(12)],int);assert len(rr(G)[1])==12 and np.array_equal(T.T@G%p,G@T%p)
  F=np.column_stack([powm(T,p*i)[:,0] for i in range(12)]);assert np.array_equal(F.T@G@F%p,G%p)
  from math import lcm
  deg=q['quotient_factor_degrees'];m=lcm(*deg);assert np.array_equal(powm(F,m),np.eye(12,dtype=int))
  for k in range(1,m):assert not np.array_equal(powm(F,k),np.eye(12,dtype=int))
  # same basis projection linear map LP: spectral norm polynomial det multiplication = resultant
  x=sp.symbols('x');v=sp.symbols('v');f=sp.Poly(sum(int(c)*x**i for i,c in enumerate(co)),x,modulus=p)
  assert [int(z)%p for z in reversed(sp.Matrix(T).charpoly().all_coeffs())]==list(co)
  # Frobenius-fixed idempotent count = 2^#distinct factors versus 2^12 native.
  # explicit local multiplication transfer: basis t^i to channel i; cross-couplings required generally.
  direct_solution=solve(K,T.ravel());order=comp_order(co)
  sol=None;mode=None;M0=None
  if direct_solution is not None:sol=direct_solution;mode='power_basis_companion';M0=T
  elif order is not None:
   M0=np.zeros((12,12),int);M0[np.ix_(order,order)]=T;sol=solve(K,M0.ravel());assert sol is not None;mode='permuted_companion'
  elif center is not None:
   rest=[i for i in range(12) if i!=center];ds=list(range(1,12));M0=np.zeros((12,12),int)
   for j,d in zip(rest,ds):
    den=1
    for e in ds:
     if e!=d:den=den*(d-e)%p
    M0[j,j]=d;M0[center,j]=1;M0[j,center]=-int(f.eval(d))*pow(den,-1,p)%p
   M0[center,center]=(-co[-2]-sum(ds))%p
   assert [int(z)%p for z in reversed(sp.Matrix(M0).charpoly().all_coeffs())]==list(co)
   sol=solve(K,M0.ravel());assert sol is not None;mode='arrowhead'
  rows.append({'char':q['char'],'factor_degrees':deg,'Frobenius_order':m,'fixed_idempotents':2**len(deg),'native_idempotents':4096,'minimal_splitting_extension_degree':m,'companion':T.tolist(),'trace_pairing':G.tolist(),'Frobenius':F.tolist(),'power_basis_companion_in_physical_tangent':direct_solution is not None,'constructed_physical_tangent_mode':mode,'mode_matrix':None if M0 is None else M0.tolist(),'edge_amplitudes':None if sol is None else [[i,int(a)] for i,a in zip(keep,sol) if a]})
 print('tangent rank',rank,'direct SCCs',direct_scc,'unit SCCs',unit_scc,'center',center,flush=True)
 return {'prime':p,'native_projected_tangent_rank':rank,'native_projected_tangent_nullity':157-rank,'native_gauge_gradient_dim':79,'direct_cross_edges':int(np.count_nonzero(direct)),'direct_cross_scc':direct_scc,'elementary_accessible_count':int(unit.sum()),'elementary_accessible_scc':unit_scc,'accessible_units':unit.astype(int).tolist(),'left_kernel_frame':left.tolist(),'right_kernel_frame':right.tolist(),'rows':rows,'scope':'exact algebra split obstruction and explicit transported spectral multiplication; physical tangent test on native existing electric edge coefficients over GF(p), not all nonlinear dynamics or canonical identification'}
if __name__=='__main__':(P/'toe_20261215_spectral_channel_bridge_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
