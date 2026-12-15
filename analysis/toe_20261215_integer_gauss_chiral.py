"""Integer Gauss law and exact native chiral zero-mode lifting.
No identification with relativistic spacetime chirality."""
import json,itertools as it,numpy as np,sympy as sp
from scipy.sparse import coo_matrix,eye,csr_matrix,diags
from toe_20261215_depth_and_exchange import graph
def main():
 E,M,adj,L=graph();D=256
 # exact integer charges; last-edge flux arbitrary f in Z, tree dressing preserves f.
 # represent each flux fiber by all occupations with reservoir charge r=4-n.
 r=[4-i.bit_count() for i in range(D)]
 bg=0b10101010
 def flux(n,f):
  e=[];z=f
  for i in range(8):
   z-=((n>>i&1)-(bg>>i&1))+(r[n] if i==0 else 0);e.append(z)
  assert z==f;return e
 C=[]
 for v in range(8):
  u=[];a=[];s=[]
  for n in range(D):
   if n>>v&1:continue
   m=n|(1<<v);d=np.array(flux(m,0))-flux(n,0)
   assert np.array_equal(d,np.array([int(j<v) for j in range(8)]))
   assert r[m]==r[n]-1
   u.append(m);a.append(n);s.append((-1)**(n&((1<<v)-1)).bit_count())
  C.append(coo_matrix((s,(u,a)),shape=(D,D),dtype=int).tocsr())
 Z=csr_matrix((D,D),dtype=int);I=eye(D,dtype=int,format='csr')
 def eq(A,B):Q=A-B;Q.eliminate_zeros();return Q.nnz==0
 Q=diags([int(a==0) for a in r],dtype=int,format='csr');N=diags([4-a for a in r],dtype=int);P=diags([(-1)**i.bit_count() for i in range(D)],dtype=int)
 for i,j in it.product(range(8),repeat=2):
  assert eq(C[i]@C[j]+C[j]@C[i],Z)
  assert eq(C[i].T@C[j]+C[j]@C[i].T,I if i==j else Z)
 for i in range(8):
  assert eq(N@C[i]-C[i]@N,C[i]) and eq(P@C[i],-C[i]@P)
  assert eq(Q@C[i]@Q,Z)
  for j,k in it.combinations(range(8),2):assert eq(Q@C[i]@C[j]@C[k]@Q,Z)
 aliases=[]
 for n in range(1,10):
  occ=[k for k in range(9) if (k-4)%n==0];d=sum(__import__('math').comb(8,k) for k in occ)
  aliases.append({'modulus':n,'allowed_occupations':occ,'states_per_flux':d,'total_finite_flux_states':n*d,'integer_charge_exact':occ==[4],'odd_neutral_alias':any(k%2 for k in occ)})
 # native hopping A: balanced bipartite blocks, integer rank.
 A=np.zeros((40,40),dtype=int);index={}
 for j,(a,b) in enumerate(E):
  if j not in M:A[a,b-40]=1;index[a,b-40]=j
 R=sp.Matrix(A);assert R.rank()==28
 p=10009;w=next(k for k in range(2,p) if pow(k,3,p)==1)
 def rank(B):
  C=B.copy()%p;r=0
  for j in range(C.shape[1]):
   k=next((i for i in range(r,len(C)) if C[i,j]),None)
   if k is None:continue
   C[[r,k]]=C[[k,r]];C[r]=C[r]*pow(int(C[r,j]),-1,p)%p
   C[r+1:]=(C[r+1:]-C[r+1:,j,None]*C[r])%p;r+=1
   if r==len(C):break
  return r
 B=A.copy();chosen=[]
 for rank0 in range(28,40):
  for i,j in index:
   if (i,j) in chosen:continue
   B[i,j]=w
   if rank(B)==rank0+1:chosen.append((i,j));break
   B[i,j]=1
  else:raise AssertionError('rank augmentation failed')
 assert rank(B)==40
 # D rank<=12; det(A+(t-1)D) polynomial degree<=12 and vanishes to order>=12.
 # A-D+zD rank calculation at z=w establishes nonzero coefficient.
 # Compute exact coefficient at t=2 (t-1=1), integer determinant.
 Dm=np.zeros_like(A)
 for i,j in chosen:Dm[i,j]=1
 C=int(sp.Matrix(A+Dm).det());assert C!=0
 l,s,rt=np.linalg.svd(A.astype(float));K=l[:,28:].T@Dm@rt[28:,:].T
 sv=np.linalg.svd(K,compute_uv=False);assert min(sv)>1e-9
 tests=[]
 for theta in [0.1,0.01,0.001,0.0001]:
  a=A.astype(complex)+(np.exp(1j*theta)-1)*Dm
  q=np.linalg.svd(a,compute_uv=False)[-12:];tests.append({'theta':theta,'min_gap':float(min(q)),'max_of_small_gaps':float(max(q)),'max_rescaled_projection_residual':float(np.max(abs(q/theta-sv)))})
 # Integer U(1) full reservoir allows odd charged creators, closed neutral sector only even.
 return {'integer_reservoir_dim_per_flux':256,'integer_neutral_dim_per_flux':70,'integer_neutral_triple_creators_zero':True,'CAR':128,'flux_note':'f in Z, tree creators preserve f; alternate path shifts f by -1, exact bilateral Wilson shift (no finite truncation claim)','regulator_aliases':aliases,'native_bipartite_matrix_rank':28,'zero_modes_left':12,'zero_modes_right':12,'chiral_index':0,'minimum_link_twists_to_full_rank':12,'twisted_edges':[{'edge':index[i,j],'sites':[i,j+40]} for i,j in chosen],'ternary_phase_full_rank_mod_prime':p,'determinant_polynomial':'C*(t-1)^12','C':C,'projected_zero_mode_splitting_singular_values':sv.tolist(),'small_angle_tests':tests,'scope':'exact rank and integer Gauss law, balanced bipartite chiral symmetry not relativistic chirality or generation count'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
