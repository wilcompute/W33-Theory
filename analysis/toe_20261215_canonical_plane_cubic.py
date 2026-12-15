"""Canonical ternary cubic from actual YYZ and determinant XYZ.
Y->Z projective identification via kernel of mixed determinant.
Intrinsic under shifts of Y lifts by X and Z lifts by E12."""
import itertools as it,json,numpy as np,sympy as sp
from pathlib import Path
from toe_20261215_spectral_operator_completion import null
from toe_20261215_spectral_channel_bridge import rr,p
P=Path(__file__).parent
def main():
 A=json.loads((P/'toe_20261215_actual_flag_cubic_results.json').read_text())['rows'];B=json.loads((P/'toe_20261215_intrinsic_plane_cup_results.json').read_text())['rows'];out=[]
 for a,b in zip(A,B):
  T=np.zeros((3,3,3),int);S=T.copy()
  for t in a['mixed_flag_tensor']:T[t['x_weight'],t['y_weight'],t['z_weight']]=t['value']
  for t in b['yyz_tensor']:S[*t['y_weights'],t['z_weight']]=t['value']
  # T(X,Y,M Y)=0 all X,Y. Six quadratic coefficients for each X.
  equations=[]
  for i,j,k in it.product(range(3),repeat=3):
   if j>k:continue
   Q=np.zeros((3,3),int);Q[:,k]+=T[i,j]
   if k!=j:Q[:,j]+=T[i,k]
   equations.append(Q.ravel())
  N=null(np.array(equations));assert N.shape==(9,1);M=N[:,0].reshape(3,3);assert len(rr(M)[1])==3
  # exact monomial coefficients
  C={}
  for j,k,l in it.product(range(3),repeat=3):
   e=tuple([j,k,l].count(i) for i in range(3));C[e]=(C.get(e,0)+int(S[j,k]@M[:,l]))%p
  # polynomial invariant map S -> cubic, 18 dimensional S (sym y,y) ->10
  sympairs=list(it.combinations_with_replacement(range(3),2))
  mon=list(it.combinations_with_replacement(range(3),3));E=np.zeros((10,18),int);shear=np.zeros((18,9),int)
  for n,(j,k) in enumerate(sympairs):
   for z in range(3):
    for l in range(3):E[mon.index(tuple(sorted([j,k,l]))),3*n+z]+=(1 if j==k else 2)*M[z,l]
    for i,l in it.product(range(3),repeat=2):
     shear[3*n+z,3*i+l]=(T[i,j,z]*int(l==k)+T[i,k,z]*int(l==j))*pow(2,-1,p)%p
  assert len(rr(E)[1])==10 and len(rr(shear)[1])==8 and not np.any(E@shear%p)
  # equivariance yields Hesse polynomial in these y coordinates.
  nonzero={e:v for e,v in C.items() if v};abc=[C.get(tuple(3*int(i==j) for i in range(3)),0) for j in range(3)]
  d=C.get((1,1,1),0);hesse=all(e in [(3,0,0),(0,3,0),(0,0,3),(1,1,1)] for e in nonzero)
  cyclic1={(2,1,0),(0,2,1),(1,0,2)};cyclic2={(2,0,1),(1,2,0),(0,1,2)}
  cyclic=set(nonzero) in [cyclic1,cyclic2];assert hesse or cyclic,nonzero
  if hesse:
   abcprod=int(np.prod(np.array(abc,dtype=np.int64))%p);delta=(d**3+27*abcprod)%p;smooth=abcprod!=0 and delta!=0
   j=(-pow(d,3,p)*pow((d**3-216*abcprod)%p,3,p)*pow(abcprod*pow(delta,3,p)%p,-1,p))%p if smooth else None
   kind='Hesse diagonal' if d==0 else 'Hesse'
  else:
   # All three cyclic coefficients are nonzero, p!=3. Multiplying
   # derivative equations of potential all-nonzero singular point forces 9abc=0.
   # Diagonal automorphism (1,omega,omega²) has order3 and fixed coordinate points;
   # on smooth genus-one curve this forces geometric j=0.
   smooth=True;j=0;delta=None;kind='cyclic order-three cubic'
   # direct polynomial transformation test for order-three diagonal automorphism.
   w=next(k for k in range(2,p) if pow(k,3,p)==1)
   assert len({(e[1]+2*e[2])%3 for e in nonzero})==1
  if smooth:
   q=np.arange(p,dtype=np.int64);powers=[np.ones(p,dtype=np.int64),q,q*q%p,q*q%p*q%p];cnt=0
   for y in range(p):
    value=sum((v*pow(y,e[1],p)*powers[e[2]] for e,v in nonzero.items()),np.zeros(p,dtype=np.int64))
    cnt+=int(np.count_nonzero(value%p==0))
   val=sum((v*powers[e[2]] for e,v in nonzero.items() if e[0]==0),np.zeros(p,dtype=np.int64))
   cnt+=int(np.count_nonzero(val%p==0))+int(C.get((0,0,3),0)==0)
   tr=p+1-cnt;assert abs(tr)<=2*p**.5
  else:cnt=None;tr=None
  out.append({'char':a['char'],'canonical_Y_to_Z_up_to_scalar':M.tolist(),'invariant_map_rank':10,'lift_shear_rank':8,'curve_type':kind,'cubic_coefficients':[{'exponents':list(e),'value':v} for e,v in nonzero.items()],'smooth':smooth,'discriminant_nonzero_test':delta,'j_invariant':j,'rational_points':cnt,'Frobenius_trace':tr,'same_character_normal_forms':'a!=0: z(a xy + Delta z²) with Delta=e-cd/a+b c²/a²; a=0,b!=0: z(b y²+c xz+d yz+e z²), c decides smooth tangent conic vs degenerate.'})
  print('char',a['char'],'canonical curve',nonzero,kind,'smooth',smooth,'j',j,'points',cnt,flush=True)
 return {'prime':p,'rows':out,'scope':'actual canonical ternary cubic on intrinsic-plane quotient defined by determinant kernel identification and actual YYZ; invariant under lift shears up to scalar; remaining xzz,yzz,zzz not computed'}
if __name__=='__main__':(P/'toe_20261215_canonical_plane_cubic_results.json').write_text(json.dumps(main(),indent=2)+'\n')
