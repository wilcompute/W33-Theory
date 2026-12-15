"""Construct exact native algebra-word matrix units and transfer spectral
multiplication, Frobenius and geometric flag. Trace-orthogonal compression."""
import itertools as it,json,numpy as np
from pathlib import Path
from toe_20261215_depth_and_exchange import graph
from toe_20261215_spectral_channel_bridge import rr,powm,solve,p
P=Path(__file__).parent
def inv(A):
 n=len(A);R,pv=rr(np.c_[A,np.eye(n,dtype=int)]);assert pv==list(range(n));return R[:,n:]
def null(A):
 R,pv=rr(A);n=A.shape[1];f=[j for j in range(n) if j not in pv];N=np.zeros((n,len(f)),int);N[f,np.arange(len(f))]=1;N[pv,:]=-R[:,f]%p;return N
def span(A):return len(rr(np.array(A).reshape(len(A),-1))[1])
def main():
 E,M,*_=graph();bridge=json.loads((P/'toe_20261215_spectral_channel_bridge_results.json').read_text());L=np.array(bridge['left_kernel_frame']);R=np.array(bridge['right_kernel_frame']);K={i:np.outer(L[:,a],R[b-40]) for i,(a,b) in enumerate(E) if i not in M}
 ch=json.loads((P/'toe_20261215_unimodular_chiral_completion_results.json').read_text());ix={e:i for i,e in enumerate(E)};sw=[ix[tuple(v)] for v in ch['switch_matching'][3:]]
 I=np.eye(12,dtype=int);D=[K[i] for i in sw]
 assert all(np.array_equal(d,np.outer(I[i],I[i])) for i,d in enumerate(D))
 # Eii K_e Ejj isolates elementary unit exactly; choose unit coefficient ±1 whenever possible.
 words=[];U={}
 for i,j in it.product(range(12),repeat=2):
  e=min((e for e,k in K.items() if k[i,j]),key=lambda e:abs(K[e][i,j]));a=int(K[e][i,j]);u=np.outer(I[i],I[j]);assert np.array_equal(D[i]@K[e]@D[j],a*u)
  # offdiagonal Lie word: commutator sandwiches split +/- root spaces (division by 2 a).
  if i!=j:
   def b(X,Y):return X@Y-Y@X
   C=b(D[i],b(K[e],D[j]));Q=b(D[i],C)
   assert np.array_equal(C+Q,2*a*u)
  U[i,j]=u;words.append({'row':i,'col':j,'left_switch':sw[i],'middle_link':e,'right_switch':sw[j],'coefficient':a})
 assert len(rr(np.array(list(U.values())).reshape(144,144))[1])==144
 maxcoeff=max(abs(w['coefficient']) for w in words)
 def transfer(A):return [[w['row'],w['col'],w['middle_link'],int(A[w['row'],w['col']]*pow(w['coefficient']%p,-1,p)%p)] for w in words if A[w['row'],w['col']]%p]
 FLS=json.loads((P/'toe_20261215_matter_residue_flag_results.json').read_text())['rows'];rows=[]
 for a,f in zip(bridge['rows'],FLS):
  T=np.array(a['companion']);G=np.array(a['trace_pairing']);Frob=np.array(a['Frobenius']);Gi=inv(G)
  # dual moment coordinates transform via M^t (commutative algebra), trace metric Gi
  Mp=[powm(T,j).T for j in range(12)]
  blocks=[]
  for b in f['blocks']:
   X=np.array(b['filtered_family_basis_x_y_z'])
   # actual flags expressed in dual moment coordinates. algebra stabilizer of entire 3-space.
   XC=null(X.T).T # annihilator of X in standard dot pairing
   C=np.column_stack([(XC@m@X%p).ravel() for m in Mp]);st=null(C);assert st.shape[1]>=1
   assert not np.any(C[:,0])
   H=X.T@Gi@X%p;hr=len(rr(H)[1]);proj=[];compressed=[];commrank=None;closure=None
   # nested flag projectors from any chosen complement, independent of nondegenerate trace restrictions.
   B=np.column_stack([X,np.eye(12,dtype=int)]);pv=rr(B)[1];B=B[:,pv];assert np.array_equal(B[:,:3],X);Bi=inv(B)
   for n in [1,2,3]:
    Q=B[:,:n]@Bi[:n]%p;assert np.array_equal(Q@Q%p,Q);proj.append(Q)
   for i,j in it.product(range(3),repeat=2):assert np.array_equal(proj[i]@proj[j]%p,proj[min(i,j)])
   if hr==3:
    W=inv(H)@X.T@Gi%p;assert np.array_equal(W@X%p,np.eye(3,dtype=int))
    cp=[W@m@X%p for m in Mp]
    for c in cp:assert np.array_equal(c.T@H%p,H@c%p)
    cr=span(cp);comm=[(c@d-d@c)%p for c,d in it.combinations(cp,2)];commrank=span(comm)
    closure=span(cp+comm)
    Q=X@W%p;assert np.array_equal(Q@Q%p,Q)
    compressed=[c.tolist() for c in cp]
   else:cr=None;Q=None
   blocks.append({'weight':b['weight'],'family_algebra_stabilizer_dim':st.shape[1],'stabilizer_polynomial_basis':st.tolist(),'trace_gram_rank':hr,'trace_gram':H.tolist(),'compressed_multiplication_rank':cr,'compressed_commutator_rank':commrank,'combined_rank':closure,'trace_orthogonal_projector':None if Q is None else Q.tolist(),'flag_projectors':[q.tolist() for q in proj],'compressed_multiplications':compressed})
  rows.append({'char':a['char'],'spectral_multiplication_word_expansion':transfer(T.T),'spectral_Frobenius_dual_word_expansion':transfer(inv(Frob).T),'blocks':blocks})
 print('matrix units',len(words),'max coeff',maxcoeff,'blocks',[(r['char'],[(b['weight'],b['family_algebra_stabilizer_dim'],b['trace_gram_rank'],b['compressed_multiplication_rank'],b['compressed_commutator_rank'],b['combined_rank']) for b in r['blocks']]) for r in rows],flush=True)
 return {'prime':p,'matrix_units':words,'all_matrix_units_product_and_Lie_words':True,'max_abs_product_coefficient':maxcoeff,'all_144_units':True,'generated_associative_algebra_dim':144,'generated_Lie_algebra_dim_char_not2':144,'rows':rows,'scope':'projected native link algebra, multiplication via products/commutators of projected rank-one controls; not equality of raw split algebra or physical Hamiltonian synthesis. Trace compression depends on supplied residue algebra and trace normalization.'}
if __name__=='__main__':(P/'toe_20261215_spectral_operator_completion_results.json').write_text(json.dumps(main(),separators=(',',':'))+'\n')
